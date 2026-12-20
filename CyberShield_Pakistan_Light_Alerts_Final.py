import math
import pandas as pd
import streamlit as st

# ============================================================
# CYBERSHIELD PAKISTAN | CLASS PRESENTATION PROTOTYPE
# Standalone Streamlit application
# ============================================================

st.set_page_config(
    page_title="CyberShield Pakistan | Class Presentation",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------- STYLE ---------------------------
st.markdown("""
<style>
.stApp { background-color: #F5F7FB; color: #243B55; }
h1, h2, h3, h4, p, label, .stMarkdown, .stCaption,
[data-testid="stWidgetLabel"], [data-testid="stMetricLabel"],
[data-testid="stMetricValue"], [data-testid="stMetricDelta"] {
    color: #243B55 !important;
}
[data-testid="stWidgetLabel"] p, label, .stSelectbox label,
.stTextInput label, .stNumberInput label, .stSlider label {
    color: #334155 !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}
input, textarea, [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    border-color: #AAB7C7 !important;
}
input::placeholder, textarea::placeholder { color: #64748B !important; opacity: 1 !important; }
[data-baseweb="select"] *, [data-baseweb="popover"] * { color: #172033 !important; }
div[data-testid="stMetric"] {
    background: #FFFFFF; border: 1px solid #DCE3EC;
    border-radius: 12px; padding: 14px;
}
div.stButton > button, div.stDownloadButton > button,
button[kind="primary"], button[kind="secondary"] {
    background: #059669 !important; color: #FFFFFF !important;
    border: 0; border-radius: 9px; font-weight: 600;
}
div.stButton > button:hover, div.stDownloadButton > button:hover {
    background: #047857 !important; color: #FFFFFF !important;
}
section[data-testid="stSidebar"] { background: #EAF0F7; }
div[data-testid="stProgressBar"] > div > div { background-color: #10B981; }
.stTabs [data-baseweb="tab-list"] { gap: 8px; }
.stTabs [data-baseweb="tab"] { color: #334155 !important; font-weight: 600; }
.stTabs [aria-selected="true"] { color: #047857 !important; border-bottom-color: #059669 !important; }

/* Make every Streamlit notice light and readable (info, warning, success, error). */
[data-testid="stAlert"],
[data-testid="stAlert"] > div,
.stAlert {
    background: #EAF2FF !important;
    color: #243B55 !important;
    border: 1px solid #C7D7EA !important;
    border-radius: 10px !important;
    box-shadow: none !important;
}
[data-testid="stAlert"] *,
[data-testid="stAlert"] p,
[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
[data-testid="stAlert"] svg,
.stAlert * {
    color: #243B55 !important;
    opacity: 1 !important;
}
[data-testid="stAlert"] a { color: #047857 !important; text-decoration: underline; }

/* Keep form surfaces and data areas white rather than inheriting dark theme fills. */
[data-testid="stForm"],
[data-testid="stDataFrame"],
[data-testid="stTable"],
[data-testid="stExpander"] {
    background: #FFFFFF !important;
    color: #243B55 !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] p {
    color: #243B55 !important;
}
.small-muted { color: #64748B; font-size: 0.88rem; }
</style>
""", unsafe_allow_html=True)


# ------------------------ CONSTANTS -------------------------
RISK_FREQUENCY = {
    "Low": 0.04,
    "Moderate": 0.08,
    "High": 0.15,
    "Very High": 0.25
}

CONTROL_QUESTIONS = {
    "Firewall installed and maintained": "Network security",
    "Antivirus / endpoint protection used": "Network security",
    "Network activity monitored": "Network security",
    "Multi-factor authentication enabled": "Access security",
    "Sensitive data encrypted": "Data protection",
    "Regular data backups maintained": "Data protection",
    "Backups stored separately or offline": "Data protection",
    "Employee cybersecurity training provided": "People security",
    "Written incident response plan exists": "Incident management",
    "Software and systems updated regularly": "System security",
    "Vulnerability assessments conducted": "System security",
    "Penetration testing conducted": "System security",
}


# -------------------------- HELPERS -------------------------
def pkr(value):
    return f"PKR {value:,.0f}"


def risk_band(score):
    if score <= 20:
        return "Low"
    if score <= 40:
        return "Moderate"
    if score <= 65:
        return "High"
    return "Very High"


def calculate_risk(controls, incident, data_sensitivity,
                   online_payments, cloud_use, international_clients):
    """
    Transparent teaching score.
    Missing or uncertain controls add points.
    Exposure and incident history add further points.
    Score is capped at 100.
    """
    control_points = 0
    for answer in controls.values():
        if answer == "No":
            control_points += 5
        elif answer == "Not sure":
            control_points += 3

    incident_points = {
        "No": 0,
        "Yes - no financial loss": 8,
        "Yes - financial loss": 15,
        "Not sure": 5
    }[incident]

    sensitivity_points = {
        "Public / general business information": 0,
        "Basic customer information": 4,
        "Personal information": 8,
        "Financial / payment information": 12,
        "Sensitive confidential information": 15
    }[data_sensitivity]

    exposure_points = (
        (5 if online_payments else 0)
        + (5 if cloud_use else 0)
        + (3 if international_clients else 0)
    )

    score = min(100, control_points + incident_points +
                sensitivity_points + exposure_points)

    return score, control_points, incident_points, sensitivity_points, exposure_points


def price_policy(frequency, coverage, severity_pct,
                 expense_pct, margin_pct, deductible):
    """
    Simplified illustrative expected-value premium.
    Deductible is represented as a simple reduction to modelled
    average claim severity, not a full policy claims simulation.
    """
    gross_average_claim = coverage * severity_pct / 100
    modelled_average_claim = max(0, gross_average_claim - deductible)
    expected_claim_cost = frequency * modelled_average_claim
    expense_loading = expected_claim_cost * expense_pct / 100
    risk_profit_loading = expected_claim_cost * margin_pct / 100
    premium = expected_claim_cost + expense_loading + risk_profit_loading
    return gross_average_claim, modelled_average_claim, expected_claim_cost, expense_loading, risk_profit_loading, premium


def money_metric(label, value, help_text=None):
    st.metric(label, pkr(value), help=help_text)


def render_donut_chart(labels, values, colors, title):
    """Render a responsive, mathematically circular SVG donut with a readable legend."""
    total = sum(values)
    if total <= 0:
        st.info("No distribution values are available to display.")
        return
    radius = 78
    circumference = 2 * math.pi * radius
    offset = 0
    circles = []
    legend = []
    for label, value, color in zip(labels, values, colors):
        fraction = value / total
        segment = fraction * circumference
        circles.append(
            f'<circle cx="125" cy="125" r="{radius}" fill="none" '
            f'stroke="{color}" stroke-width="38" '
            f'stroke-dasharray="{segment:.3f} {circumference-segment:.3f}" '
            f'stroke-dashoffset="{-offset:.3f}" '
            f'transform="rotate(-90 125 125)"/>'
        )
        offset += segment
        legend.append(
            f'<div style="display:flex;align-items:center;gap:10px;margin:10px 0;'
            f'font-size:15px;color:#243B55;">'
            f'<span style="width:13px;height:13px;flex:0 0 13px;border-radius:3px;'
            f'background:{color};display:inline-block;"></span>'
            f'<span style="font-weight:600;">{label}</span>'
            f'<span style="margin-left:auto;font-variant-numeric:tabular-nums;">'
            f'{value/total:.1%}</span></div>'
        )
    svg = (
        '<svg viewBox="0 0 250 250" role="img" aria-label="Portfolio risk distribution" '
        'style="width:100%;max-width:270px;height:auto;display:block;margin:auto;">'
        '<circle cx="125" cy="125" r="78" fill="none" stroke="#E2E8F0" stroke-width="38"/>'
        + ''.join(circles) +
        '<circle cx="125" cy="125" r="52" fill="#FFFFFF"/>'
        f'<text x="125" y="119" text-anchor="middle" font-size="25" '
        'font-weight="700" fill="#243B55">'
        f'{total:.0f}%</text>'
        '<text x="125" y="143" text-anchor="middle" font-size="12" '
        'fill="#64748B">Portfolio</text></svg>'
    )
    st.markdown(f"""
    <div style="background:#FFFFFF;border:1px solid #DCE3EC;border-radius:14px;
                padding:18px 20px;margin:8px 0 18px;">
      <div style="font-size:18px;font-weight:700;color:#243B55;margin-bottom:10px;">{title}</div>
      <div style="display:grid;grid-template-columns:minmax(180px,1fr) minmax(180px,1fr);
                  align-items:center;gap:16px;">
        <div>{svg}</div>
        <div>{''.join(legend)}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)


# --------------------------- HEADER -------------------------
st.title("🛡️ CyberShield Pakistan")
st.subheader("Cyber Insurance & InsurTech Business Model")
st.markdown(
    "**Interactive class presentation prototype**  \n"
    "From company application and cyber risk assessment to insurance pricing and portfolio performance."
)
st.info(
    "CLASS PROJECT — All company profiles, risk scores, claim frequencies, "
    "premiums and financial assumptions are hypothetical. This is not an actual "
    "insurance quotation, underwriting decision or validated actuarial model."
)

# ---------------------------- NAV ---------------------------
tab = st.tabs([
    "🏢 Company Application",
    "🛡️ Risk Assessment",
    "📄 Coverage & Premium",
    "📊 Portfolio Calculator",
    "📘 Formula Guide"
])


# ============================================================
# TAB 1: COMPANY APPLICATION
# ============================================================
with tab[0]:
    st.header("1. Company Application")
    st.write(
        "A hypothetical software house applies to CyberShield Pakistan "
        "for cyber insurance. Complete the application below."
    )

    with st.form("company_application"):
        st.subheader("A. Company profile")
        c1, c2 = st.columns(2)

        with c1:
            company_name = st.text_input("Company name", "ABC Software House")
            registration_no = st.text_input("Company registration number", "DEMO-001")
            business_type = st.selectbox(
                "Type of business",
                [
                    "Software development house",
                    "IT consulting company",
                    "SaaS company",
                    "Cloud service provider",
                    "Web and mobile application developer",
                    "Technology startup"
                ]
            )
            year_established = st.number_input(
                "Year established", min_value=1980, max_value=2026, value=2020
            )
            location = st.text_input("Main office location", "Karachi, Pakistan")

        with c2:
            website = st.text_input("Company website", "www.example.com")
            contact_person = st.text_input("Contact person's name", "Ali Ahmed")
            designation = st.text_input("Contact person's designation", "IT Manager")
            employees = st.number_input(
                "Number of employees", min_value=1, value=50, step=1
            )
            annual_revenue = st.number_input(
                "Approximate annual revenue (PKR)",
                min_value=0, value=20_000_000, step=500_000
            )

        st.divider()
        st.subheader("B. Business operations")

        b1, b2 = st.columns(2)
        with b1:
            develops_software = st.selectbox(
                "Does the company develop software for clients?",
                ["Yes", "No"]
            )
            stores_customer_data = st.selectbox(
                "Does the company store customer information?",
                ["Yes", "No"]
            )
            online_payments = st.selectbox(
                "Does the company process online payments?",
                ["Yes", "No"]
            )
            cloud_use = st.selectbox(
                "Does the company use cloud services?",
                ["Yes", "No"]
            )

        with b2:
            manages_databases = st.selectbox(
                "Does the company manage client databases?",
                ["Yes", "No"]
            )
            international_clients = st.selectbox(
                "Does the company serve international clients?",
                ["Yes", "No"]
            )
            operates_24_7 = st.selectbox(
                "Does the company provide services 24/7?",
                ["Yes", "No"]
            )
            data_sensitivity = st.selectbox(
                "Most sensitive information handled",
                [
                    "Public / general business information",
                    "Basic customer information",
                    "Personal information",
                    "Financial / payment information",
                    "Sensitive confidential information"
                ]
            )

        st.divider()
        st.subheader("C. Previous cyber incidents")

        incident = st.selectbox(
            "Has the company experienced a cyber incident in the last 5 years?",
            [
                "No",
                "Yes - no financial loss",
                "Yes - financial loss",
                "Not sure"
            ]
        )

        incident_type = st.multiselect(
            "If yes, what type of incident occurred?",
            [
                "Ransomware",
                "Data breach",
                "Phishing",
                "Malware",
                "Business email compromise",
                "Website / server attack",
                "Other"
            ]
        )

        incident_count = st.number_input(
            "Number of incidents (if any)", min_value=0, value=0, step=1
        )
        previous_loss = st.number_input(
            "Approximate financial loss from previous incidents (PKR)",
            min_value=0, value=0, step=50_000
        )
        previous_claim = st.selectbox(
            "Was an insurance claim submitted previously?",
            ["No", "Yes", "Not applicable"]
        )
        weaknesses_fixed = st.selectbox(
            "Have identified security weaknesses been corrected?",
            ["Yes", "No", "Partially", "Not applicable"]
        )

        st.divider()
        st.subheader("D. Third-party and cloud exposure")

        vendor_access = st.selectbox(
            "Do external vendors have access to company systems?",
            ["No", "Yes", "Not sure"]
        )
        vendor_review = st.selectbox(
            "Does the company review vendors' cybersecurity practices?",
            ["Yes", "No", "Not sure"]
        )
        data_sharing = st.selectbox(
            "Does the company share customer data with external vendors?",
            ["No", "Yes", "Not sure"]
        )

        application_submitted = st.form_submit_button(
            "Save Company Application", use_container_width=True
        )

    if application_submitted:
        st.session_state["company"] = {
            "Company name": company_name,
            "Registration number": registration_no,
            "Business type": business_type,
            "Year established": year_established,
            "Location": location,
            "Website": website,
            "Contact person": contact_person,
            "Designation": designation,
            "Employees": int(employees),
            "Annual revenue": float(annual_revenue),
            "Develops software": develops_software,
            "Stores customer data": stores_customer_data,
            "Online payments": online_payments,
            "Cloud services": cloud_use,
            "Manages databases": manages_databases,
            "International clients": international_clients,
            "24/7 operations": operates_24_7,
            "Data sensitivity": data_sensitivity,
            "Previous incident": incident,
            "Incident types": ", ".join(incident_type) if incident_type else "None selected",
            "Incident count": int(incident_count),
            "Previous financial loss": float(previous_loss),
            "Previous insurance claim": previous_claim,
            "Weaknesses corrected": weaknesses_fixed,
            "Vendor access": vendor_access,
            "Vendor review": vendor_review,
            "External data sharing": data_sharing
        }
        st.session_state.pop("risk_result", None)
        st.session_state.pop("premium_result", None)
        st.success("Company application saved. Continue to the Risk Assessment tab.")

    if "company" in st.session_state:
        st.subheader("Saved application overview")
        info = st.session_state["company"]
        a, b, c = st.columns(3)
        a.metric("Applicant", info["Company name"])
        b.metric("Employees", f"{info['Employees']:,}")
        c.metric("Annual revenue", pkr(info["Annual revenue"]))
        st.caption("This is demonstration data stored for the current Streamlit session.")


# ============================================================
# TAB 2: CYBERSECURITY RISK ASSESSMENT
# ============================================================
with tab[1]:
    st.header("2. Cybersecurity Risk Assessment")
    st.write(
        "The insurer reviews the company's security controls. "
        "Missing or uncertain controls add points to the illustrative risk score."
    )

    if "company" not in st.session_state:
        st.warning("Complete and save the Company Application first.")
    else:
        company = st.session_state["company"]
        st.markdown(f"**Applicant:** {company['Company name']}")

        with st.form("risk_controls_form"):
            st.subheader("Cybersecurity controls")
            st.caption("Choose Yes, No or Not sure for every control.")

            control_answers = {}
            left, right = st.columns(2)
            items = list(CONTROL_QUESTIONS.items())

            for i, (question, group) in enumerate(items):
                target = left if i % 2 == 0 else right
                with target:
                    control_answers[question] = st.selectbox(
                        question,
                        ["Yes", "No", "Not sure"],
                        key=f"control_{i}"
                    )

            st.divider()
            st.subheader("Additional underwriting information")

            extra_a, extra_b = st.columns(2)
            with extra_a:
                security_monitoring = st.selectbox(
                    "Is security monitoring performed regularly?",
                    ["Yes", "No", "Not sure"]
                )
                access_review = st.selectbox(
                    "Are user access rights reviewed regularly?",
                    ["Yes", "No", "Not sure"]
                )
            with extra_b:
                disaster_recovery = st.selectbox(
                    "Is there a disaster recovery plan?",
                    ["Yes", "No", "Not sure"]
                )
                external_audit = st.selectbox(
                    "Has an external security audit been conducted?",
                    ["Yes", "No", "Not sure"]
                )

            risk_submitted = st.form_submit_button(
                "Calculate Cyber Risk Score", use_container_width=True
            )

        if risk_submitted:
            # Include extra controls in the same scoring mechanism.
            all_controls = dict(control_answers)
            all_controls["Security monitoring performed"] = security_monitoring
            all_controls["Access rights reviewed"] = access_review
            all_controls["Disaster recovery plan"] = disaster_recovery
            all_controls["External security audit"] = external_audit

            score, control_pts, incident_pts, sensitivity_pts, exposure_pts = calculate_risk(
                all_controls,
                company["Previous incident"],
                company["Data sensitivity"],
                company["Online payments"] == "Yes",
                company["Cloud services"] == "Yes",
                company["International clients"] == "Yes"
            )

            category = risk_band(score)
            frequency = RISK_FREQUENCY[category]

            # Vendor exposure is a modest additional teaching adjustment.
            vendor_points = 0
            if company["Vendor access"] == "Yes" and company["Vendor review"] != "Yes":
                vendor_points += 5
            if company["External data sharing"] == "Yes" and company["Vendor review"] != "Yes":
                vendor_points += 3

            score = min(100, score + vendor_points)
            category = risk_band(score)
            frequency = RISK_FREQUENCY[category]

            weaknesses = [
                q for q, ans in all_controls.items() if ans != "Yes"
            ]

            st.session_state["risk_result"] = {
                "Controls": all_controls,
                "Risk score": score,
                "Risk category": category,
                "Claim frequency": frequency,
                "Control points": control_pts,
                "Incident points": incident_pts,
                "Data sensitivity points": sensitivity_pts,
                "Exposure points": exposure_pts,
                "Vendor points": vendor_points,
                "Weaknesses": weaknesses
            }
            st.session_state.pop("premium_result", None)

        if "risk_result" in st.session_state:
            result = st.session_state["risk_result"]

            st.divider()
            st.subheader("Risk assessment result")

            r1, r2, r3 = st.columns(3)
            r1.metric("Risk score", f"{result['Risk score']}/100")
            r2.metric("Risk category", result["Risk category"])
            r3.metric("Assumed annual claim frequency", f"{result['Claim frequency']:.0%}")

            st.progress(result["Risk score"] / 100)

            if result["Risk category"] == "Low":
                st.success("Low risk: the company demonstrates stronger controls in this simplified assessment.")
            elif result["Risk category"] == "Moderate":
                st.info("Moderate risk: some security improvements are recommended.")
            elif result["Risk category"] == "High":
                st.warning("High risk: further security improvements and underwriting review are recommended.")
            else:
                st.error("Very high risk: significant weaknesses may require specialist review or different policy conditions.")

            st.subheader("Risk score breakdown")
            breakdown = pd.DataFrame({
                "Risk factor": [
                    "Missing / uncertain controls",
                    "Previous cyber incident",
                    "Data sensitivity",
                    "Business exposure",
                    "Third-party exposure"
                ],
                "Points added": [
                    result["Control points"],
                    result["Incident points"],
                    result["Data sensitivity points"],
                    result["Exposure points"],
                    result["Vendor points"]
                ]
            })
            st.dataframe(breakdown, use_container_width=True, hide_index=True)
            st.subheader("Visual risk score breakdown")
            st.bar_chart(breakdown.set_index("Risk factor"), y="Points added",
                         color="#10B981", horizontal=True)

            st.subheader("Identified weaknesses")
            if result["Weaknesses"]:
                for weakness in result["Weaknesses"]:
                    st.write(f"• {weakness}")
            else:
                st.success("No missing or uncertain controls were selected.")

            control_df = pd.DataFrame({
                "Security control": list(result["Controls"].keys()),
                "Company answer": list(result["Controls"].values())
            })
            st.subheader("Control responses")
            st.dataframe(control_df, use_container_width=True, hide_index=True)

            st.download_button(
                "Download Risk Assessment CSV",
                data=control_df.to_csv(index=False).encode("utf-8"),
                file_name="cybershield_risk_assessment.csv",
                mime="text/csv"
            )


# ============================================================
# TAB 3: COVERAGE AND INDIVIDUAL PREMIUM
# ============================================================
with tab[2]:
    st.header("3. Coverage Selection & Annual Premium")
    st.write(
        "After assessing the company's risk, CyberShield considers the requested "
        "coverage and calculates an illustrative annual premium."
    )

    if "risk_result" not in st.session_state:
        st.warning("Complete the Company Application and Risk Assessment first.")
    else:
        company = st.session_state["company"]
        risk = st.session_state["risk_result"]

        st.markdown(
            f"**Applicant:** {company['Company name']}  |  "
            f"**Risk category:** {risk['Risk category']}  |  "
            f"**Assumed claim frequency:** {risk['Claim frequency']:.0%}"
        )

        st.subheader("A. Select insurance coverage")
        cov1, cov2 = st.columns(2)
        with cov1:
            coverage_m = st.selectbox(
                "Coverage limit (PKR)",
                [1, 2, 5, 10, 15, 20, 30, 50],
                index=3,
                format_func=lambda x: f"PKR {x:,} million"
            )
            deductible_k = st.selectbox(
                "Deductible (PKR)",
                [50, 100, 250, 500, 750, 1000],
                index=1,
                format_func=lambda x: f"PKR {x:,},000"
            )
        with cov2:
            policy_period = st.selectbox("Policy period", ["12 months"])
            coverage_types = st.multiselect(
                "Choose required coverage",
                [
                    "Data breach and privacy liability",
                    "Ransomware and cyber extortion",
                    "Business interruption",
                    "Cyber incident response expenses",
                    "Third-party cyber liability",
                    "Digital asset restoration",
                    "Regulatory investigation costs"
                ],
                default=[
                    "Data breach and privacy liability",
                    "Cyber incident response expenses",
                    "Business interruption"
                ]
            )

        st.divider()
        st.subheader("B. Pricing assumptions")
        st.caption(
            "These are transparent teaching assumptions. A real insurer would "
            "derive them from credible claims data and validated actuarial methods."
        )

        pc1, pc2 = st.columns(2)
        with pc1:
            severity_pct = st.slider(
                "Average claim severity (% of coverage limit)",
                min_value=5, max_value=100, value=40, step=5
            )
            expense_loading = st.slider(
                "Expense loading (%)",
                min_value=0, max_value=100, value=25
            )
        with pc2:
            profit_loading = st.slider(
                "Profit / risk margin (%)",
                min_value=0, max_value=100, value=10
            )
            additional_loading = st.slider(
                "Additional risk loading (%)",
                min_value=0, max_value=50, value=0,
                help="Optional extra loading for factors not fully captured by the simplified risk score."
            )

        coverage = coverage_m * 1_000_000
        deductible = deductible_k * 1_000
        gross_claim, adjusted_claim, expected_claim_cost, expense_amount, margin_amount, base_premium = price_policy(
            risk["Claim frequency"],
            coverage,
            severity_pct,
            expense_loading,
            profit_loading,
            deductible
        )

        additional_risk_amount = base_premium * additional_loading / 100
        final_premium = base_premium + additional_risk_amount

        # A coverage-selection adjustment is transparent and illustrative:
        # more selected coverage extensions add a small modelled loading.
        extension_loading_pct = max(0, len(coverage_types) - 3) * 2
        extension_loading_amount = base_premium * extension_loading_pct / 100
        final_premium += extension_loading_amount

        st.divider()
        st.subheader("C. Calculated annual premium")

        pm1, pm2, pm3 = st.columns(3)
        pm1.metric("Expected claim cost", pkr(expected_claim_cost))
        pm2.metric("Total loadings", pkr(
            expense_amount + margin_amount + additional_risk_amount + extension_loading_amount
        ))
        pm3.metric("Illustrative annual premium", pkr(final_premium))

        premium_breakdown = pd.DataFrame({
            "Premium component": [
                "Coverage limit",
                "Deductible",
                "Assumed claim frequency",
                "Gross average claim severity",
                "Modelled claim after deductible",
                "Expected claim cost / risk premium",
                "Expense loading",
                "Profit / risk margin",
                "Additional risk loading",
                "Coverage extension loading",
                "Final annual premium"
            ],
            "Value": [
                pkr(coverage),
                pkr(deductible),
                f"{risk['Claim frequency']:.0%}",
                pkr(gross_claim),
                pkr(adjusted_claim),
                pkr(expected_claim_cost),
                pkr(expense_amount),
                pkr(margin_amount),
                pkr(additional_risk_amount),
                pkr(extension_loading_amount),
                pkr(final_premium)
            ]
        })
        st.dataframe(premium_breakdown, use_container_width=True, hide_index=True)
        premium_chart = pd.DataFrame({
            "Premium component": ["Expected claims", "Expenses", "Profit / risk margin",
                                  "Additional risk", "Coverage extensions"],
            "Amount (PKR)": [expected_claim_cost, expense_amount, margin_amount,
                             additional_risk_amount, extension_loading_amount]
        }).set_index("Premium component")
        st.subheader("Premium composition")
        st.bar_chart(premium_chart, color="#10B981", horizontal=True)

        st.subheader("Selected protection")
        if coverage_types:
            for item in coverage_types:
                st.write(f"✓ {item}")
        else:
            st.write("No optional coverage extensions selected.")

        st.session_state["premium_result"] = {
            "Company": company["Company name"],
            "Risk category": risk["Risk category"],
            "Risk score": risk["Risk score"],
            "Claim frequency": risk["Claim frequency"],
            "Coverage limit": coverage,
            "Deductible": deductible,
            "Expected claim cost": expected_claim_cost,
            "Annual premium": final_premium,
            "Coverage types": coverage_types
        }

        st.success(
            f"Illustrative annual premium for {company['Company name']}: {pkr(final_premium)}"
        )
        st.caption(
            "The deductible is represented here as a simplified reduction to modelled "
            "average claim severity. Actual policy deductibles, exclusions, limits and "
            "claims handling require detailed policy wording and actuarial review."
        )


# ============================================================
# TAB 4: PORTFOLIO FINANCIAL CALCULATOR
# ============================================================
with tab[3]:
    st.header("4. CyberShield Portfolio Financial Calculator")
    st.write(
        "This section estimates the financial performance of the entire insurance "
        "business, rather than one applicant."
    )

    st.subheader("A. Portfolio size and risk mix")
    st.caption(
        "For a class demonstration, choose the number of hypothetical insured "
        "companies and the percentage in each risk category."
    )

    n_companies = st.slider(
        "Number of insured companies in the portfolio",
        min_value=10, max_value=2000, value=100, step=10
    )

    mix1, mix2, mix3, mix4 = st.columns(4)
    with mix1:
        share_low = st.slider("Low risk (%)", 0, 100, 25, key="mix_low")
    with mix2:
        share_moderate = st.slider("Moderate risk (%)", 0, 100, 40, key="mix_mod")
    with mix3:
        share_high = st.slider("High risk (%)", 0, 100, 25, key="mix_high")
    with mix4:
        share_very_high = st.slider("Very high risk (%)", 0, 100, 10, key="mix_vhigh")

    raw_total = share_low + share_moderate + share_high + share_very_high
    if raw_total == 0:
        st.error("Allocate at least 1% to one risk category.")
        st.stop()

    mix = {
        "Low": share_low / raw_total,
        "Moderate": share_moderate / raw_total,
        "High": share_high / raw_total,
        "Very High": share_very_high / raw_total
    }

    st.caption(f"Selected percentages total {raw_total}%; the calculator normalises them to 100%.")

    st.subheader("B. Portfolio pricing assumptions")
    pp1, pp2 = st.columns(2)
    with pp1:
        portfolio_coverage_m = st.slider(
            "Average coverage limit per company (PKR millions)",
            min_value=1, max_value=50, value=10, key="port_cov"
        )
        portfolio_severity = st.slider(
            "Average claim severity (% of coverage limit)",
            min_value=5, max_value=100, value=40, step=5, key="port_sev"
        )
    with pp2:
        portfolio_expense_loading = st.slider(
            "Expense loading on expected claims (%)",
            min_value=0, max_value=100, value=25, key="port_exp"
        )
        portfolio_margin = st.slider(
            "Profit / risk margin on expected claims (%)",
            min_value=0, max_value=100, value=10, key="port_margin"
        )

    st.subheader("C. Operating expenses")
    ex1, ex2 = st.columns(2)
    with ex1:
        fixed_expenses_m = st.number_input(
            "Annual fixed expenses (PKR millions)",
            min_value=0.0, value=3.0, step=0.5
        )
    with ex2:
        variable_expense = st.number_input(
            "Annual variable expense per company (PKR)",
            min_value=0, value=10_000, step=5_000
        )

    # Weighted portfolio frequency and price
    weighted_frequency = sum(
        mix[category] * RISK_FREQUENCY[category] for category in mix
    )
    port_coverage = portfolio_coverage_m * 1_000_000
    avg_claim = port_coverage * portfolio_severity / 100
    expected_loss_per_company = weighted_frequency * avg_claim
    expense_load_per_company = expected_loss_per_company * portfolio_expense_loading / 100
    margin_per_company = expected_loss_per_company * portfolio_margin / 100
    average_premium = (
        expected_loss_per_company + expense_load_per_company + margin_per_company
    )

    total_premium_income = n_companies * average_premium
    expected_claim_count = n_companies * weighted_frequency
    total_expected_claims = n_companies * expected_loss_per_company
    fixed_cost = fixed_expenses_m * 1_000_000
    variable_cost_total = n_companies * variable_expense
    total_operating_expenses = fixed_cost + variable_cost_total

    underwriting_result = (
        total_premium_income - total_expected_claims - total_operating_expenses
    )

    loss_ratio = (
        total_expected_claims / total_premium_income * 100
        if total_premium_income else 0
    )
    expense_ratio = (
        total_operating_expenses / total_premium_income * 100
        if total_premium_income else 0
    )
    combined_ratio = loss_ratio + expense_ratio

    contribution = average_premium - expected_loss_per_company - variable_expense
    if contribution > 0:
        break_even = math.ceil(fixed_cost / contribution)
    else:
        break_even = None

    st.divider()
    st.subheader("D. Annual financial results")

    f1, f2, f3 = st.columns(3)
    f1.metric("Total annual premium income", pkr(total_premium_income))
    f2.metric("Expected annual claims", pkr(total_expected_claims))
    f3.metric("Underwriting result", pkr(underwriting_result))

    f4, f5, f6 = st.columns(3)
    f4.metric("Average premium per company", pkr(average_premium))
    f5.metric("Expected number of claims", f"{expected_claim_count:,.1f}")
    f6.metric("Weighted claim frequency", f"{weighted_frequency:.2%}")

    st.subheader("E. Insurance performance ratios")
    q1, q2, q3 = st.columns(3)
    q1.metric("Loss ratio", f"{loss_ratio:.2f}%")
    q2.metric("Expense ratio", f"{expense_ratio:.2f}%")
    q3.metric("Combined ratio", f"{combined_ratio:.2f}%")

    if combined_ratio < 100:
        st.success("The selected assumptions produce an underwriting surplus.")
    elif math.isclose(combined_ratio, 100, abs_tol=0.01):
        st.info("The selected assumptions produce approximately break-even underwriting.")
    else:
        st.error("The selected assumptions produce an underwriting deficit.")

    if break_even is not None:
        st.metric("Break-even number of insured companies", f"{break_even:,}")
    else:
        st.warning(
            "Break-even cannot be reached under these assumptions because "
            "each additional policy does not generate enough contribution "
            "to cover its expected claims and variable costs."
        )

    st.subheader("F. Complete calculation summary")
    portfolio_table = pd.DataFrame({
        "Financial item": [
            "Number of insured companies",
            "Average annual premium per company",
            "Total annual premium income",
            "Weighted annual claim frequency",
            "Expected number of claims",
            "Average modelled claim severity",
            "Expected annual claims cost",
            "Fixed operating expenses",
            "Variable operating expenses",
            "Total operating expenses",
            "Expected underwriting result"
        ],
        "Value": [
            f"{n_companies:,}",
            pkr(average_premium),
            pkr(total_premium_income),
            f"{weighted_frequency:.2%}",
            f"{expected_claim_count:,.1f}",
            pkr(avg_claim),
            pkr(total_expected_claims),
            pkr(fixed_cost),
            pkr(variable_cost_total),
            pkr(total_operating_expenses),
            pkr(underwriting_result)
        ]
    })
    st.dataframe(portfolio_table, use_container_width=True, hide_index=True)

    st.subheader("G. Portfolio risk distribution")
    render_donut_chart(
        ["Low risk", "Moderate risk", "High risk", "Very high risk"],
        [mix["Low"] * 100, mix["Moderate"] * 100,
         mix["High"] * 100, mix["Very High"] * 100],
        ["#10B981", "#3B82F6", "#F59E0B", "#EF4444"],
        "Insured companies by risk category"
    )
    risk_distribution = pd.DataFrame({
        "Risk category": list(mix.keys()),
        "Portfolio share": [mix[k] * 100 for k in mix],
        "Assumed claim frequency": [RISK_FREQUENCY[k] * 100 for k in mix],
        "Estimated number of companies": [n_companies * mix[k] for k in mix]
    })
    st.dataframe(risk_distribution, use_container_width=True, hide_index=True)

    st.download_button(
        "Download Portfolio Financial Summary (CSV)",
        data=portfolio_table.to_csv(index=False).encode("utf-8"),
        file_name="cybershield_portfolio_financial_summary.csv",
        mime="text/csv"
    )


# ============================================================
# TAB 5: FORMULA GUIDE
# ============================================================
with tab[4]:
    st.header("5. Formula Guide & Presentation Notes")
    st.write("Use this section to explain how CyberShield's calculations work.")

    with st.expander("1. Cyber risk score", expanded=True):
        st.write(
            "The prototype adds points for missing or uncertain security controls, "
            "previous cyber incidents, sensitive data and business exposure. "
            "The score is capped at 100."
        )
        st.latex(
            r"\\text{Risk Score}=\\text{Control Points}+\\text{Incident Points}"
            r"+\\text{Data Points}+\\text{Exposure Points}"
        )
        st.write(
            "Risk bands: Low (0–20), Moderate (21–40), High (41–65), "
            "Very High (66–100)."
        )

    with st.expander("2. Claim frequency"):
        st.write("The model uses illustrative annual frequencies for each risk category.")
        st.dataframe(pd.DataFrame({
            "Risk category": ["Low", "Moderate", "High", "Very High"],
            "Assumed annual claim frequency": ["4%", "8%", "15%", "25%"]
        }), use_container_width=True, hide_index=True)

    with st.expander("3. Expected claim severity"):
        st.latex(
            r"\\text{Average Claim Severity}=\\text{Coverage Limit}"
            r"\\times\\text{Severity Percentage}"
        )
        st.write(
            "The deductible is applied as a simplified reduction to the modelled "
            "average claim. Real claims handling is more detailed."
        )

    with st.expander("4. Expected claim cost / risk premium"):
        st.latex(
            r"\\text{Expected Claim Cost}=\\text{Claim Frequency}"
            r"\\times\\text{Average Claim Severity}"
        )

    with st.expander("5. Annual premium"):
        st.latex(
            r"\\text{Annual Premium}=\\text{Expected Claim Cost}"
            r"+\\text{Expense Loading}+\\text{Profit/Risk Margin}"
        )
        st.write(
            "Optional additional risk and coverage loadings can also be included "
            "in the individual quotation demonstration."
        )

    with st.expander("6. Total premium income"):
        st.latex(
            r"\\text{Premium Income}=\\text{Number of Insured Companies}"
            r"\\times\\text{Average Premium}"
        )

    with st.expander("7. Expected annual claims"):
        st.latex(
            r"\\text{Expected Claims}=\\text{Number of Companies}"
            r"\\times\\text{Weighted Claim Frequency}"
            r"\\times\\text{Average Claim Severity}"
        )

    with st.expander("8. Underwriting result"):
        st.latex(
            r"\\text{Underwriting Result}=\\text{Premium Income}"
            r"-\\text{Expected Claims}-\\text{Operating Expenses}"
        )

    with st.expander("9. Loss ratio"):
        st.latex(
            r"\\text{Loss Ratio}=\\frac{\\text{Expected Claims}}"
            r"{\\text{Premium Income}}\\times100"
        )

    with st.expander("10. Expense ratio"):
        st.latex(
            r"\\text{Expense Ratio}=\\frac{\\text{Operating Expenses}}"
            r"{\\text{Premium Income}}\\times100"
        )

    with st.expander("11. Combined ratio"):
        st.latex(
            r"\\text{Combined Ratio}=\\text{Loss Ratio}+\\text{Expense Ratio}"
        )
        st.write(
            "Below 100% indicates an underwriting surplus in this simplified model; "
            "above 100% indicates an underwriting deficit."
        )

    with st.expander("12. Break-even number of companies"):
        st.latex(
            r"\\text{Break-even Customers}=\\frac{\\text{Fixed Expenses}}"
            r"{\\text{Premium per Company}-\\text{Expected Claims per Company}"
            r"-\\text{Variable Expense per Company}}"
        )

    st.warning(
        "Presentation limitation: this prototype uses invented assumptions to "
        "demonstrate the logic. A real insurer would need reliable cyber claims "
        "data, policy wording, exclusions, deductibles, reinsurance costs, "
        "capital requirements, taxes, expenses and actuarial validation. "
        "A low risk score does not automatically mean an insurer must accept a risk."
    )

# ---------------------------- FOOTER ------------------------
st.divider()
st.caption(
    "CyberShield Pakistan | Student InsurTech prototype | "
    "Illustrative calculations only"
)
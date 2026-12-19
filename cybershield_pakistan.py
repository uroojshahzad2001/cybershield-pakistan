import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="CyberShield Pakistan",
    page_icon="🛡️",
    layout="wide"
)

# -----------------------------
# Illustrative demo assumptions
# -----------------------------
BASE_PREMIUM = 100_000  # PKR; hypothetical starting premium
RISK_LOADING = {
    "Low": 0.00,
    "Moderate": 0.15,
    "High": 0.35,
    "Very High": 0.60,
}

st.title("🛡️ CyberShield Pakistan")
st.subheader("Cyber Insurance & InsurTech Risk Assessment Platform")
st.caption(
    "Student prototype only. Scores, limits and premiums are illustrative—not "
    "insurance quotations, actuarial rates, or an actual underwriting decision."
)

tab1, tab2, tab3 = st.tabs(
    ["Company application & risk assessment", "Illustrative premium", "Report a cyber incident"]
)

# -----------------------------
# Tab 1: Application and score
# -----------------------------
with tab1:
    st.header("1. Company information")

    with st.form("company_form"):
        col1, col2 = st.columns(2)

        with col1:
            company_name = st.text_input("Company name", placeholder="e.g. ABC Software House")
            business_type = st.selectbox(
                "Type of business",
                [
                    "Software development house",
                    "IT consulting company",
                    "SaaS company",
                    "Cloud service provider",
                    "Web and mobile application developer",
                    "Technology startup",
                ],
            )
            employees = st.number_input("Number of employees", min_value=1, max_value=100000, value=50)
            annual_revenue = st.number_input(
                "Approximate annual revenue (PKR)",
                min_value=0,
                value=20_000_000,
                step=1_000_000,
            )

        with col2:
            years_operating = st.number_input("Years in operation", min_value=0, max_value=100, value=3)
            previous_incident = st.selectbox(
                "Has the company experienced a cyber incident in the last 3 years?",
                ["No", "Yes", "Not sure"],
            )
            data_type = st.selectbox(
                "What type of information does the company handle?",
                [
                    "Basic business information",
                    "Customer personal information",
                    "Financial or payment information",
                    "Sensitive or confidential client information",
                    "A combination of these",
                ],
            )

        st.header("2. Cybersecurity controls")
        st.write("Select the controls currently used by the company. Answer honestly.")

        c1, c2 = st.columns(2)
        with c1:
            firewall = st.checkbox("Firewall is installed and maintained")
            antivirus = st.checkbox("Antivirus / endpoint protection is used")
            mfa = st.checkbox("Multi-factor authentication (MFA) is enabled")
            backups = st.checkbox("Regular backups are maintained")
        with c2:
            training = st.checkbox("Employees receive cybersecurity training")
            incident_plan = st.checkbox("A written incident response plan exists")
            updates = st.checkbox("Software and systems are updated regularly")
            testing = st.checkbox("Security testing / vulnerability assessment is conducted")

        submitted = st.form_submit_button("Assess company risk", type="primary")

    if submitted:
        if not company_name.strip():
            st.error("Please enter the company name.")
        else:
            controls = {
                "Firewall": firewall,
                "Antivirus / endpoint protection": antivirus,
                "Multi-factor authentication": mfa,
                "Regular backups": backups,
                "Employee training": training,
                "Incident response plan": incident_plan,
                "Regular software updates": updates,
                "Security testing": testing,
            }

            # A simple educational score: 100 means more risk; 0 means less risk.
            # Missing controls add risk points. Other factors add modest points.
            missing_controls = sum(not value for value in controls.values())
            score = missing_controls * 10

            if previous_incident == "Yes":
                score += 10
            elif previous_incident == "Not sure":
                score += 5

            if data_type in [
                "Financial or payment information",
                "Sensitive or confidential client information",
                "A combination of these",
            ]:
                score += 8
            elif data_type == "Customer personal information":
                score += 5

            if employees >= 250:
                score += 5

            score = min(score, 100)

            if score <= 25:
                risk_level = "Low"
                recommendation = "Maintain current controls and review them regularly."
            elif score <= 50:
                risk_level = "Moderate"
                recommendation = "Improve any missing controls and document security procedures."
            elif score <= 75:
                risk_level = "High"
                recommendation = "Strengthen security controls before seeking coverage."
            else:
                risk_level = "Very High"
                recommendation = "A detailed professional security assessment is recommended."

            st.session_state["assessment"] = {
                "company_name": company_name,
                "business_type": business_type,
                "employees": int(employees),
                "annual_revenue": int(annual_revenue),
                "years_operating": int(years_operating),
                "previous_incident": previous_incident,
                "data_type": data_type,
                "controls": controls,
                "score": score,
                "risk_level": risk_level,
                "recommendation": recommendation,
            }

    assessment = st.session_state.get("assessment")
    if assessment:
        st.divider()
        st.header("3. Risk assessment result")
        a, b, c = st.columns(3)
        a.metric("Illustrative risk score", f'{assessment["score"]}/100')
        b.metric("Risk category", assessment["risk_level"])
        c.metric("Security controls in place", f'{sum(assessment["controls"].values())}/8')

        st.progress(assessment["score"] / 100)
        st.info(assessment["recommendation"])

        st.subheader("Company assessment summary")
        st.write(f'**Company:** {assessment["company_name"]}')
        st.write(f'**Business type:** {assessment["business_type"]}')
        st.write(f'**Employees:** {assessment["employees"]:,}')
        st.write(f'**Previous cyber incident:** {assessment["previous_incident"]}')

        control_table = pd.DataFrame(
            [{"Security control": name, "Currently in place": "Yes" if value else "No"}
             for name, value in assessment["controls"].items()]
        )
        st.dataframe(control_table, use_container_width=True, hide_index=True)

        st.caption(
            "This simplified score is for demonstrating a digital questionnaire. "
            "A real insurer would use verified evidence, expert review, policy rules "
            "and validated actuarial data."
        )

# -----------------------------
# Tab 2: Illustrative premium
# -----------------------------
with tab2:
    st.header("4. Illustrative premium estimator")
    st.write(
        "This demo estimates a sample annual premium using the risk category from "
        "the questionnaire. It is not a real quotation."
    )

    assessment = st.session_state.get("assessment")
    if not assessment:
        st.warning("Complete the company risk assessment first.")
    else:
        risk_level = assessment["risk_level"]
        loading = RISK_LOADING[risk_level]
        base = BASE_PREMIUM
        estimated_premium = round(base * (1 + loading))

        x, y, z = st.columns(3)
        x.metric("Base premium (demo)", f"PKR {base:,.0f}")
        y.metric("Risk loading", f"{loading:.0%}")
        z.metric("Illustrative annual premium", f"PKR {estimated_premium:,.0f}")

        premium_table = pd.DataFrame(
            [
                {"Component": "Base premium (hypothetical)", "Amount (PKR)": base},
                {"Component": f"Risk loading ({loading:.0%})", "Amount (PKR)": estimated_premium - base},
                {"Component": "Illustrative total", "Amount (PKR)": estimated_premium},
            ]
        )
        st.dataframe(premium_table, use_container_width=True, hide_index=True)

        st.subheader("How the demo calculates it")
        st.latex(r"\text{Demo Premium} = \text{Base Premium} \times (1 + \text{Risk Loading})")
        st.write(
            f"PKR {base:,.0f} × (1 + {loading:.2f}) = **PKR {estimated_premium:,.0f}**"
        )

        st.caption(
            "A real cyber insurance premium should be based on expected claim frequency, "
            "claim severity, coverage limits, deductibles, exclusions, expenses, reinsurance "
            "and credible loss data—not this simple score alone."
        )

# -----------------------------
# Tab 3: Incident notification
# -----------------------------
with tab3:
    st.header("5. Report a cyber incident")
    st.write(
        "This sample form demonstrates how an insured company could notify its insurer. "
        "Submitting this demo form does not create a real insurance claim."
    )

    with st.form("incident_form"):
        claimant_company = st.text_input("Company name")
        policy_number = st.text_input("Policy number (demo)")
        incident_date = st.date_input("Date incident was discovered", value=date.today())
        incident_type = st.selectbox(
            "Type of incident",
            [
                "Ransomware",
                "Data breach",
                "Phishing / business email compromise",
                "DDoS attack",
                "Malware",
                "Other",
            ],
        )
        incident_description = st.text_area(
            "Briefly explain what happened",
            placeholder="Describe what happened, which systems were affected, and what action was taken.",
        )
        estimated_loss = st.number_input(
            "Estimated financial loss (PKR, if known)",
            min_value=0,
            value=0,
            step=10_000,
        )
        reported = st.form_submit_button("Submit demo incident notification", type="primary")

    if reported:
        if not claimant_company.strip() or not incident_description.strip():
            st.error("Please enter the company name and incident description.")
        else:
            st.success("Demo incident notification recorded on this page.")
            st.write("**Notification summary**")
            st.write(f"Company: {claimant_company}")
            st.write(f"Policy number: {policy_number or 'Not provided'}")
            st.write(f"Discovery date: {incident_date}")
            st.write(f"Incident type: {incident_type}")
            st.write(f"Estimated loss: PKR {estimated_loss:,.0f}")
            st.write(f"Description: {incident_description}")
            st.warning(
                "In a real system, the insurer would acknowledge the notification, "
                "request evidence, verify policy coverage and investigate the loss."
            )

st.divider()
st.caption(
    "CyberShield Pakistan | Academic InsurTech prototype | No real policies, payments, "
    "customer records or insurance claims are processed."
)

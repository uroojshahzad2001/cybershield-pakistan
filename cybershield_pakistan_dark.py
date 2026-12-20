import math
import streamlit as st
import pandas as pd

# ============================================================
# CYBERSHIELD PAKISTAN | CYBER INSURANCE & ACTUARIAL PROTOTYPE
# ============================================================

st.set_page_config(
    page_title="CyberShield Pakistan | Cyber Insurance Prototype",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ------------------------- DARK THEME -------------------------
st.markdown("""
<style>
:root {
    --page: #11100f;
    --panel: #191817;
    --field: #302f2d;
    --border: #3b3937;
    --text: #f2f0ee;
    --muted: #b9b4b0;
    --accent: #d83d68;
    --accent-hover: #bd3158;
}
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: var(--page) !important;
    color: var(--text) !important;
}
[data-testid="stHeader"] {
    background: rgba(17,16,15,0.96) !important;
}
[data-testid="stToolbar"] { right: 1rem; }
.block-container {
    max-width: 1450px;
    padding-top: 1.7rem;
    padding-bottom: 3rem;
}
h1, h2, h3, h4, p, label, li, span, .stMarkdown {
    color: var(--text);
}
h1 { font-size: 1.85rem !important; font-weight: 700 !important; }
h2 { font-size: 1.45rem !important; font-weight: 650 !important; }
h3 { font-size: 1.12rem !important; font-weight: 650 !important; }
small, .muted { color: var(--muted) !important; }

[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: #e8e4e1 !important;
    font-size: 0.86rem !important;
    font-weight: 500 !important;
}
.stTextInput input, .stNumberInput input, .stTextArea textarea,
[data-baseweb="select"] > div {
    background: var(--field) !important;
    color: #ffffff !important;
    border: 1px solid #45423f !important;
    border-radius: 6px !important;
    min-height: 2.25rem;
}
[data-baseweb="select"] *, .stTextInput input, .stNumberInput input {
    color: #ffffff !important;
}
input::placeholder, textarea::placeholder {
    color: #c7c2be !important;
}
[data-testid="stNumberInput"] button {
    color: #f5f2ef !important;
    background: #393735 !important;
    border: none !important;
}
[data-testid="stCheckbox"] label p {
    color: #e9e5e2 !important;
    font-size: 0.88rem !important;
}
[data-testid="stCheckbox"] input:checked + div {
    background-color: var(--accent) !important;
    border-color: var(--accent) !important;
}
.stButton > button, .stDownloadButton > button {
    background: var(--accent) !important;
    color: #ffffff !important;
    border: 1px solid var(--accent) !important;
    border-radius: 6px !important;
    font-weight: 650 !important;
    padding: 0.48rem 1rem !important;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: var(--accent-hover) !important;
    border-color: var(--accent-hover) !important;
    color: white !important;
}
button[data-baseweb="tab"] {
    color: #ddd7d3 !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--accent) !important;
}
div[data-baseweb="tab-highlight"] {
    background-color: var(--accent) !important;
}
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    gap: 1.1rem;
    border-bottom: 1px solid #393634;
}
div[data-testid="stMetric"] {
    background: var(--panel) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    padding: 15px !important;
}
div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"],
div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    color: #f4f0ed !important;
}
div[data-testid="stAlert"] {
    background: #252321 !important;
    border: 1px solid #48433f !important;
}
div[data-testid="stAlert"] p, div[data-testid="stAlert"] span {
    color: #f1eeeb !important;
}
hr { border-color: #393634 !important; }
[data-testid="stDataFrame"], [data-testid="stTable"] {
    background: var(--panel) !important;
}
[data-testid="stForm"] {
    background: #171615;
    border: 1px solid #393634;
    border-radius: 8px;
    padding: 1rem;
}
div[data-testid="stProgressBar"] > div > div {
    background-color: var(--accent) !important;
}
</style>
""", unsafe_allow_html=True)


# ------------------------- HELPERS -------------------------
def money(value):
    return f"PKR {value:,.0f}"


def classify(score):
    if score <= 25:
        return "Low", 0.06
    elif score <= 50:
        return "Moderate", 0.10
    elif score <= 75:
        return "High", 0.16
    return "Very High", 0.24


def show_metric_row(items):
    cols = st.columns(len(items))
    for col, (label, value) in zip(cols, items):
        col.metric(label, value)


# ------------------------- HEADER -------------------------
st.title("Cyber Insurance Underwriting & Actuarial Pricing Prototype")
st.caption(
    "Academic demonstration only. All assumptions are hypothetical, "
    "not quotations or validated insurance rates."
)

tabs = st.tabs([
    "1. Company risk assessment",
    "2. Individual premium",
    "3. Portfolio financial model",
    "4. Formula guide"
])


# ============================================================
# TAB 1 - COMPANY APPLICATION & CYBERSECURITY ASSESSMENT
# ============================================================
with tabs[0]:
    st.header("Company application and cybersecurity assessment")
    st.caption(
        "Complete the company information and select the cybersecurity controls "
        "currently implemented by the business."
    )

    # Two-column application form, matching the reference interface
    left, right = st.columns(2, gap="large")

    with left:
        company_name = st.text_input(
            "Company name",
            value="",
            placeholder="Enter company name",
            key="company_name"
        )
        business_type = st.selectbox(
            "Business type",
            [
                "Software development house",
                "IT consulting company",
                "SaaS company",
                "Cloud service provider",
                "Web and mobile application developer",
                "Technology startup"
            ],
            key="business_type"
        )
        employees = st.number_input(
            "Number of employees",
            min_value=1,
            value=50,
            step=1,
            key="employees"
        )
        annual_revenue = st.number_input(
            "Annual revenue (PKR)",
            min_value=0,
            value=20000000,
            step=100000,
            key="annual_revenue"
        )
        data_type = st.selectbox(
            "Most sensitive data handled",
            [
                "Basic business information",
                "Public information",
                "Basic customer information",
                "Personal and financial information",
                "Sensitive and confidential information"
            ],
            key="data_type"
        )

    with right:
        previous_incident = st.selectbox(
            "Cyber incident in last 3 years?",
            ["No", "Yes", "Not sure"],
            key="previous_incident"
        )
        requested_limit = st.number_input(
            "Requested coverage limit (PKR)",
            min_value=100000,
            value=5000000,
            step=500000,
            key="requested_limit"
        )
        deductible = st.number_input(
            "Requested deductible (PKR)",
            min_value=0,
            value=100000,
            step=10000,
            key="deductible"
        )

    st.divider()
    st.subheader("Cybersecurity controls")
    st.caption("Tick the box if the company has implemented the security measure.")

    control_left, control_right = st.columns(2, gap="large")
    with control_left:
        firewall = st.checkbox("Firewall installed and maintained", value=True)
        antivirus = st.checkbox("Antivirus / endpoint protection", value=True)
        mfa = st.checkbox("Multi-factor authentication (MFA)", value=True)
        backups = st.checkbox("Regular, tested backups", value=False)

    with control_right:
        training = st.checkbox("Employee cybersecurity training", value=False)
        incident_plan = st.checkbox("Written incident response plan", value=True)
        updates = st.checkbox("Regular software/security updates", value=True)
        testing = st.checkbox("Security testing / vulnerability assessment", value=True)

    controls = {
        "Firewall installed and maintained": firewall,
        "Antivirus / endpoint protection": antivirus,
        "Multi-factor authentication (MFA)": mfa,
        "Regular, tested backups": backups,
        "Employee cybersecurity training": training,
        "Written incident response plan": incident_plan,
        "Regular software/security updates": updates,
        "Security testing / vulnerability assessment": testing
    }

    if st.button("Assess company risk", type="primary", key="assess_company"):
        missing_controls = sum(1 for implemented in controls.values() if not implemented)

        score = missing_controls * 10
        if previous_incident == "Yes":
            score += 15
        elif previous_incident == "Not sure":
            score += 5

        if data_type == "Personal and financial information":
            score += 5
        elif data_type == "Sensitive and confidential information":
            score += 10

        if employees > 100:
            score += 5

        score = min(score, 100)
        category, frequency = classify(score)

        st.session_state["assessment"] = {
            "Company": company_name.strip() or "Company not provided",
            "Business Type": business_type,
            "Employees": employees,
            "Annual Revenue": annual_revenue,
            "Data Type": data_type,
            "Previous Incident": previous_incident,
            "Risk Score": score,
            "Risk Category": category,
            "Claim Frequency": frequency,
            "Coverage Limit": requested_limit,
            "Deductible": deductible,
            "Controls": controls
        }

    if "assessment" in st.session_state:
        result = st.session_state["assessment"]
        st.divider()
        st.subheader("Company risk assessment result")

        show_metric_row([
            ("Risk score", f"{result['Risk Score']} / 100"),
            ("Risk category", result["Risk Category"]),
            ("Illustrative claim frequency", f"{result['Claim Frequency']:.0%}")
        ])
        st.progress(result["Risk Score"] / 100)

        if result["Risk Category"] == "Low":
            st.success("Low risk: the company has relatively stronger controls under this illustrative model.")
        elif result["Risk Category"] == "Moderate":
            st.info("Moderate risk: some cybersecurity improvements may be required.")
        elif result["Risk Category"] == "High":
            st.warning("High risk: additional cybersecurity improvements are recommended.")
        else:
            st.error("Very high risk: significant cybersecurity weaknesses have been identified.")

        st.subheader("Assessment summary")
        summary_col1, summary_col2 = st.columns(2)
        with summary_col1:
            st.write(f"**Company:** {result['Company']}")
            st.write(f"**Business type:** {result['Business Type']}")
            st.write(f"**Employees:** {result['Employees']:,}")
            st.write(f"**Annual revenue:** {money(result['Annual Revenue'])}")
            st.write(f"**Data handled:** {result['Data Type']}")
        with summary_col2:
            st.write(f"**Previous cyber incident:** {result['Previous Incident']}")
            st.write(f"**Requested coverage:** {money(result['Coverage Limit'])}")
            st.write(f"**Requested deductible:** {money(result['Deductible'])}")

        control_df = pd.DataFrame({
            "Cybersecurity control": list(result["Controls"].keys()),
            "Implemented": ["Yes" if x else "No" for x in result["Controls"].values()]
        })
        st.subheader("Cybersecurity controls review")
        st.dataframe(control_df, use_container_width=True, hide_index=True)

        report_df = pd.DataFrame([
            ["Company", result["Company"]],
            ["Business type", result["Business Type"]],
            ["Number of employees", result["Employees"]],
            ["Annual revenue (PKR)", result["Annual Revenue"]],
            ["Risk score", result["Risk Score"]],
            ["Risk category", result["Risk Category"]],
            ["Illustrative claim frequency", result["Claim Frequency"]],
            ["Requested coverage limit (PKR)", result["Coverage Limit"]],
            ["Requested deductible (PKR)", result["Deductible"]]
        ], columns=["Assessment item", "Value"])

        st.download_button(
            "Download company assessment (CSV)",
            data=report_df.to_csv(index=False).encode("utf-8"),
            file_name="cybershield_company_assessment.csv",
            mime="text/csv"
        )


# ============================================================
# TAB 2 - INDIVIDUAL PREMIUM
# ============================================================
with tabs[1]:
    st.header("Individual premium calculation")
    st.caption("Estimate an illustrative annual premium using expected claim cost, expenses and profit margin.")

    c1, c2 = st.columns(2, gap="large")
    with c1:
        claim_frequency = st.number_input(
            "Expected annual claim frequency",
            min_value=0.0, max_value=1.0, value=0.10,
            step=0.01, format="%.2f", key="individual_frequency"
        )
        claim_severity = st.number_input(
            "Expected claim severity (PKR)",
            min_value=0, value=500000, step=50000,
            key="individual_severity"
        )
    with c2:
        expense_loading = st.slider(
            "Expense loading (%)", min_value=0, max_value=100,
            value=20, key="expense_loading"
        )
        profit_margin = st.slider(
            "Profit margin (%)", min_value=0, max_value=100,
            value=10, key="profit_margin"
        )

    if st.button("Calculate annual premium", type="primary"):
        expected_loss = claim_frequency * claim_severity
        expense_amount = expected_loss * expense_loading / 100
        subtotal = expected_loss + expense_amount
        margin_amount = subtotal * profit_margin / 100
        annual_premium = subtotal + margin_amount

        st.session_state["premium_result"] = {
            "Expected Claim Cost": expected_loss,
            "Expense Loading": expense_amount,
            "Profit Margin": margin_amount,
            "Annual Premium": annual_premium
        }

    if "premium_result" in st.session_state:
        r = st.session_state["premium_result"]
        st.divider()
        st.subheader("Premium calculation results")
        show_metric_row([
            ("Expected claim cost", money(r["Expected Claim Cost"])),
            ("Expenses", money(r["Expense Loading"])),
            ("Annual premium", money(r["Annual Premium"]))
        ])
        premium_df = pd.DataFrame({
            "Component": ["Expected claim cost", "Expense loading", "Profit margin", "Final annual premium"],
            "Amount (PKR)": [r["Expected Claim Cost"], r["Expense Loading"], r["Profit Margin"], r["Annual Premium"]]
        })
        st.dataframe(premium_df, use_container_width=True, hide_index=True)
        st.caption("Premium = expected claim cost + expense loading + profit margin.")


# ============================================================
# TAB 3 - PORTFOLIO FINANCIAL MODEL
# ============================================================
with tabs[2]:
    st.header("Portfolio financial model")
    st.caption("Estimate the financial performance of a hypothetical cyber insurance portfolio.")

    a, b = st.columns(2, gap="large")
    with a:
        customers = st.number_input(
            "Number of insured companies", min_value=1, value=100,
            step=1, key="portfolio_customers"
        )
        premium_per_customer = st.number_input(
            "Annual premium per customer (PKR)", min_value=0,
            value=100000, step=5000, key="portfolio_premium"
        )
        frequency = st.number_input(
            "Expected annual claim frequency", min_value=0.0,
            max_value=1.0, value=0.10, step=0.01,
            format="%.2f", key="portfolio_frequency"
        )
    with b:
        severity = st.number_input(
            "Average claim amount (PKR)", min_value=0,
            value=500000, step=50000, key="portfolio_severity"
        )
        variable_expense = st.number_input(
            "Variable expense per customer (PKR)", min_value=0,
            value=10000, step=1000, key="variable_expense"
        )
        fixed_expenses = st.number_input(
            "Total fixed expenses (PKR)", min_value=0,
            value=1000000, step=50000, key="fixed_expenses"
        )

    if st.button("Calculate portfolio performance", type="primary"):
        premium_income = customers * premium_per_customer
        expected_claim_count = customers * frequency
        expected_claims = expected_claim_count * severity
        total_variable_expenses = customers * variable_expense
        total_expenses = total_variable_expenses + fixed_expenses
        underwriting_result = premium_income - expected_claims - total_expenses

        if premium_income > 0:
            loss_ratio = expected_claims / premium_income * 100
            expense_ratio = total_expenses / premium_income * 100
            combined_ratio = loss_ratio + expense_ratio
        else:
            loss_ratio = expense_ratio = combined_ratio = 0

        if premium_per_customer > frequency * severity + variable_expense:
            break_even_customers = fixed_expenses / (
                premium_per_customer - frequency * severity - variable_expense
            )
        else:
            break_even_customers = None

        st.session_state["portfolio_result"] = {
            "Premium Income": premium_income,
            "Expected Claims": expected_claims,
            "Expected Claim Count": expected_claim_count,
            "Total Expenses": total_expenses,
            "Underwriting Result": underwriting_result,
            "Loss Ratio": loss_ratio,
            "Expense Ratio": expense_ratio,
            "Combined Ratio": combined_ratio,
            "Break-even Customers": break_even_customers
        }

    if "portfolio_result" in st.session_state:
        r = st.session_state["portfolio_result"]
        st.divider()
        st.subheader("Portfolio results")
        show_metric_row([
            ("Premium income", money(r["Premium Income"])),
            ("Expected claims", money(r["Expected Claims"])),
            ("Underwriting result", money(r["Underwriting Result"]))
        ])
        show_metric_row([
            ("Loss ratio", f"{r['Loss Ratio']:.2f}%"),
            ("Expense ratio", f"{r['Expense Ratio']:.2f}%"),
            ("Combined ratio", f"{r['Combined Ratio']:.2f}%")
        ])

        if r["Combined Ratio"] < 100:
            st.success("The portfolio is showing an underwriting profit based on these assumptions.")
        elif r["Combined Ratio"] == 100:
            st.info("The portfolio is at underwriting break-even based on these assumptions.")
        else:
            st.error("The portfolio is showing an underwriting loss based on these assumptions.")

        if r["Break-even Customers"] is not None:
            st.metric("Break-even number of customers", f"{math.ceil(r['Break-even Customers']):,}")
        else:
            st.warning("Break-even cannot be calculated because the premium does not cover expected claims and variable expenses.")

        portfolio_df = pd.DataFrame({
            "Financial measure": [
                "Premium income", "Expected claim count", "Expected claims",
                "Total expenses", "Underwriting result", "Loss ratio",
                "Expense ratio", "Combined ratio"
            ],
            "Value": [
                r["Premium Income"], r["Expected Claim Count"], r["Expected Claims"],
                r["Total Expenses"], r["Underwriting Result"], f"{r['Loss Ratio']:.2f}%",
                f"{r['Expense Ratio']:.2f}%", f"{r['Combined Ratio']:.2f}%"
            ]
        })
        st.dataframe(portfolio_df, use_container_width=True, hide_index=True)


# ============================================================
# TAB 4 - FORMULA GUIDE
# ============================================================
with tabs[3]:
    st.header("Formula guide")
    st.caption("The formulas used in this academic prototype.")

    st.subheader("1. Cyber risk score")
    st.latex(r"\text{Risk Score}=\text{Missing Controls}\times 10+\text{Incident Points}+\text{Data Sensitivity Points}+\text{Company Size Points}")
    st.write("The score is capped at 100. A higher score indicates more risk in this illustrative scoring approach.")

    st.subheader("2. Expected claim cost")
    st.latex(r"\text{Expected Claim Cost}=\text{Claim Frequency}\times\text{Claim Severity}")

    st.subheader("3. Annual premium")
    st.latex(r"\text{Annual Premium}=\text{Expected Claim Cost}+\text{Expense Loading}+\text{Profit Margin}")

    st.subheader("4. Loss ratio")
    st.latex(r"\text{Loss Ratio}=\frac{\text{Expected Claims}}{\text{Premium Income}}\times 100")

    st.subheader("5. Expense ratio")
    st.latex(r"\text{Expense Ratio}=\frac{\text{Total Expenses}}{\text{Premium Income}}\times 100")

    st.subheader("6. Combined ratio")
    st.latex(r"\text{Combined Ratio}=\text{Loss Ratio}+\text{Expense Ratio}")

    st.subheader("7. Underwriting result")
    st.latex(r"\text{Underwriting Result}=\text{Premium Income}-\text{Expected Claims}-\text{Total Expenses}")

    st.subheader("8. Break-even number of customers")
    st.latex(r"\text{Break-even Customers}=\frac{\text{Fixed Expenses}}{\text{Premium per Customer}-\text{Expected Claim Cost per Customer}-\text{Variable Expense per Customer}}")

    st.warning(
        "All risk points, claim frequencies, claim amounts and financial assumptions are hypothetical. "
        "Actual cyber insurance pricing requires reliable claims data, actuarial analysis, "
        "policy wording and underwriting review."
    )

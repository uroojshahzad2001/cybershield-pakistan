import math
import streamlit as st
import pandas as pd

# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="CyberShield Pakistan | Actuarial Model",
    page_icon="🛡️",
    layout="wide"
)

# --------------------------------------------------
# DESIGN
# --------------------------------------------------

st.markdown("""
<style>
/* Main page */
.stApp {
    background-color: #F4F7FB !important;
}
[data-testid="stAppViewContainer"] {
    background-color: #F4F7FB !important;
}
[data-testid="stHeader"] {
    background-color: rgba(244, 247, 251, 0.95) !important;
}

/* Main text and headings */
.stApp, .stApp p, .stApp span, .stApp label,
.stApp li, .stMarkdown, [data-testid="stWidgetLabel"] {
    color: #243B55 !important;
}
h1, h2, h3, h4 {
    color: #183153 !important;
    font-weight: 700 !important;
}

/* Text, number, select and area inputs */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #243B55 !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}
[data-baseweb="select"] *,
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #243B55 !important;
}

/* Widget labels */
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: #243B55 !important;
    font-weight: 600 !important;
}

/* Tabs */
button[data-baseweb="tab"] {
    color: #243B55 !important;
    font-weight: 600 !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: #047857 !important;
}

/* Buttons */
.stButton button, .stDownloadButton button {
    background-color: #059669 !important;
    color: #FFFFFF !important;
    border: 1px solid #059669 !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}
.stButton button:hover, .stDownloadButton button:hover {
    background-color: #047857 !important;
    border-color: #047857 !important;
    color: #FFFFFF !important;
}

/* Metrics */
div[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 18px !important;
    border-radius: 12px !important;
    border: 1px solid #DCE4ED !important;
}
div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"],
div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    color: #183153 !important;
}

/* Alerts and information banners */
div[data-testid="stAlert"] {
    border-radius: 10px !important;
}
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #243B55 !important;
}

/* Tables and dividers */
div[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
}
hr {
    border-color: #CBD5E1 !important;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# FUNCTIONS
# --------------------------------------------------

def classify(score):
    if score <= 25:
        return "Low", 0.06
    elif score <= 50:
        return "Moderate", 0.10
    elif score <= 75:
        return "High", 0.16
    else:
        return "Very High", 0.24


def money(x):
    return f"PKR {x:,.0f}"


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🛡️ CyberShield Pakistan")
st.subheader("Cyber Insurance & Actuarial Risk Assessment Platform")

st.info(
    "Student prototype only. Scores, limits and premiums are illustrative. "
    "They are not actual insurance quotations or underwriting decisions."
)

# --------------------------------------------------
# TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "Company Risk Assessment",
    "Individual Premium",
    "Portfolio Financial Model",
    "Formula Guide"
])

# ==================================================
# TAB 1: COMPANY RISK ASSESSMENT
# ==================================================

with tab1:

    st.header("Company Risk Assessment")

    st.write(
        "Enter the company's details and cybersecurity practices "
        "to calculate an illustrative cyber risk score."
    )

    company_name = st.text_input("Company Name")

    business_type = st.selectbox(
        "Type of Business",
        [
            "Software Development House",
            "IT Consulting Company",
            "SaaS Company",
            "Cloud Service Provider",
            "Web and Mobile Application Developer",
            "Technology Startup"
        ]
    )

    col1, col2 = st.columns(2)

    with col1:
        employees = st.number_input(
            "Number of Employees",
            min_value=1,
            value=50
        )

        annual_revenue = st.number_input(
            "Annual Revenue (PKR)",
            min_value=0,
            value=10000000,
            step=100000
        )

    with col2:
        data_type = st.selectbox(
            "Type of Data Handled",
            [
                "Public Information",
                "Basic Customer Information",
                "Personal and Financial Information",
                "Sensitive and Confidential Information"
            ]
        )

        previous_incident = st.selectbox(
            "Has the company experienced a cyber incident?",
            ["No", "Yes", "Not Sure"]
        )

    st.subheader("Insurance Requirements")

    requested_limit = st.number_input(
        "Requested Insurance Coverage Limit (PKR)",
        min_value=100000,
        value=5000000,
        step=500000
    )

    deductible = st.number_input(
        "Deductible (PKR)",
        min_value=0,
        value=100000,
        step=10000
    )

    st.divider()

    st.subheader("Cybersecurity Controls")

    st.write(
        "Select Yes if the company has implemented the following security measures."
    )

    controls = {
        "Firewall": st.selectbox(
            "1. Does the company use a firewall?",
            ["Yes", "No", "Not Sure"],
            key="firewall"
        ),

        "Antivirus": st.selectbox(
            "2. Does the company use antivirus software?",
            ["Yes", "No", "Not Sure"],
            key="antivirus"
        ),

        "Multi-Factor Authentication": st.selectbox(
            "3. Does the company use multi-factor authentication (MFA)?",
            ["Yes", "No", "Not Sure"],
            key="mfa"
        ),

        "Data Backups": st.selectbox(
            "4. Does the company regularly back up its data?",
            ["Yes", "No", "Not Sure"],
            key="backups"
        ),

        "Employee Training": st.selectbox(
            "5. Does the company provide cybersecurity training?",
            ["Yes", "No", "Not Sure"],
            key="training"
        ),

        "Incident Response Plan": st.selectbox(
            "6. Does the company have an incident response plan?",
            ["Yes", "No", "Not Sure"],
            key="incident_plan"
        ),

        "Software Updates": st.selectbox(
            "7. Does the company regularly update its software?",
            ["Yes", "No", "Not Sure"],
            key="updates"
        ),

        "Security Testing": st.selectbox(
            "8. Does the company conduct security testing?",
            ["Yes", "No", "Not Sure"],
            key="testing"
        )
    }

    if st.button("Calculate Company Risk Score"):

        missing_controls = sum(
            1 for value in controls.values() if value != "Yes"
        )

        score = missing_controls * 10

        if previous_incident == "Yes":
            score += 15
        elif previous_incident == "Not Sure":
            score += 5

        if data_type == "Personal and Financial Information":
            score += 5
        elif data_type == "Sensitive and Confidential Information":
            score += 10

        if employees > 100:
            score += 5

        score = min(score, 100)

        category, frequency = classify(score)

        st.session_state["assessment"] = {
            "Company": company_name,
            "Business Type": business_type,
            "Employees": employees,
            "Annual Revenue": annual_revenue,
            "Risk Score": score,
            "Risk Category": category,
            "Claim Frequency": frequency,
            "Coverage Limit": requested_limit,
            "Deductible": deductible,
            "Controls": controls
        }

        st.success("Risk assessment completed!")

    if "assessment" in st.session_state:

        result = st.session_state["assessment"]

        st.divider()
        st.subheader("Risk Assessment Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Risk Score", f"{result['Risk Score']}/100")
        col2.metric("Risk Category", result["Risk Category"])
        col3.metric(
            "Assumed Claim Frequency",
            f"{result['Claim Frequency'] * 100:.0f}%"
        )

        st.progress(result["Risk Score"] / 100)

        if result["Risk Category"] == "Low":
            st.success("Low Risk: Company has relatively stronger security practices.")
        elif result["Risk Category"] == "Moderate":
            st.info("Moderate Risk: Some improvements may be required.")
        elif result["Risk Category"] == "High":
            st.warning("High Risk: Additional security improvements are recommended.")
        else:
            st.error("Very High Risk: Significant cybersecurity weaknesses identified.")

        st.subheader("Cybersecurity Controls Summary")

        control_df = pd.DataFrame({
            "Security Control": list(result["Controls"].keys()),
            "Company Response": list(result["Controls"].values())
        })

        st.dataframe(control_df, use_container_width=True)

        st.subheader("Company Information")

        st.write(f"**Company:** {result['Company']}")
        st.write(f"**Business Type:** {result['Business Type']}")
        st.write(f"**Employees:** {result['Employees']}")
        st.write(f"**Annual Revenue:** {money(result['Annual Revenue'])}")
        st.write(f"**Requested Coverage:** {money(result['Coverage Limit'])}")
        st.write(f"**Deductible:** {money(result['Deductible'])}")

        st.download_button(
            "Download Assessment Report",
            control_df.to_csv(index=False),
            file_name="cybersecurity_assessment.csv",
            mime="text/csv"
        )


# ==================================================
# TAB 2: INDIVIDUAL PREMIUM
# ==================================================

with tab2:

    st.header("Individual Premium Calculation")

    st.write(
        "Calculate an illustrative annual premium using expected claim cost, "
        "expenses and profit margin."
    )

    col1, col2 = st.columns(2)

    with col1:

        claim_frequency = st.number_input(
            "Expected Claim Frequency",
            min_value=0.0,
            max_value=1.0,
            value=0.10,
            step=0.01,
            format="%.2f"
        )

        claim_severity = st.number_input(
            "Expected Claim Severity (PKR)",
            min_value=0,
            value=500000,
            step=50000
        )

    with col2:

        expense_loading = st.slider(
            "Expense Loading (%)",
            min_value=0,
            max_value=100,
            value=20
        )

        profit_margin = st.slider(
            "Profit Margin (%)",
            min_value=0,
            max_value=100,
            value=10
        )

    if st.button("Calculate Annual Premium"):

        expected_loss = claim_frequency * claim_severity

        expense_amount = expected_loss * expense_loading / 100

        subtotal = expected_loss + expense_amount

        margin_amount = subtotal * profit_margin / 100

        annual_premium = subtotal + margin_amount

        st.divider()

        st.subheader("Premium Calculation Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Expected Claim Cost", money(expected_loss))
        col2.metric("Expenses", money(expense_amount))
        col3.metric("Annual Premium", money(annual_premium))

        premium_df = pd.DataFrame({
            "Component": [
                "Expected Claim Cost",
                "Expense Loading",
                "Profit Margin",
                "Final Annual Premium"
            ],
            "Amount (PKR)": [
                expected_loss,
                expense_amount,
                margin_amount,
                annual_premium
            ]
        })

        st.dataframe(premium_df, use_container_width=True)


# ==================================================
# TAB 3: PORTFOLIO FINANCIAL MODEL
# ==================================================

with tab3:

    st.header("Portfolio Financial Model")

    st.write(
        "Estimate the financial performance of a hypothetical cyber insurance portfolio."
    )

    customers = st.number_input(
        "Number of Insured Companies",
        min_value=1,
        value=100
    )

    premium_per_customer = st.number_input(
        "Annual Premium per Customer (PKR)",
        min_value=0,
        value=100000
    )

    frequency = st.number_input(
        "Expected Annual Claim Frequency",
        min_value=0.0,
        max_value=1.0,
        value=0.10,
        step=0.01,
        format="%.2f",
        key="portfolio_frequency"
    )

    severity = st.number_input(
        "Average Claim Amount (PKR)",
        min_value=0,
        value=500000,
        step=50000
    )

    variable_expense = st.number_input(
        "Variable Expense per Customer (PKR)",
        min_value=0,
        value=10000
    )

    fixed_expenses = st.number_input(
        "Total Fixed Expenses (PKR)",
        min_value=0,
        value=1000000
    )

    if st.button("Calculate Portfolio Performance"):

        premium_income = customers * premium_per_customer

        expected_claim_count = customers * frequency

        expected_claims = expected_claim_count * severity

        total_variable_expenses = customers * variable_expense

        total_expenses = total_variable_expenses + fixed_expenses

        underwriting_result = (
            premium_income - expected_claims - total_expenses
        )

        if premium_income > 0:
            loss_ratio = expected_claims / premium_income * 100
            expense_ratio = total_expenses / premium_income * 100
            combined_ratio = loss_ratio + expense_ratio
        else:
            loss_ratio = 0
            expense_ratio = 0
            combined_ratio = 0

        st.divider()

        st.subheader("Portfolio Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Premium Income", money(premium_income))
        col2.metric("Expected Claims", money(expected_claims))
        col3.metric("Underwriting Result", money(underwriting_result))

        col1, col2, col3 = st.columns(3)

        col1.metric("Loss Ratio", f"{loss_ratio:.2f}%")
        col2.metric("Expense Ratio", f"{expense_ratio:.2f}%")
        col3.metric("Combined Ratio", f"{combined_ratio:.2f}%")

        if combined_ratio < 100:
            st.success("The portfolio is showing an underwriting profit.")
        elif combined_ratio == 100:
            st.info("The portfolio is at underwriting break-even.")
        else:
            st.error("The portfolio is showing an underwriting loss.")

        if premium_per_customer > frequency * severity + variable_expense:

            break_even_customers = (
                fixed_expenses /
                (premium_per_customer - frequency * severity - variable_expense)
            )

            st.metric(
                "Break-even Number of Customers",
                f"{math.ceil(break_even_customers):,}"
            )

        else:
            st.warning(
                "Break-even cannot be calculated because the premium "
                "does not cover expected claims and variable expenses."
            )


# ==================================================
# TAB 4: FORMULA GUIDE
# ==================================================

with tab4:

    st.header("Formula Guide")

    st.subheader("1. Risk Score")

    st.write(
        "Risk Score = Missing Security Controls × 10 "
        "+ Previous Incident Points + Data Sensitivity Points "
        "+ Company Size Points"
    )

    st.subheader("2. Expected Claim Cost")

    st.latex(
        r"\text{Expected Claim Cost}="
        r"\text{Claim Frequency}\times\text{Claim Severity}"
    )

    st.subheader("3. Annual Premium")

    st.write(
        "Annual Premium = Expected Claim Cost + Expense Loading + Profit Margin"
    )

    st.subheader("4. Loss Ratio")

    st.latex(
        r"\text{Loss Ratio}="
        r"\frac{\text{Expected Claims}}{\text{Premium Income}}\times100"
    )

    st.subheader("5. Expense Ratio")

    st.latex(
        r"\text{Expense Ratio}="
        r"\frac{\text{Total Expenses}}{\text{Premium Income}}\times100"
    )

    st.subheader("6. Combined Ratio")

    st.write("Combined Ratio = Loss Ratio + Expense Ratio")

    st.subheader("7. Underwriting Result")

    st.write(
        "Underwriting Result = Premium Income - Expected Claims - Total Expenses"
    )

    st.subheader("8. Break-even Customers")

    st.latex(
        r"\text{Break-even Customers}="
        r"\frac{\text{Fixed Costs}}"
        r"{\text{Premium per Customer}-\text{Expected Claim Cost}-\text{Variable Cost per Customer}}"
    )

    st.warning(
        "All risk points, claim frequencies, claim amounts and financial "
        "assumptions are hypothetical. Actual insurance pricing requires "
        "reliable claims data, actuarial analysis and underwriting review."
    )
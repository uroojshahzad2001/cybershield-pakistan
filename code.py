import math
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="CyberShield Pakistan | Actuarial Model",
    page_icon="🛡️",
    layout="wide",
)

st.markdown(
    """
<style>
.stApp { background-color: #F7F9FC; }
h1, h2, h3 { color: #243B55; }
.stButton button, button[kind="primary"] {
    background-color: #10B981;
    color: white;
    border-radius: 8px;
    border: none;
}
div[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #E5E7EB;
}
</style>
""",
    unsafe_allow_html=True,
)

BUSINESS_TYPES = [
    "Software Development House",
    "IT Consulting Company",
    "SaaS Company",
    "Cloud Service Provider",
    "Web and Mobile Application Developer",
    "Technology Startup",
]

DATA_TYPES = [
    "Public Information",
    "Basic Customer Information",
    "Personal and Financial Information",
    "Sensitive and Confidential Information",
]

CONTROL_QUESTIONS = {
    "Firewall": "1. Does the company use a firewall?",
    "Antivirus": "2. Does the company use antivirus software?",
    "Multi-Factor Authentication": "3. Does the company use multi-factor authentication (MFA)?",
    "Data Backups": "4. Does the company regularly back up its data?",
    "Employee Training": "5. Does the company provide cybersecurity training?",
    "Incident Response Plan": "6. Does the company have an incident response plan?",
    "Software Updates": "7. Does the company regularly update its software?",
    "Security Testing": "8. Does the company conduct security testing?",
}


def classify(score: int) -> tuple[str, float]:
    if score <= 25:
        return "Low", 0.06
    if score <= 50:
        return "Moderate", 0.10
    if score <= 75:
        return "High", 0.16
    return "Very High", 0.24


def money(x: float) -> str:
    return f"PKR {x:,.0f}"


st.title("🛡️ CyberShield Pakistan")
st.subheader("Cyber Insurance & Actuarial Risk Assessment Platform")
st.caption(
    "Student prototype only. Scores, limits, and premiums are illustrative—not "
    "actual insurance quotations or underwriting decisions."
)

tabs = st.tabs([
    "1. Company risk assessment",
    "2. Individual premium",
    "3. Portfolio financial model",
    "4. Formula guide",
])

# ==================================================
# TAB 1: COMPANY RISK ASSESSMENT
# ==================================================
with tabs[0]:
    st.header("Company risk assessment")
    st.write("Enter company details and cybersecurity controls to compute an illustrative cyber risk score.")

    with st.form("company_risk_form"):
        company_name = st.text_input("Company name")
        c1, c2 = st.columns(2)
        with c1:
            business_type = st.selectbox("Type of business", BUSINESS_TYPES)
            employees = st.number_input("Number of employees", min_value=1, value=50)
            annual_revenue = st.number_input("Annual revenue (PKR)", min_value=0, value=10_000_000, step=100_000)
        with c2:
            data_type = st.selectbox("Type of data handled", DATA_TYPES)
            previous_incident = st.selectbox("Has the company experienced a cyber incident?", ["No", "Yes", "Not Sure"])
            requested_limit = st.number_input("Requested coverage limit (PKR)", min_value=100_000, value=5_000_000, step=500_000)

        deductible = st.number_input("Deductible (PKR)", min_value=0, value=100_000, step=10_000)

        st.markdown("#### Cybersecurity controls")
        controls = {}
        left, right = st.columns(2)
        for idx, (label, prompt) in enumerate(CONTROL_QUESTIONS.items()):
            target = left if idx % 2 == 0 else right
            with target:
                controls[label] = st.selectbox(prompt, ["Yes", "No", "Not Sure"], key=f"ctrl_{label}")

        submitted = st.form_submit_button("Calculate company risk score", type="primary")

    if submitted:
        missing_controls = sum(1 for v in controls.values() if v != "Yes")
        score = missing_controls * 10
        score += 15 if previous_incident == "Yes" else (5 if previous_incident == "Not Sure" else 0)
        if data_type == "Personal and Financial Information":
            score += 5
        elif data_type == "Sensitive and Confidential Information":
            score += 10
        if employees > 100:
            score += 5
        score = min(score, 100)

        category, frequency = classify(score)
        flags = []
        if score > 75:
            flags.append("Very high risk score")
        if previous_incident == "Yes":
            flags.append("Previous cyber incident needs review")
        if controls["Data Backups"] != "Yes":
            flags.append("Data backups are not confirmed as active")
        if controls["Multi-Factor Authentication"] != "Yes":
            flags.append("MFA is not confirmed as active")

        decision = (
            "Refer for specialist review"
            if score > 75
            else ("Request information / improvements" if flags else "Eligible for further underwriting review")
        )

        st.session_state["assessment"] = {
            "Company": company_name or "Unnamed Company",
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
            "Controls": controls,
            "Flags": flags,
            "Decision": decision,
        }

    result = st.session_state.get("assessment")
    if result:
        st.divider()
        m1, m2, m3 = st.columns(3)
        m1.metric("Risk score", f"{result['Risk Score']}/100")
        m2.metric("Risk category", result["Risk Category"])
        m3.metric("Assumed claim frequency", f"{result['Claim Frequency']:.0%}")
        st.progress(result["Risk Score"] / 100)

        st.info(f"Preliminary underwriting status: **{result['Decision']}**")
        if result["Flags"]:
            st.write("Items to review:")
            for flag in result["Flags"]:
                st.write(f"- {flag}")

        summary_df = pd.DataFrame([
            {"Field": "Company", "Value": result["Company"]},
            {"Field": "Business Type", "Value": result["Business Type"]},
            {"Field": "Employees", "Value": f"{result['Employees']:,}"},
            {"Field": "Annual Revenue", "Value": money(result["Annual Revenue"])},
            {"Field": "Data Handled", "Value": result["Data Type"]},
            {"Field": "Previous Incident", "Value": result["Previous Incident"]},
            {"Field": "Requested Coverage", "Value": money(result["Coverage Limit"])},
            {"Field": "Deductible", "Value": money(result["Deductible"])},
        ])
        st.dataframe(summary_df, use_container_width=True, hide_index=True)

        control_df = pd.DataFrame([
            {"Security Control": k, "Company Response": v}
            for k, v in result["Controls"].items()
        ])
        st.dataframe(control_df, use_container_width=True, hide_index=True)

        st.download_button(
            "Download assessment report (CSV)",
            control_df.to_csv(index=False),
            file_name="cybersecurity_assessment.csv",
            mime="text/csv",
        )

# ==================================================
# TAB 2: INDIVIDUAL PREMIUM
# ==================================================
with tabs[1]:
    st.header("Individual premium calculation")
    st.write("Calculate an illustrative annual premium using expected claim cost, expense loading, and profit margin.")

    assessment = st.session_state.get("assessment")
    default_freq = assessment["Claim Frequency"] if assessment else 0.10
    if assessment:
        st.caption(f"Using **{assessment['Company']}** ({assessment['Risk Category']} risk) as the default frequency.")

    c1, c2 = st.columns(2)
    with c1:
        claim_frequency = st.number_input("Expected claim frequency", min_value=0.0, max_value=1.0, value=float(default_freq), step=0.01, format="%.2f")
        claim_severity = st.number_input("Expected claim severity (PKR)", min_value=0, value=500_000, step=50_000)
    with c2:
        expense_loading = st.slider("Expense loading (%)", min_value=0, max_value=100, value=20)
        profit_margin = st.slider("Profit margin (%)", min_value=0, max_value=100, value=10)

    expected_loss = claim_frequency * claim_severity
    expense_amount = expected_loss * expense_loading / 100
    subtotal = expected_loss + expense_amount
    margin_amount = subtotal * profit_margin / 100
    annual_premium = subtotal + margin_amount

    m1, m2, m3 = st.columns(3)
    m1.metric("Expected claim cost", money(expected_loss))
    m2.metric("Expenses", money(expense_amount))
    m3.metric("Annual premium", money(annual_premium))

    st.dataframe(
        pd.DataFrame([
            {"Step": "Expected claim cost", "Formula": f"{claim_frequency:.2f} × {money(claim_severity)}", "Amount (PKR)": expected_loss},
            {"Step": "Expense loading", "Formula": f"{expense_loading}% × expected claim cost", "Amount (PKR)": expense_amount},
            {"Step": "Subtotal", "Formula": "Expected claim cost + expenses", "Amount (PKR)": subtotal},
            {"Step": "Profit margin", "Formula": f"{profit_margin}% × subtotal", "Amount (PKR)": margin_amount},
            {"Step": "Final annual premium", "Formula": "Subtotal + profit margin", "Amount (PKR)": annual_premium},
        ]),
        use_container_width=True,
        hide_index=True,
    )

# ==================================================
# TAB 3: PORTFOLIO FINANCIAL MODEL
# ==================================================
with tabs[2]:
    st.header("Portfolio financial model")
    st.write("Estimate income, claims, expenses, performance ratios, and break-even for a hypothetical portfolio.")

    c1, c2, c3 = st.columns(3)
    with c1:
        customers = st.number_input("Number of insured companies", min_value=1, value=100)
        premium_per_customer = st.number_input("Annual premium per customer (PKR)", min_value=0, value=100_000)
    with c2:
        frequency = st.number_input("Expected annual claim frequency", min_value=0.0, max_value=1.0, value=0.10, step=0.01, format="%.2f", key="portfolio_frequency")
        severity = st.number_input("Average claim amount (PKR)", min_value=0, value=500_000, step=50_000)
    with c3:
        variable_expense = st.number_input("Variable expense per customer (PKR)", min_value=0, value=10_000)
        fixed_expenses = st.number_input("Total fixed expenses (PKR)", min_value=0, value=1_000_000)

    premium_income = customers * premium_per_customer
    expected_claim_count = customers * frequency
    expected_claims = expected_claim_count * severity
    total_variable_expenses = customers * variable_expense
    total_expenses = total_variable_expenses + fixed_expenses
    underwriting_result = premium_income - expected_claims - total_expenses

    loss_ratio = (expected_claims / premium_income * 100) if premium_income else 0.0
    expense_ratio = (total_expenses / premium_income * 100) if premium_income else 0.0
    combined_ratio = loss_ratio + expense_ratio

    expected_claim_per_customer = frequency * severity
    contribution = premium_per_customer - expected_claim_per_customer - variable_expense
    breakeven = math.ceil(fixed_expenses / contribution) if contribution > 0 else None

    st.divider()
    m1, m2, m3 = st.columns(3)
    m1.metric("Premium income", money(premium_income))
    m2.metric("Expected claims", money(expected_claims))
    m3.metric("Underwriting result", money(underwriting_result), delta="Surplus" if underwriting_result >= 0 else "Deficit", delta_color="normal" if underwriting_result >= 0 else "inverse")

    st.subheader("Full numerical chain")
    st.dataframe(
        pd.DataFrame([
            {"Item": "Premium income", "Formula": "Customers × premium", "Calculation": f"{customers:,} × {money(premium_per_customer)}", "Result": money(premium_income)},
            {"Item": "Expected claim count", "Formula": "Customers × frequency", "Calculation": f"{customers:,} × {frequency:.2f}", "Result": f"{expected_claim_count:,.2f}"},
            {"Item": "Expected claims", "Formula": "Claim count × severity", "Calculation": f"{expected_claim_count:,.2f} × {money(severity)}", "Result": money(expected_claims)},
            {"Item": "Variable expenses", "Formula": "Customers × variable cost", "Calculation": f"{customers:,} × {money(variable_expense)}", "Result": money(total_variable_expenses)},
            {"Item": "Total expenses", "Formula": "Fixed + variable", "Calculation": f"{money(fixed_expenses)} + {money(total_variable_expenses)}", "Result": money(total_expenses)},
            {"Item": "Underwriting result", "Formula": "Premium − claims − expenses", "Calculation": f"{money(premium_income)} − {money(expected_claims)} − {money(total_expenses)}", "Result": money(underwriting_result)},
        ]),
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Insurance performance ratios")
    r1, r2, r3 = st.columns(3)
    r1.metric("Loss ratio", f"{loss_ratio:.2f}%")
    r2.metric("Expense ratio", f"{expense_ratio:.2f}%")
    r3.metric("Combined ratio", f"{combined_ratio:.2f}%")

    if combined_ratio < 100:
        st.success("Combined ratio below 100%: underwriting surplus under these assumptions.")
    elif combined_ratio > 100:
        st.error("Combined ratio above 100%: underwriting loss under these assumptions.")
    else:
        st.info("Combined ratio is 100%: underwriting break-even.")

    st.subheader("Break-even customers")
    if breakeven is not None:
        st.write(f"Expected claim cost per customer: **{money(expected_claim_per_customer)}**")
        st.write(f"Contribution per customer: **{money(contribution)}**")
        st.latex(r"\text{Break-even Customers}=\frac{\text{Fixed Costs}}{\text{Premium per Customer}-\text{Expected Claim Cost}-\text{Variable Cost per Customer}}")
        st.metric("Break-even customers", f"{breakeven:,}")
    else:
        st.warning("Break-even cannot be calculated because the premium does not cover expected claims and variable expenses.")

# ==================================================
# TAB 4: FORMULA GUIDE
# ==================================================
with tabs[3]:
    st.header("Formula guide")
    st.table(
        pd.DataFrame([
            ("Risk score", "(Missing controls × 10) + incident + data sensitivity + size points (max 100)"),
            ("Expected claim cost", "Claim frequency × claim severity"),
            ("Annual premium", "Expected claim cost + expense loading + profit margin"),
            ("Loss ratio", "(Expected claims ÷ premium income) × 100"),
            ("Expense ratio", "(Total expenses ÷ premium income) × 100"),
            ("Combined ratio", "Loss ratio + expense ratio"),
            ("Underwriting result", "Premium income − expected claims − total expenses"),
            ("Break-even customers", "Fixed costs ÷ (premium − expected claim cost − variable cost)"),
        ], columns=["Measure", "Formula"])
    )
    st.latex(r"\text{Expected Claim Cost}=\text{Claim Frequency}\times\text{Claim Severity}")
    st.latex(r"\text{Loss Ratio}=\frac{\text{Expected Claims}}{\text{Premium Income}}\times 100")
    st.latex(r"\text{Expense Ratio}=\frac{\text{Total Expenses}}{\text{Premium Income}}\times 100")
    st.latex(r"\text{Break-even Customers}=\frac{\text{Fixed Costs}}{\text{Premium per Customer}-\text{Expected Claim Cost}-\text{Variable Cost per Customer}}")
    st.warning("All risk points, claim frequencies, claim amounts, and financial assumptions are hypothetical.")

st.divider()
st.caption("CyberShield Pakistan | Student prototype | No real policies, payments, or claims are processed.")

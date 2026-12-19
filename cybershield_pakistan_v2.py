import math
import streamlit as st
import pandas as pd

st.set_page_config(page_title="CyberShield Pakistan | Actuarial Model", page_icon="🛡️", layout="wide")
st.title("🛡️ CyberShield Pakistan")
st.subheader("Cyber Insurance Underwriting & Actuarial Pricing Prototype")
st.caption("Academic demonstration only. All assumptions are hypothetical, not quotations or validated insurance rates.")

def classify(score):
    if score <= 25: return "Low", 0.06
    if score <= 50: return "Moderate", 0.10
    if score <= 75: return "High", 0.16
    return "Very High", 0.24

def money(x):
    return f"PKR {x:,.0f}"

tabs = st.tabs(["1. Company risk assessment", "2. Individual premium", "3. Portfolio financial model", "4. Formula guide"])

with tabs[0]:
    st.header("Company application and cybersecurity assessment")
    with st.form("risk_form"):
        c1, c2 = st.columns(2)
        with c1:
            company = st.text_input("Company name", "ABC Software House")
            business = st.selectbox("Business type", ["Software development house", "IT consulting company", "SaaS company", "Cloud service provider", "Web/mobile application developer", "Technology startup"])
            employees = st.number_input("Number of employees", min_value=1, value=50)
            revenue = st.number_input("Annual revenue (PKR)", min_value=0, value=20_000_000, step=1_000_000)
            data_type = st.selectbox("Most sensitive data handled", ["Basic business information", "Customer personal information", "Financial/payment information", "Sensitive client information", "Combination of these"])
        with c2:
            previous = st.selectbox("Cyber incident in last 3 years?", ["No", "Yes", "Not sure"])
            limit = st.number_input("Requested coverage limit (PKR)", min_value=100_000, value=5_000_000, step=500_000)
            deductible = st.number_input("Requested deductible (PKR)", min_value=0, value=100_000, step=25_000)
        st.markdown("#### Cybersecurity controls")
        a, b = st.columns(2)
        with a:
            firewall = st.checkbox("Firewall installed and maintained", True)
            antivirus = st.checkbox("Antivirus / endpoint protection", True)
            mfa = st.checkbox("Multi-factor authentication (MFA)", True)
            backups = st.checkbox("Regular, tested backups", False)
        with b:
            training = st.checkbox("Employee cybersecurity training", False)
            response = st.checkbox("Written incident response plan", True)
            updates = st.checkbox("Regular software/security updates", True)
            testing = st.checkbox("Security testing / vulnerability assessment", True)
        submitted = st.form_submit_button("Assess company risk", type="primary")

    if submitted:
        controls = {"Firewall": firewall, "Antivirus": antivirus, "MFA": mfa, "Backups": backups,
                    "Employee training": training, "Incident response plan": response,
                    "Regular updates": updates, "Security testing": testing}
        score = sum(not x for x in controls.values()) * 10
        score += 10 if previous == "Yes" else (5 if previous == "Not sure" else 0)
        score += 8 if data_type in ["Financial/payment information", "Sensitive client information", "Combination of these"] else (5 if data_type == "Customer personal information" else 0)
        score += 5 if employees >= 250 else 0
        score = min(score, 100)
        category, freq = classify(score)
        flags = []
        if score > 75: flags.append("Very high risk score")
        if previous == "Yes": flags.append("Previous cyber incident needs review")
        if not backups: flags.append("No regular backups reported")
        if not mfa: flags.append("MFA is not enabled")
        decision = "Refer for specialist review" if score > 75 else ("Request information / improvements" if flags else "Eligible for further underwriting review")
        st.session_state["assessment"] = {"company": company, "business": business, "employees": employees,
            "revenue": revenue, "previous": previous, "limit": limit, "deductible": deductible,
            "controls": controls, "score": score, "category": category, "frequency": freq,
            "flags": flags, "decision": decision}

    a = st.session_state.get("assessment")
    if a:
        st.divider()
        x, y, z = st.columns(3)
        x.metric("Illustrative risk score", f'{a["score"]}/100')
        y.metric("Risk category", a["category"])
        z.metric("Assumed annual claim frequency", f'{a["frequency"]:.0%}')
        st.progress(a["score"] / 100)
        st.info(f'Preliminary underwriting status: **{a["decision"]}**')
        if a["flags"]:
            st.write("Items to review:")
            for flag in a["flags"]: st.write(f"- {flag}")
        st.dataframe(pd.DataFrame([{"Control": k, "Status": "In place" if v else "Missing"} for k, v in a["controls"].items()]), use_container_width=True, hide_index=True)
        st.caption("This is a simplified teaching score, not a cybersecurity certification or actual underwriting rule.")

with tabs[1]:
    st.header("Individual company premium calculation")
    a = st.session_state.get("assessment")
    if not a:
        st.warning("Complete the company risk assessment first.")
    else:
        st.write(f'Premium estimate for **{a["company"]}**')
        c1, c2 = st.columns(2)
        with c1:
            severity = st.number_input("Expected average claim severity (PKR)", min_value=50_000, value=500_000, step=50_000)
            expense = st.number_input("Expense allowance per policy (PKR)", min_value=0, value=20_000, step=5_000)
        with c2:
            margin = st.slider("Risk / profit margin", 0, 100, 25)
            frequency = st.number_input("Annual claim frequency (%)", min_value=1, max_value=100, value=int(a["frequency"] * 100))
        probability = frequency / 100
        risk_premium = probability * severity
        technical = risk_premium + expense
        indicated = technical * (1 + margin / 100)
        st.dataframe(pd.DataFrame([
            {"Calculation step": "Expected loss / risk premium", "Formula": f"{probability:.0%} × {money(severity)}", "Amount (PKR)": risk_premium},
            {"Calculation step": "Expense allowance", "Formula": "Entered assumption", "Amount (PKR)": expense},
            {"Calculation step": "Technical premium", "Formula": "Expected loss + expenses", "Amount (PKR)": technical},
            {"Calculation step": "Margin", "Formula": f"{margin}% × technical premium", "Amount (PKR)": indicated - technical},
            {"Calculation step": "Indicated annual premium", "Formula": "Technical premium + margin", "Amount (PKR)": indicated}
        ]), use_container_width=True, hide_index=True)
        st.metric("Illustrative annual premium", money(indicated))
        st.caption("Real pricing also considers limits, deductibles, exclusions, coverage, reinsurance, taxes, uncertainty and credible claims data.")

with tabs[2]:
    st.header("Insurance company annual financial model")
    st.write("Change these assumptions to calculate portfolio income, claims, expenses, ratios and break-even.")
    c1, c2, c3 = st.columns(3)
    with c1:
        customers = st.number_input("Number of insured customers", min_value=1, value=100, step=10)
        premium = st.number_input("Average annual premium per customer (PKR)", min_value=1, value=200_000, step=10_000)
    with c2:
        frequency = st.number_input("Annual claim frequency (%)", min_value=0.0, max_value=100.0, value=10.0, step=1.0)
        severity = st.number_input("Average claim severity (PKR)", min_value=0, value=500_000, step=25_000)
    with c3:
        fixed = st.number_input("Annual fixed expenses (PKR)", min_value=0, value=2_000_000, step=100_000)
        variable_each = st.number_input("Variable expense per customer (PKR)", min_value=0, value=10_000, step=1_000)

    income = customers * premium
    claim_count = customers * frequency / 100
    claims = claim_count * severity
    variable = customers * variable_each
    expenses = fixed + variable
    result = income - claims - expenses
    loss_ratio = claims / income * 100 if income else 0
    expense_ratio = expenses / income * 100 if income else 0
    combined = loss_ratio + expense_ratio
    expected_claim_per_customer = frequency / 100 * severity
    contribution = premium - expected_claim_per_customer - variable_each
    breakeven = math.ceil(fixed / contribution) if contribution > 0 else None

    st.divider()
    x, y, z = st.columns(3)
    x.metric("Annual premium income", money(income))
    y.metric("Expected annual claims", money(claims))
    z.metric("Total expenses", money(expenses))
    st.metric("Underwriting result before other items", money(result), delta="Surplus" if result >= 0 else "Deficit", delta_color="normal" if result >= 0 else "inverse")
    st.subheader("Full numerical chain")
    st.dataframe(pd.DataFrame([
        {"Item": "Premium income", "Formula": "Customers × annual premium", "Calculation": f"{customers:,} × {money(premium)}", "Result": money(income)},
        {"Item": "Expected claim count", "Formula": "Customers × frequency", "Calculation": f"{customers:,} × {frequency:.1f}%", "Result": f"{claim_count:,.1f} claims"},
        {"Item": "Expected claims cost", "Formula": "Claim count × severity", "Calculation": f"{claim_count:,.1f} × {money(severity)}", "Result": money(claims)},
        {"Item": "Variable expenses", "Formula": "Customers × variable expense", "Calculation": f"{customers:,} × {money(variable_each)}", "Result": money(variable)},
        {"Item": "Total expenses", "Formula": "Fixed + variable", "Calculation": f"{money(fixed)} + {money(variable)}", "Result": money(expenses)},
        {"Item": "Underwriting result", "Formula": "Premium − claims − expenses", "Calculation": f"{money(income)} − {money(claims)} − {money(expenses)}", "Result": money(result)}
    ]), use_container_width=True, hide_index=True)
    st.subheader("Insurance performance ratios")
    r1, r2, r3 = st.columns(3)
    r1.metric("Loss ratio", f"{loss_ratio:.1f}%")
    r2.metric("Expense ratio", f"{expense_ratio:.1f}%")
    r3.metric("Combined ratio", f"{combined:.1f}%")
    if combined < 100: st.success("Combined ratio below 100%: underwriting surplus under these assumptions.")
    elif combined > 100: st.warning("Combined ratio above 100%: underwriting loss under these assumptions.")
    else: st.info("Combined ratio is 100%: claims and expenses equal premium income.")
    st.subheader("Break-even customer calculation")
    if breakeven is not None:
        st.write(f"Expected claim cost per customer: **{money(expected_claim_per_customer)}**")
        st.write(f"Contribution per customer: **{money(contribution)}**")
        st.latex(r"\\text{Break-even customers}=\\frac{\\text{Fixed costs}}{\\text{Premium per customer}-\\text{Expected claim cost}-\\text{Variable cost per customer}}")
        st.metric("Break-even customers", f"{breakeven:,}")
    else:
        st.error("Contribution per customer is zero or negative. The current assumptions cannot cover expected claims and variable expenses.")
    st.caption("This model excludes investment income, reinsurance, taxes, commissions, reserves, capital costs and catastrophe accumulation.")

with tabs[3]:
    st.header("Formula cheat sheet")
    st.table(pd.DataFrame([
        ("Premium income", "Customers × annual premium per customer"),
        ("Expected claim count", "Customers × claim frequency"),
        ("Expected claims", "Expected claim count × average claim severity"),
        ("Underwriting result", "Premium income − claims − expenses"),
        ("Loss ratio", "Claims ÷ premium × 100"),
        ("Expense ratio", "Expenses ÷ premium × 100"),
        ("Combined ratio", "(Claims + expenses) ÷ premium × 100"),
        ("Break-even customers", "Fixed costs ÷ contribution per customer"),
        ("Risk premium", "Probability of claim × average claim severity"),
        ("Indicated premium", "Risk premium + expenses + margin")
    ], columns=["Measure", "Formula"]))
    st.info("For real cyber insurance, frequency and severity should be estimated from suitable historical claims data and adjusted for limits, deductibles, coverage wording, inflation, reinsurance and uncertainty. The risk-score-to-frequency mapping here is only illustrative.")

st.divider()
st.caption("CyberShield Pakistan | Academic InsurTech prototype | No real policies, payments or claims are processed.")

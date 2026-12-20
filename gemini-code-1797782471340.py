import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Univariate Time Series Modelling & Forecasting",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------------
# CUSTOM THEME STYLING (Dark Navy Blue, Teal Green, Pure White)
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
        /* Main background */
        .stApp {
            background-color: #F4F7FA;
            color: #0B1F3A;
        }
        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #0B1F3A;
            color: #FFFFFF;
        }
        [data-testid="stSidebar"] * {
            color: #FFFFFF !important;
        }
        [data-testid="stSidebar"] .stSelectbox label,
        [data-testid="stSidebar"] p {
            color: #CCFBF1 !important;
        }
        [data-testid="stSidebar"] div[data-baseweb="select"] > div {
            background-color: #162E50 !important;
            border-color: #0D9488 !important;
            color: #FFFFFF !important;
        }
        /* Slide container card */
        .slide-card {
            background-color: #FFFFFF;
            border-radius: 14px;
            padding: 2rem 2.4rem;
            box-shadow: 0 8px 24px rgba(11, 31, 58, 0.08);
            border-top: 6px solid #0D9488;
            margin-bottom: 1.2rem;
        }
        /* Hero / Title & Thank You slide */
        .hero-slide {
            background: linear-gradient(135deg, #0B1F3A 0%, #12345B 65%, #0D9488 100%);
            color: #FFFFFF;
            border-radius: 16px;
            padding: 4rem 3rem;
            text-align: center;
            box-shadow: 0 12px 30px rgba(11, 31, 58, 0.25);
            margin-bottom: 1.2rem;
        }
        .hero-badge {
            display: inline-block;
            background-color: rgba(20, 184, 166, 0.22);
            border: 1px solid #14B8A6;
            color: #CCFBF1;
            padding: 0.35rem 1.1rem;
            border-radius: 999px;
            font-size: 0.9rem;
            font-weight: 600;
            letter-spacing: 0.04em;
            margin-bottom: 1.2rem;
        }
        .hero-title {
            font-size: 2.7rem;
            font-weight: 800;
            line-height: 1.2;
            margin-bottom: 0.8rem;
            color: #FFFFFF;
        }
        .hero-subtitle {
            font-size: 1.25rem;
            color: #E2E8F0;
            margin-bottom: 2.2rem;
        }
        .hero-meta-grid {
            display: flex;
            justify-content: center;
            flex-wrap: wrap;
            gap: 2rem;
            border-top: 1px solid rgba(255, 255, 255, 0.2);
            padding-top: 1.6rem;
            margin-top: 1.2rem;
        }
        .hero-meta-item {
            text-align: center;
            min-width: 170px;
        }
        .hero-meta-label {
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #99F6E4;
            margin-bottom: 0.25rem;
        }
        .hero-meta-value {
            font-size: 1.05rem;
            font-weight: 600;
            color: #FFFFFF;
        }
        /* Slide header */
        .slide-kicker {
            color: #0D9488;
            font-size: 0.85rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.2rem;
        }
        .slide-title {
            color: #0B1F3A;
            font-size: 2rem;
            font-weight: 800;
            margin-top: 0;
            margin-bottom: 1rem;
            border-bottom: 2px solid #E2E8F0;
            padding-bottom: 0.5rem;
        }
        /* Info & Highlight boxes */
        .formula-box {
            background-color: #0B1F3A;
            color: #FFFFFF;
            border-left: 5px solid #14B8A6;
            border-radius: 10px;
            padding: 1rem 1.4rem;
            margin: 0.8rem 0;
            text-align: center;
        }
        .answer-box {
            background-color: #CCFBF1;
            border: 2px solid #0D9488;
            color: #0B1F3A;
            border-radius: 10px;
            padding: 0.8rem 1.2rem;
            font-weight: 700;
            font-size: 1.15rem;
            text-align: center;
            margin: 0.8rem 0;
        }
        .key-point {
            background-color: #F0FDFA;
            border-left: 4px solid #0D9488;
            padding: 0.85rem 1.1rem;
            border-radius: 0 8px 8px 0;
            margin: 0.8rem 0;
            color: #0B1F3A;
        }
        /* Navigation buttons */
        div.stButton > button {
            background-color: #0B1F3A;
            color: #FFFFFF;
            border: none;
            border-radius: 8px;
            padding: 0.55rem 1.4rem;
            font-weight: 600;
            transition: all 0.2s ease;
        }
        div.stButton > button:hover {
            background-color: #0D9488;
            color: #FFFFFF;
        }
        div.stButton > button:disabled {
            background-color: #CBD5E1;
            color: #64748B;
        }
        /* Progress bar */
        .stProgress > div > div > div > div {
            background-color: #0D9488;
        }
        /* Hide default Streamlit footer */
        footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# SLIDE TITLES (ALL 40 IN EXACT ORIGINAL ORDER)
# -----------------------------------------------------------------------------
SLIDE_TITLES = [
    "Title",
    "What is a Univariate Time Series Model?",
    "Univariate vs Structural Models",
    "Introduction to Stationarity",
    "Strict Stationarity",
    "Non-Stationarity",
    "Weak Stationarity",
    "Strict vs Weak Stationarity",
    "Autocovariance",
    "Autocorrelation",
    "ACF and Correlogram",
    "White Noise",
    "Testing Significance of Autocorrelation",
    "Individual Autocorrelation Example",
    "Box-Pierce Test",
    "Box-Pierce Final Decision",
    "Ljung-Box Test",
    "Ljung-Box Final Decision",
    "Box-Pierce vs Ljung-Box",
    "Moving Average Processes",
    "MA(1) and MA(2)",
    "Autoregressive Processes",
    "AR(1) and AR(2)",
    "Stationarity Condition for AR(1)",
    "Partial Autocorrelation Function (PACF)",
    "ARMA Processes",
    "Difference Between AR, MA and ARMA",
    "ACF and PACF for AR, MA and ARMA",
    "Box-Jenkins Approach",
    "Identification and Estimation",
    "Diagnostic Checking in Box-Jenkins",
    "What Happens If Model Not Suitable?",
    "Exponential Smoothing",
    "Smoothing Constant (Alpha)",
    "Forecasting in Econometrics",
    "One-Step-Ahead and Multi-Step-Ahead Forecasting",
    "Forecast Errors",
    "Measuring Forecast Accuracy (MAE, MSE, RMSE)",
    "Conclusion",
    "Thank You",
]

TOTAL_SLIDES = len(SLIDE_TITLES)

# -----------------------------------------------------------------------------
# SESSION STATE FOR NAVIGATION
# -----------------------------------------------------------------------------
if "slide_idx" not in st.session_state:
    st.session_state.slide_idx = 0

def go_prev():
    if st.session_state.slide_idx > 0:
        st.session_state.slide_idx -= 1

def go_next():
    if st.session_state.slide_idx < TOTAL_SLIDES - 1:
        st.session_state.slide_idx += 1

def jump_to():
    st.session_state.slide_idx = st.session_state.sidebar_selector

# -----------------------------------------------------------------------------
# COLOR PALETTE FOR MATPLOTLIB CHARTS
# -----------------------------------------------------------------------------
NAVY = "#0B1F3A"
TEAL = "#0D9488"
TEAL_LIGHT = "#14B8A6"
SLATE = "#64748B"
RED_ACCENT = "#DC2626"

def style_ax(ax, title="", xlabel="", ylabel=""):
    ax.set_facecolor("#FFFFFF")
    ax.set_title(title, color=NAVY, fontsize=12, fontweight="bold", pad=10)
    ax.set_xlabel(xlabel, color=NAVY, fontsize=10)
    ax.set_ylabel(ylabel, color=NAVY, fontsize=10)
    ax.tick_params(colors=NAVY, labelsize=9)
    ax.grid(True, linestyle="--", alpha=0.35, color=SLATE)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    for spine in ["left", "bottom"]:
        ax.spines[spine].set_color("#CBD5E1")

# -----------------------------------------------------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## 📊 Presentation Menu")
    st.markdown("**Chapter 5:** Univariate Time Series Modelling & Forecasting")
    st.markdown("---")

    options = list(range(TOTAL_SLIDES))
    st.selectbox(
        "Jump to any slide:",
        options=options,
        index=st.session_state.slide_idx,
        format_func=lambda i: f"{i + 1}. {SLIDE_TITLES[i]}",
        key="sidebar_selector",
        on_change=jump_to,
    )

    st.markdown("---")
    st.markdown(f"**Progress:** Slide **{st.session_state.slide_idx + 1}** of **{TOTAL_SLIDES}**")
    st.progress((st.session_state.slide_idx + 1) / TOTAL_SLIDES)

    st.markdown("---")
    st.markdown(
        """
        **Presenter:** Urooj Shahzad  
        **Instructor:** Syed Waleed Mehmood Wasti  
        **Course:** Introductory Econometrics for Finance  
        **Date:** 22 December 2026
        """
    )

# -----------------------------------------------------------------------------
# HELPER FUNCTIONS FOR SLIDE LAYOUT & SPEAKER NOTES
# -----------------------------------------------------------------------------
def slide_header(num, section, title):
    st.markdown(
        f"""
        <div class="slide-kicker">Slide {num} of {TOTAL_SLIDES} &nbsp;|&nbsp; {section}</div>
        <h2 class="slide-title">{title}</h2>
        """,
        unsafe_allow_html=True,
    )

def speaker_notes(text):
    with st.expander("🎤 Speaker Notes — What to say while presenting"):
        st.markdown(f'"{text}"')

# -----------------------------------------------------------------------------
# SLIDE CONTENT RENDERER
# -----------------------------------------------------------------------------
idx = st.session_state.slide_idx
num = idx + 1

# Top compact progress indicator
st.progress(num / TOTAL_SLIDES)

if num == 1:
    st.markdown(
        """
        <div class="hero-slide">
            <div class="hero-badge">CHAPTER 5 &nbsp;•&nbsp; INTRODUCTORY ECONOMETRICS FOR FINANCE</div>
            <div class="hero-title">Univariate Time Series<br>Modelling and Forecasting</div>
            <div class="hero-subtitle">Financial Econometrics — Beginner-Friendly Interactive Presentation</div>
            <div class="hero-meta-grid">
                <div class="hero-meta-item">
                    <div class="hero-meta-label">Presented By</div>
                    <div class="hero-meta-value">Urooj Shahzad</div>
                </div>
                <div class="hero-meta-item">
                    <div class="hero-meta-label">Course Instructor</div>
                    <div class="hero-meta-value">Syed Waleed Mehmood Wasti</div>
                </div>
                <div class="hero-meta-item">
                    <div class="hero-meta-label">Presentation Date</div>
                    <div class="hero-meta-value">22 December 2026</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    speaker_notes(
        "Good morning everyone. Today I am presenting Chapter 5 from Introductory Econometrics for Finance: "
        "Univariate Time Series Modelling and Forecasting. I will walk through every core concept in simple language, "
        "with clear formulas, step-by-step numerical examples, and interactive visuals."
    )

elif num == 2:
    slide_header(num, "Introduction", "What is a Univariate Time Series Model?")
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown(
            """
            - **Simple definition:** A univariate time series model uses the **past information of one variable** to predict its future.
            - **What it means:** We study only **one variable** (like a stock price) recorded over different periods of time.
            - **Why it is important:** It allows us to spot patterns in historical data and make simple, data-driven forecasts without needing dozens of outside variables.
            """
        )
        df = pd.DataFrame({
            "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            "Stock Price": ["100", "105", "103", "108", "110", "?"]
        })
        st.table(df)
    with col2:
        fig, ax = plt.subplots(figsize=(5.5, 3.6))
        days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
        prices = [100, 105, 103, 108, 110]
        ax.plot(days, prices, marker="o", linewidth=2.5, markersize=8, color=TEAL, label="Past Stock Prices")
        ax.plot(["Fri", "Sat"], [110, 112], linestyle="--", marker="o", markersize=8, color=NAVY, label="Forecast (?)")
        style_ax(ax, "One Variable Over Time", "Day", "Stock Price")
        ax.legend()
        st.pyplot(fig)
        plt.close(fig)
    speaker_notes(
        "We are only studying one variable, which is the stock price. We are using its previous values to understand "
        "what might happen next. This is called a univariate time series model."
    )

elif num == 3:
    slide_header(num, "Introduction", "Univariate vs Structural Models")
    st.markdown(
        """
        Both models can be used to predict stock prices, **but they use different information.**
        """
    )
    comp = pd.DataFrame({
        "Feature": [
            "Information used",
            "Number of variables",
            "Main focus",
            "Example inputs",
        ],
        "Univariate Model": [
            "Uses previous stock prices",
            "Focuses on one variable",
            "Looks at past patterns",
            "Previous share prices",
        ],
        "Structural Model": [
            "Uses stock prices and other economic variables",
            "Considers relationships between variables",
            "Looks at factors affecting stock prices",
            "Interest rates, inflation, and company earnings",
        ],
    })
    st.table(comp)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="key-point"><b>Univariate Example:</b> We use previous stock prices to estimate tomorrow\'s price.</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="key-point"><b>Structural Example:</b> We consider interest rates, inflation, and company profits to estimate tomorrow\'s price.</div>', unsafe_allow_html=True)
    speaker_notes(
        "In the first method, I only look at previous stock prices. In the second method, I also consider other economic "
        "factors that may affect stock prices. That is the main difference."
    )

elif num == 4:
    slide_header(num, "Stationarity", "Introduction to Stationarity")
    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.markdown(
            """
            - **Simple definition:** Stationarity means that the data behaves in a **stable way over time**.
            - **What it means:** The average (mean) and variation (variance) of the data should **not keep changing**.
            - **Why it is important:** Most time series models assume stationary data so that past relationships remain reliable in the future.
            """
        )
        df = pd.DataFrame({
            "Situation": ["Situation A", "Situation B"],
            "Description": [
                "Monthly returns usually move around 5%, variation stays roughly the same",
                "Monthly returns keep increasing, variation also becomes larger",
            ],
            "Behaviour": ["Stable (Stationary)", "Changing (Non-Stationary)"],
        })
        st.table(df)
    with col2:
        np.random.seed(42)
        t = np.arange(1, 41)
        stat = 5 + np.random.normal(0, 1.2, 40)
        nonstat = 5 + 0.35 * t + np.random.normal(0, 0.2 * t, 40)
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(5.8, 4.2), sharex=True)
        ax1.plot(t, stat, color=TEAL, linewidth=2)
        ax1.axhline(5, color=NAVY, linestyle="--", linewidth=1.2, label="Constant Mean ≈ 5%")
        style_ax(ax1, "Situation A: Stationary Returns", "", "Return (%)")
        ax1.legend(fontsize=8)
        ax2.plot(t, nonstat, color=RED_ACCENT, linewidth=2)
        style_ax(ax2, "Situation B: Non-Stationary Returns", "Month", "Return (%)")
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
    speaker_notes(
        "Stationarity means that the data follows a stable pattern over time. If its average and variation keep changing, "
        "the data may be non-stationary."
    )

elif num == 5:
    slide_header(num, "Stationarity", "Strict Stationarity")
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown(
            """
            - **Simple definition:** Strict stationarity means that the **complete probability distribution** of the data remains the same over time.
            - **What it means:** The overall behaviour and probability of getting different values do not change when we shift from one time period to another.
            - **Key note:** It requires the complete distribution to remain unchanged, including the joint distributions of groups of observations.
            """
        )
        dice_df = pd.DataFrame({
            "Day": ["Monday", "Tuesday", "Wednesday"],
            "Possible Outcomes": ["1, 2, 3, 4, 5, 6", "1, 2, 3, 4, 5, 6", "1, 2, 3, 4, 5, 6"],
            "Probability of Each": ["1/6 each", "1/6 each", "1/6 each"],
        })
        st.table(dice_df)
    with col2:
        fig, ax = plt.subplots(figsize=(5.2, 3.6))
        faces = [1, 2, 3, 4, 5, 6]
        probs = [1/6] * 6
        ax.bar(faces, probs, color=TEAL, edgecolor=NAVY, width=0.6)
        ax.set_ylim(0, 0.25)
        style_ax(ax, "Fair Dice: Same Distribution Every Day", "Outcome", "Probability")
        st.pyplot(fig)
        plt.close(fig)
    speaker_notes(
        "Strict stationarity means that the complete distribution of the data does not change over time. "
        "It is not only about keeping the same average."
    )

elif num == 6:
    slide_header(num, "Stationarity", "Non-Stationarity")
    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.markdown(
            """
            - **Simple definition:** Non-stationarity means that the behaviour of the data **changes over time**.
            - Its average, variation, or other statistical properties may drift upward or downward.
            """
        )
        df = pd.DataFrame({
            "Year": [2022, 2023, 2024, 2025, 2026],
            "Share Price": [50, 70, 100, 130, 160],
        })
        st.table(df)
        st.markdown(
            '<div class="key-point"><b>Important point:</b> Stock <b>prices</b> are often non-stationary, while stock <b>returns</b> are more likely to be stationary.</div>',
            unsafe_allow_html=True,
        )
    with col2:
        fig, ax = plt.subplots(figsize=(5.5, 3.6))
        years = [2022, 2023, 2024, 2025, 2026]
        prices = [50, 70, 100, 130, 160]
        ax.plot(years, prices, marker="o", linewidth=2.8, markersize=8, color=RED_ACCENT)
        ax.fill_between(years, prices, alpha=0.1, color=RED_ACCENT)
        style_ax(ax, "Share Price with Increasing Trend (Non-Stationary)", "Year", "Share Price")
        ax.set_xticks(years)
        st.pyplot(fig)
        plt.close(fig)
    speaker_notes(
        "Here, the share price keeps increasing over time. It does not move around a stable average. "
        "Therefore, the series may be non-stationary."
    )

elif num == 7:
    slide_header(num, "Stationarity", "Weak Stationarity")
    st.markdown(
        """
        Weak stationarity means that **three important properties** remain stable over time:
        **Mean**, **Variance**, and **Autocovariance**.
        """
    )
    df = pd.DataFrame({
        "Condition": ["1. Constant Mean", "2. Constant Variance", "3. Constant Autocovariance"],
        "Simple Meaning": [
            "Average stays the same over time",
            "Variation (spread) stays the same",
            "Relationship depends only on the time gap (lag), not the specific date",
        ],
        "Example": [
            "Average monthly return remains 5%",
            "Returns fluctuate by roughly the same amount",
            "Relationship between returns 1 day apart remains stable",
        ],
    })
    st.table(df)
    st.markdown(
        '<div class="formula-box">E(Y<sub>t</sub>) = μ &nbsp;&nbsp;|&nbsp;&nbsp; Var(Y<sub>t</sub>) = σ² &nbsp;&nbsp;|&nbsp;&nbsp; Cov(Y<sub>t</sub>, Y<sub>t−k</sub>) = γ<sub>k</sub></div>',
        unsafe_allow_html=True,
    )
    speaker_notes(
        "Weak stationarity has three conditions. First, the average should remain constant. Second, the variation should "
        "remain constant. Third, the relationship between observations should depend on the time gap, not on the particular date."
    )

elif num == 8:
    slide_header(num, "Stationarity", "Strict vs Weak Stationarity")
    st.markdown("Both concepts describe stable data, **but they are not exactly the same.**")
    comp = pd.DataFrame({
        "Strict Stationarity": [
            "Complete distribution remains the same",
            "Stronger condition",
            "Considers the complete distribution",
            "Does not require finite variance in its definition",
        ],
        "Weak Stationarity": [
            "Mean, variance, and autocovariance remain stable",
            "Less restrictive condition",
            "Considers only the first two moments and autocovariance",
            "Requires finite and constant variance",
        ],
    })
    st.table(comp)
    st.markdown(
        '<div class="key-point"><b>Important point:</b> Strict stationarity implies weak stationarity when the required finite second moments exist. The reverse is <b>not</b> generally true.</div>',
        unsafe_allow_html=True,
    )
    speaker_notes(
        "Strict stationarity is stronger because it considers the complete distribution. "
        "Weak stationarity mainly checks the mean, variance, and autocovariance."
    )

elif num == 9:
    slide_header(num, "Correlation & Dependence", "Autocovariance")
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown(
            """
            - **Simple definition:** Autocovariance measures how **two observations of the same variable** move together at different times.
            - **Why it is important:** It helps us check whether today's value is related to yesterday's value (or earlier periods).
            """
        )
        st.latex(r"\gamma_k = \text{Cov}(Y_t, Y_{t-k})")
        st.markdown(
            """
            **Where:**
            - $\\gamma_k$ = Autocovariance at lag $k$
            - $Y_t$ = Current observation
            - $Y_{t-k}$ = Previous observation
            - $k$ = Number of periods between observations (lag)
            """
        )
    with col2:
        st.markdown("**Example: Daily Stock Returns**")
        df = pd.DataFrame({
            "Day": ["Monday", "Tuesday", "Wednesday", "Thursday"],
            "Stock Return": ["2%", "4%", "5%", "6%"],
        })
        st.table(df)
        st.info("Checking how Thursday's return moves together with Wednesday's return is **lag-1 autocovariance**.")
    speaker_notes(
        "Autocovariance tells us how current and previous values move together. "
        "For example, we can check whether today's stock return is related to yesterday's return."
    )

elif num == 10:
    slide_header(num, "Correlation & Dependence", "Autocorrelation")
    col1, col2 = st.columns([1.1, 1])
    with col1:
        st.markdown(
            """
            - **Simple definition:** Autocorrelation measures the relationship between current and previous values on a **standard scale from −1 to +1**.
            - **Why it is easier:** Unlike autocovariance, it does not depend on the units of measurement.
            """
        )
        st.latex(r"\rho_k = \frac{\gamma_k}{\gamma_0}")
        st.markdown(
            """
            **Where:**
            - $\\rho_k$ = Autocorrelation at lag $k$
            - $\\gamma_k$ = Autocovariance at lag $k$
            - $\\gamma_0$ = Variance of the series
            """
        )
    with col2:
        df = pd.DataFrame({
            "Autocorrelation Value": ["+0.80", "+0.20", "0", "−0.20", "−0.80"],
            "Meaning": [
                "Strong positive relationship",
                "Weak positive relationship",
                "No linear relationship",
                "Weak negative relationship",
                "Strong negative relationship",
            ],
        })
        st.table(df)
    speaker_notes(
        "Autocorrelation tells us how strongly today's value is related to previous values. "
        "A positive value means they tend to move in the same direction, while a negative value means they tend to move in opposite directions."
    )

elif num == 11:
    slide_header(num, "Correlation & Dependence", "ACF and Correlogram")
    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.markdown(
            """
            - **ACF** stands for **Autocorrelation Function**.
            - It shows how the current value is related to previous values across different time gaps (lags).
            - A **correlogram** is simply a bar graph of these autocorrelation values.
            """
        )
        lag_df = pd.DataFrame({
            "Lag": ["Lag 1", "Lag 2", "Lag 3", "Lag 4"],
            "Meaning": [
                "One period ago (yesterday)",
                "Two periods ago",
                "Three periods ago",
                "Four periods ago",
            ],
        })
        st.table(lag_df)
    with col2:
        lags = np.arange(1, 11)
        acf_vals = [0.75, 0.56, 0.42, 0.30, 0.21, 0.14, 0.08, 0.03, -0.02, -0.04]
        fig, ax = plt.subplots(figsize=(5.6, 3.8))
        ax.bar(lags, acf_vals, color=TEAL, width=0.55, edgecolor=NAVY)
        ax.axhline(0, color=NAVY, linewidth=1)
        ax.axhline(0.196, color=RED_ACCENT, linestyle="--", linewidth=1.2, label="±95% Bounds (±0.196)")
        ax.axhline(-0.196, color=RED_ACCENT, linestyle="--", linewidth=1.2)
        ax.set_xticks(lags)
        ax.set_ylim(-0.35, 0.9)
        style_ax(ax, "Sample Correlogram (ACF Plot)", "Lag (k)", "Autocorrelation (rₖ)")
        ax.legend(fontsize=8)
        st.pyplot(fig)
        plt.close(fig)
    speaker_notes(
        "ACF is a graph that shows how today's value is related to previous values. "
        "We use it to understand whether past observations have a relationship with the current observation."
    )

elif num == 12:
    slide_header(num, "White Noise & Significance", "White Noise")
    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.markdown(
            """
            - **Simple definition:** White noise is a series that moves **randomly without a predictable linear pattern**.
            - **Three properties:**
              1. Constant mean (usually **zero**).
              2. Constant variance.
              3. Zero autocovariance between different time periods.
            """
        )
        wn_vals = [2, -1, 3, -2, 1, -3, 2, -1]
        df = pd.DataFrame({"Observation": list(range(1, 9)), "Random Value": [f"+{v}" if v > 0 else str(v) for v in wn_vals]})
        st.table(df)
    with col2:
        fig, ax = plt.subplots(figsize=(5.6, 3.6))
        obs = list(range(1, 9))
        ax.plot(obs, wn_vals, marker="o", color=NAVY, linewidth=2, markersize=7)
        ax.axhline(0, color=TEAL, linestyle="--", linewidth=1.5, label="Mean = 0")
        style_ax(ax, "Illustrative White Noise Series", "Observation", "Value")
        ax.set_ylim(-4, 4)
        ax.legend()
        st.pyplot(fig)
        plt.close(fig)
        st.caption("Illustrative random values, not actual financial observations.")
    speaker_notes(
        "These values move up and down without following a clear pattern. White noise is important because it helps us "
        "understand whether a time series model has explained the predictable information in the data."
    )

elif num == 13:
    slide_header(num, "White Noise & Significance", "Testing Significance of Autocorrelation")
    col1, col2 = st.columns([1.15, 1])
    with col1:
        st.markdown(
            """
            We check whether an autocorrelation is **statistically significant** — meaning strong enough to be genuinely different from zero rather than just random chance.
            """
        )
        st.latex(r"\pm \frac{1.96}{\sqrt{T}}")
        st.markdown(
            """
            **Step-by-step calculation (Source Example: $T = 100$):**
            1. Substitute $T = 100$: $\\pm \\frac{1.96}{\\sqrt{100}}$
            2. Square root: $\\sqrt{100} = 10$
            3. Divide: $\\pm \\frac{1.96}{10} = \\pm 0.196$
            """
        )
        st.markdown('<div class="answer-box">Acceptable Range: −0.196 to +0.196</div>', unsafe_allow_html=True)
    with col2:
        st.markdown("### 🎛️ Try It Yourself")
        t_val = st.slider("Select Sample Size (T):", min_value=25, max_value=400, value=100, step=5)
        bound = 1.96 / np.sqrt(t_val)
        st.metric("95% Significance Bound (±)", f"±{bound:.3f}")
        st.write(f"Any autocorrelation **outside** `[{ -bound:.3f}, +{bound:.3f}]` is statistically significant at approximately the 5% level.")
    speaker_notes(
        "We use this formula to create an approximate range. If the autocorrelation is outside this range, "
        "it is statistically significant at approximately the 5% level."
    )

elif num == 14:
    slide_header(num, "White Noise & Significance", "Individual Autocorrelation Example")
    st.markdown("Using our acceptable range from Slide 13: **−0.196 to +0.196** ($T = 100$):")
    col1, col2 = st.columns([1.1, 1.1])
    with col1:
        df = pd.DataFrame({
            "Lag": ["Lag 1", "Lag 2"],
            "Autocorrelation": ["0.25", "−0.10"],
            "Comparison": ["Outside the range (0.25 > 0.196)", "Inside the range (−0.196 < −0.10 < 0.196)"],
            "Result": ["Significant ✅", "Not Significant ❌"],
        })
        st.table(df)
    with col2:
        fig, ax = plt.subplots(figsize=(5.2, 3.2))
        bars = ax.bar(["Lag 1", "Lag 2"], [0.25, -0.10], color=[RED_ACCENT, TEAL], width=0.45, edgecolor=NAVY)
        ax.axhline(0.196, color=NAVY, linestyle="--", linewidth=1.4, label="Upper Bound (+0.196)")
        ax.axhline(-0.196, color=NAVY, linestyle="--", linewidth=1.4, label="Lower Bound (−0.196)")
        ax.axhline(0, color=SLATE, linewidth=0.8)
        ax.set_ylim(-0.3, 0.35)
        style_ax(ax, "Lag 1 vs Lag 2 Against 95% Bounds", "Lag", "Autocorrelation")
        ax.legend(fontsize=8)
        st.pyplot(fig)
        plt.close(fig)
    speaker_notes(
        "Our acceptable range is -0.196 to +0.196. Lag 1 has a value of 0.25, which is outside this range. "
        "Therefore, it is significant. Lag 2 has a value of -0.10, which is inside this range, so it is not significant."
    )

elif num == 15:
    slide_header(num, "Joint Autocorrelation Tests", "Box-Pierce Test")
    col1, col2 = st.columns([1.15, 1])
    with col1:
        st.markdown("Previously we tested one lag at a time. The **Box-Pierce test** checks **several autocorrelations together**.")
        st.latex(r"Q = T \sum_{k=1}^{m} r_k^2")
        st.markdown(
            """
            **Step-by-step calculation ($T = 100$, $r_1 = 0.20$, $r_2 = 0.10$, $r_3 = -0.05$):**
            1. Substitute: $Q = 100[0.20^2 + 0.10^2 + (-0.05)^2]$
            2. Square: $Q = 100[0.04 + 0.01 + 0.0025]$
            3. Add: $Q = 100(0.0525)$
            """
        )
        st.markdown('<div class="answer-box">Q = 5.25</div>', unsafe_allow_html=True)
    with col2:
        st.markdown("### 🎛️ Interactive Box-Pierce Calculator")
        t_bp = st.number_input("Sample size (T)", value=100, step=10, min_value=10, key="bp_t")
        r1_bp = st.number_input("r₁ (Lag 1)", value=0.20, step=0.01, format="%.2f", key="bp_r1")
        r2_bp = st.number_input("r₂ (Lag 2)", value=0.10, step=0.01, format="%.2f", key="bp_r2")
        r3_bp = st.number_input("r₃ (Lag 3)", value=-0.05, step=0.01, format="%.2f", key="bp_r3")
        q_calc = t_bp * (r1_bp**2 + r2_bp**2 + r3_bp**2)
        st.metric("Calculated Q Statistic", f"{q_calc:.3f}")
    speaker_notes(
        "After putting the three autocorrelation values into the formula and squaring them, we get a Box-Pierce statistic of 5.25."
    )

elif num == 16:
    slide_header(num, "Joint Autocorrelation Tests", "Box-Pierce Final Decision")
    st.markdown(
        """
        We compare our calculated **$Q$** statistic with the critical value from the **Chi-square ($\chi^2$) distribution**.
        - **$H_0$ (Null Hypothesis):** The autocorrelations up to lag $m$ are jointly zero.
        - **$H_1$ (Alternative):** At least one autocorrelation is not zero.
        """
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Calculated Q", "5.25")
    c2.metric("Critical Value (5%, df = 3)", "7.815")
    c3.metric("Comparison", "5.25 < 7.815")
    st.markdown(
        '<div class="answer-box">Decision: Do NOT reject H₀ — Combined autocorrelations are NOT statistically significant at 5%.</div>',
        unsafe_allow_html=True,
    )
    speaker_notes(
        "Our calculated value is 5.25, which is smaller than the critical value of 7.815. Therefore, we do not reject "
        "the null hypothesis. This means we do not find sufficient evidence of joint autocorrelation in these three lags."
    )

elif num == 17:
    slide_header(num, "Joint Autocorrelation Tests", "Ljung-Box Test")
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown("The **Ljung-Box test** improves upon the Box-Pierce test, especially when working with **smaller samples**.")
        st.latex(r"Q^* = T(T+2) \sum_{k=1}^{m} \frac{r_k^2}{T - k}")
        st.markdown(
            """
            **Step-by-step calculation ($T = 100$, $r_1 = 0.20$, $r_2 = 0.10$, $r_3 = -0.05$):**
            1. $Q^* = 100(102) \\left[ \\frac{0.20^2}{99} + \\frac{0.10^2}{98} + \\frac{(-0.05)^2}{97} \\right]$
            2. $Q^* = 10200 \\left[ \\frac{0.04}{99} + \\frac{0.01}{98} + \\frac{0.0025}{97} \\right]$
            """
        )
        st.markdown('<div class="answer-box">Q* ≈ 5.425</div>', unsafe_allow_html=True)
    with col2:
        st.markdown("### 🎛️ Interactive Ljung-Box Calculator")
        t_lb = st.number_input("Sample size (T)", value=100, step=10, min_value=10, key="lb_t")
        r1_lb = st.number_input("r₁ (Lag 1)", value=0.20, step=0.01, format="%.2f", key="lb_r1")
        r2_lb = st.number_input("r₂ (Lag 2)", value=0.10, step=0.01, format="%.2f", key="lb_r2")
        r3_lb = st.number_input("r₃ (Lag 3)", value=-0.05, step=0.01, format="%.2f", key="lb_r3")
        q_star = t_lb * (t_lb + 2) * (
            (r1_lb**2) / (t_lb - 1) + (r2_lb**2) / (t_lb - 2) + (r3_lb**2) / (t_lb - 3)
        )
        st.metric("Calculated Q* Statistic", f"{q_star:.3f}")
    speaker_notes(
        "Ljung-Box uses a slightly adjusted formula. It considers the sample size and individual lag numbers to calculate the test statistic."
    )

elif num == 18:
    slide_header(num, "Joint Autocorrelation Tests", "Ljung-Box Final Decision")
    st.markdown(
        """
        Just like the Box-Pierce test, we compare **$Q^*$** with the Chi-square critical value.
        - **$H_0$:** The autocorrelations are jointly zero.
        - **$H_1$:** At least one autocorrelation is not zero.
        """
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Calculated Q*", "5.425")
    c2.metric("Critical Value (5%, df = 3)", "7.815")
    c3.metric("Comparison", "5.425 < 7.815")
    st.markdown(
        '<div class="answer-box">Decision: Do NOT reject H₀ — Not enough evidence of joint autocorrelation.</div>',
        unsafe_allow_html=True,
    )
    speaker_notes(
        "Our calculated value is 5.425, which is smaller than 7.815. Therefore, we do not reject the null hypothesis. "
        "The combined autocorrelations are not statistically significant at the 5% level."
    )

elif num == 19:
    slide_header(num, "Joint Autocorrelation Tests", "Box-Pierce vs Ljung-Box")
    st.markdown("Both tests check whether several autocorrelations are jointly zero. The main difference is the formula adjustment.")
    comp = pd.DataFrame({
        "Box-Pierce": [
            "Uses a simpler formula",
            "Q = T Σ rₖ²",
            "May be less accurate in small samples",
            "Checks multiple autocorrelations",
        ],
        "Ljung-Box": [
            "Uses an adjusted formula",
            "Q* = T(T+2) Σ [rₖ² / (T − k)]",
            "Often performs better in small samples",
            "Checks multiple autocorrelations",
        ],
    })
    st.table(comp)
    speaker_notes(
        "Both tests help us understand whether autocorrelation remains in the data. "
        "Ljung-Box adjusts the calculation and generally performs better, especially when the sample size is small."
    )

elif num == 20:
    slide_header(num, "5.3 Moving Average Processes", "Moving Average Processes")
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown(
            """
            - A **Moving Average (MA)** process uses the **current error and previous errors** (unexpected shocks) to explain the current value.
            - It does **not** use previous stock prices directly — it uses past unexpected changes.
            """
        )
        st.latex(r"Y_t = \mu + u_t + \theta_1 u_{t-1}")
        st.markdown(
            """
            **Numerical Example:** $\\mu = 5$, $u_t = 2$, $u_{t-1} = 3$, $\\theta_1 = 0.5$
            - Step 1: $Y_t = 5 + 2 + (0.5 \\times 3)$
            - Step 2: $Y_t = 5 + 2 + 1.5$
            """
        )
        st.markdown('<div class="answer-box">Yₜ = 8.5</div>', unsafe_allow_html=True)
    with col2:
        st.markdown("### 🎛️ MA(1) Calculator")
        mu_ma = st.number_input("Mean (μ)", value=5.0, step=0.5, key="ma1_mu")
        ut_ma = st.number_input("Current error (uₜ)", value=2.0, step=0.5, key="ma1_ut")
        ut1_ma = st.number_input("Previous error (uₜ₋₁)", value=3.0, step=0.5, key="ma1_ut1")
        th1_ma = st.number_input("θ₁ coefficient", value=0.5, step=0.1, key="ma1_th1")
        st.metric("Calculated Yₜ", f"{mu_ma + ut_ma + th1_ma * ut1_ma:.2f}")
    speaker_notes(
        "An MA model uses current and previous errors. In this example, the previous error also affects today's value. "
        "After putting the values into the formula, our answer is 8.5."
    )

elif num == 21:
    slide_header(num, "5.3 Moving Average Processes", "MA(1) and MA(2)")
    st.markdown("The number after **MA** tells us how many previous error terms are included in the model.")
    comp = pd.DataFrame({
        "Model": ["MA(1)", "MA(2)"],
        "What It Uses": ["Current error and 1 previous error", "Current error and 2 previous errors"],
        "Formula": ["Yₜ = μ + uₜ + θ₁uₜ₋₁", "Yₜ = μ + uₜ + θ₁uₜ₋₁ + θ₂uₜ₋₂"],
    })
    st.table(comp)
    st.markdown(
        """
        **MA(2) Example:** $\\mu = 2$, $u_t = 1$, $u_{t-1} = 2$, $u_{t-2} = 3$, $\\theta_1 = 0.5$, $\\theta_2 = 0.2$
        $$Y_t = 2 + 1 + (0.5 \\times 2) + (0.2 \\times 3) = 2 + 1 + 1 + 0.6$$
        """
    )
    st.markdown('<div class="answer-box">Yₜ = 4.6</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="key-point"><b>Important point:</b> For an MA(q) process, theoretical autocorrelations become <b>zero after lag q</b>. For example, an MA(2) process has zero autocorrelation after lag 2.</div>',
        unsafe_allow_html=True,
    )
    speaker_notes(
        "The main difference is the number of previous errors used. MA(1) uses one previous error, while MA(2) uses two previous errors."
    )

elif num == 22:
    slide_header(num, "5.4 Autoregressive Processes", "Autoregressive Processes")
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown(
            """
            - An **Autoregressive (AR)** process uses the **previous values of the same variable** to estimate its current value.
            """
        )
        st.latex(r"Y_t = \mu + \phi_1 Y_{t-1} + u_t")
        st.markdown(
            """
            **Numerical Example:** $\\mu = 1$, $Y_{t-1} = 4$, $\\phi_1 = 0.5$, $u_t = 0$
            - Step 1: $Y_t = 1 + (0.5 \\times 4) + 0$
            - Step 2: $Y_t = 1 + 2$
            """
        )
        st.markdown('<div class="answer-box">Yₜ = 3</div>', unsafe_allow_html=True)
    with col2:
        st.markdown("### 🎛️ AR(1) Calculator")
        mu_ar = st.number_input("Constant (μ)", value=1.0, step=0.5, key="ar1_mu")
        yt1_ar = st.number_input("Previous value (Yₜ₋₁)", value=4.0, step=0.5, key="ar1_yt1")
        phi1_ar = st.number_input("φ₁ coefficient", value=0.5, step=0.1, key="ar1_phi1")
        ut_ar = st.number_input("Current error (uₜ)", value=0.0, step=0.5, key="ar1_ut")
        st.metric("Calculated Yₜ", f"{mu_ar + phi1_ar * yt1_ar + ut_ar:.2f}")
    speaker_notes(
        "An AR model uses previous values of the same variable. Here, yesterday's return was 4, and we used it "
        "to estimate today's return. Our estimated value is 3."
    )

elif num == 23:
    slide_header(num, "5.4 Autoregressive Processes", "AR(1) and AR(2)")
    st.markdown("The number after **AR** tells us how many previous values of the variable are included.")
    comp = pd.DataFrame({
        "Model": ["AR(1)", "AR(2)"],
        "What It Uses": ["Yesterday's value", "Yesterday's and the day before yesterday's values"],
        "Formula": ["Yₜ = μ + φ₁Yₜ₋₁ + uₜ", "Yₜ = μ + φ₁Yₜ₋₁ + φ₂Yₜ₋₂ + uₜ"],
    })
    st.table(comp)
    st.markdown(
        """
        **AR(2) Example:** $\\mu = 1$, $Y_{t-1} = 4$, $Y_{t-2} = 2$, $\\phi_1 = 0.5$, $\\phi_2 = 0.2$, $u_t = 0$
        $$Y_t = 1 + (0.5 \\times 4) + (0.2 \\times 2) = 1 + 2 + 0.4$$
        """
    )
    st.markdown('<div class="answer-box">Yₜ = 3.4</div>', unsafe_allow_html=True)
    speaker_notes(
        "AR(2) uses two previous values instead of one. Both previous values contribute to the current estimated value."
    )

elif num == 24:
    slide_header(num, "5.4 Autoregressive Processes", "Stationarity Condition for AR(1)")
    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.markdown("For an **AR(1)** model to be stationary, the absolute value of its AR coefficient must be **less than 1**:")
        st.latex(r"|\phi_1| < 1")
        df = pd.DataFrame({
            "AR Coefficient (φ₁)": ["0.5", "−0.7", "1.0", "1.2"],
            "Result": ["Stationary ✅", "Stationary ✅", "Non-stationary ❌", "Non-stationary ❌"],
        })
        st.table(df)
        st.info("When $|\\phi_1| < 1$, the effect of past shocks gradually dies out over time.")
    with col2:
        phi_test = st.slider("Explore how a shock decays over time (φ₁):", -1.2, 1.2, 0.5, 0.1)
        periods = np.arange(0, 16)
        impulse = phi_test ** periods
        fig, ax = plt.subplots(figsize=(5.6, 3.6))
        color = TEAL if abs(phi_test) < 1 else RED_ACCENT
        ax.plot(periods, impulse, marker="o", linewidth=2.2, color=color)
        ax.axhline(0, color=NAVY, linewidth=1)
        status = "STATIONARY (Shock dies out)" if abs(phi_test) < 1 else "NON-STATIONARY (Shock persists/explodes)"
        style_ax(ax, f"Shock Impact for φ₁ = {phi_test:.1f}: {status}", "Periods After Shock", "Effect of Shock")
        st.pyplot(fig)
        plt.close(fig)
    speaker_notes(
        "We check the AR coefficient to understand whether the model is stationary. If its absolute value is less than 1, "
        "the AR(1) process is stationary. If it is equal to or greater than 1, it is not stationary."
    )

elif num == 25:
    slide_header(num, "5.5 Partial Autocorrelation", "Partial Autocorrelation Function (PACF)")
    st.markdown(
        """
        - **PACF** stands for **Partial Autocorrelation Function**.
        - It measures the **direct relationship** between the current value ($Y_t$) and a previous value ($Y_{t-k}$) **after removing the effects of the observations in between**.
        - **Example:** Measuring the direct link between today's return and the return 2 days ago, after removing yesterday's influence.
        """
    )
    comp = pd.DataFrame({
        "ACF": [
            "Shows the overall relationship",
            "Includes indirect relationships through intermediate lags",
            "Helps identify MA patterns",
        ],
        "PACF": [
            "Shows the direct relationship",
            "Removes the effects of intermediate lags",
            "Helps identify AR patterns",
        ],
    })
    st.table(comp)
    speaker_notes(
        "ACF shows the overall relationship between current and previous values. PACF shows the direct relationship "
        "after removing the effect of the lags in between. Both help us select a suitable time series model."
    )

elif num == 26:
    slide_header(num, "5.6 ARMA Processes", "ARMA Processes")
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown(
            """
            - An **ARMA** model combines **AR** (previous values) and **MA** (current and previous errors).
            - It uses **both** past observations and past unexpected shocks.
            """
        )
        st.latex(r"Y_t = \mu + \phi_1 Y_{t-1} + u_t + \theta_1 u_{t-1}")
        st.markdown(
            """
            **Numerical Example:** $\\mu = 1$, $Y_{t-1} = 4$, $\\phi_1 = 0.5$, $u_t = 2$, $u_{t-1} = 3$, $\\theta_1 = 0.2$
            - Step 1: $Y_t = 1 + (0.5 \\times 4) + 2 + (0.2 \\times 3)$
            - Step 2: $Y_t = 1 + 2 + 2 + 0.6$
            """
        )
        st.markdown('<div class="answer-box">Yₜ = 5.6</div>', unsafe_allow_html=True)
    with col2:
        st.markdown("### 🎛️ ARMA(1,1) Calculator")
        mu_am = st.number_input("Constant (μ)", value=1.0, step=0.5, key="am_mu")
        yt1_am = st.number_input("Previous value (Yₜ₋₁)", value=4.0, step=0.5, key="am_yt1")
        phi_am = st.number_input("φ₁", value=0.5, step=0.1, key="am_phi")
        ut_am = st.number_input("Current error (uₜ)", value=2.0, step=0.5, key="am_ut")
        ut1_am = st.number_input("Previous error (uₜ₋₁)", value=3.0, step=0.5, key="am_ut1")
        th_am = st.number_input("θ₁", value=0.2, step=0.1, key="am_th")
        st.metric("Calculated Yₜ", f"{mu_am + phi_am * yt1_am + ut_am + th_am * ut1_am:.2f}")
    speaker_notes(
        "ARMA combines AR and MA. It uses previous values as well as previous errors to estimate the current value. "
        "In this example, our estimated value is 5.6."
    )

elif num == 27:
    slide_header(num, "5.6 ARMA Processes", "Difference Between AR, MA and ARMA")
    st.markdown("All three models study time series data, **but each uses different information.**")
    comp = pd.DataFrame({
        "Model": ["AR (Autoregressive)", "MA (Moving Average)", "ARMA"],
        "Uses": ["Previous values", "Current and previous errors", "Both values and errors"],
        "Simple Meaning": ["Uses past observations", "Uses unexpected changes", "Uses past observations and errors"],
    })
    st.table(comp)
    speaker_notes(
        "The main difference is the information each model uses. AR uses previous values, MA uses previous errors, "
        "and ARMA combines both methods."
    )

elif num == 28:
    slide_header(num, "5.6 ARMA Processes", "ACF and PACF for AR, MA and ARMA")
    comp = pd.DataFrame({
        "Model": ["AR(p)", "MA(q)", "ARMA(p, q)"],
        "ACF Pattern": ["Gradually decreases (tails off)", "Cuts off after lag q", "Gradually decreases"],
        "PACF Pattern": ["Cuts off after lag p", "Gradually decreases (tails off)", "Gradually decreases"],
    })
    st.table(comp)

    model_choice = st.radio("Preview theoretical pattern:", ["AR(2)", "MA(2)", "ARMA(1,1)"], horizontal=True)
    lags = np.arange(1, 9)
    if model_choice == "AR(2)":
        acf_p = [0.75, 0.62, 0.45, 0.34, 0.25, 0.18, 0.12, 0.08]
        pacf_p = [0.75, 0.35, 0.02, -0.01, 0.01, 0.0, -0.01, 0.0]
    elif model_choice == "MA(2)":
        acf_p = [0.70, 0.40, 0.02, -0.01, 0.0, 0.01, 0.0, -0.01]
        pacf_p = [0.65, -0.35, 0.22, -0.14, 0.09, -0.05, 0.03, -0.02]
    else:
        acf_p = [0.70, 0.50, 0.36, 0.26, 0.19, 0.13, 0.09, 0.06]
        pacf_p = [0.68, -0.25, 0.18, -0.12, 0.08, -0.05, 0.03, -0.02]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.0))
    ax1.bar(lags, acf_p, color=TEAL, width=0.5, edgecolor=NAVY)
    ax1.axhline(0, color=NAVY, linewidth=1)
    style_ax(ax1, f"{model_choice} — Theoretical ACF", "Lag", "ACF")
    ax1.set_xticks(lags)
    ax2.bar(lags, pacf_p, color=NAVY, width=0.5, edgecolor=TEAL)
    ax2.axhline(0, color=NAVY, linewidth=1)
    style_ax(ax2, f"{model_choice} — Theoretical PACF", "Lag", "PACF")
    ax2.set_xticks(lags)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    speaker_notes(
        "We use ACF and PACF to help select a suitable model. Their patterns give us an idea whether the data "
        "may follow an AR, MA, or ARMA process."
    )

elif num == 29:
    slide_header(num, "5.7 Box-Jenkins Approach", "Box-Jenkins Approach")
    st.markdown("The **Box-Jenkins approach** is a systematic, 4-step method to select, estimate, check, and use a time series model.")
    c1, c2, c3, c4 = st.columns(4)
    steps = [
        ("1. Identification", "Select a possible model using ACF and PACF graphs."),
        ("2. Estimation", "Calculate the model's coefficients from the data."),
        ("3. Diagnostic Checking", "Check whether residuals behave like white noise."),
        ("4. Forecasting", "Use the approved model to predict future values."),
    ]
    for col, (title, desc) in zip([c1, c2, c3, c4], steps):
        with col:
            st.markdown(
                f"""
                <div style="background:#0B1F3A; color:#FFFFFF; padding:1.1rem; border-radius:10px; border-top:4px solid #14B8A6; min-height:145px;">
                    <h4 style="color:#5EEAD4; margin-top:0;">{title}</h4>
                    <p style="font-size:0.95rem; margin-bottom:0;">{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
    speaker_notes(
        "Box-Jenkins gives us a step-by-step method. First, we select a model. Then we estimate it, "
        "check whether it is suitable, and finally use it for forecasting."
    )

elif num == 30:
    slide_header(num, "5.7 Box-Jenkins Approach", "Identification and Estimation")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 1. Identification")
        st.markdown(
            """
            - Study the time series plot for stationarity.
            - Examine the **ACF** and **PACF** graphs to choose a candidate model.
            - **Example:** If PACF cuts off after lag 1, we may try an **AR(1)** model.
            """
        )
    with col2:
        st.markdown("### 2. Estimation")
        st.markdown("Calculate the model's coefficients using the available data.")
        st.latex(r"Y_t = 1 + 0.5 Y_{t-1} + u_t")
        st.markdown(
            """
            - **1** = estimated constant ($\\mu$)
            - **0.5** = estimated AR coefficient ($\\phi_1$)
            """
        )
    speaker_notes(
        "First, we identify which model may be suitable. Then we estimate its coefficients using the available observations."
    )

elif num == 31:
    slide_header(num, "5.7 Box-Jenkins Approach", "Diagnostic Checking in Box-Jenkins")
    st.markdown(
        """
        After estimating a model, we check its **residuals** (the differences between actual values and values estimated by the model) to confirm they behave like **white noise**.
        """
    )
    df = pd.DataFrame({
        "Residual Behaviour": [
            "Random pattern",
            "Clear pattern",
            "Significant autocorrelation",
        ],
        "Meaning": [
            "Model may be suitable ✅",
            "Model may be missing information ⚠️",
            "Previous information may still remain unexplained ❌",
        ],
    })
    st.table(df)
    st.info("We can also run the **Ljung-Box test** on the residuals to check for any remaining autocorrelation.")
    speaker_notes(
        "After estimating the model, we check its errors. If the errors look random and have no significant autocorrelation, "
        "this supports the suitability of the model."
    )

elif num == 32:
    slide_header(num, "5.7 Box-Jenkins Approach", "What Happens If Model Not Suitable?")
    st.markdown("Sometimes our first model does not explain the data properly — for example, significant autocorrelation remains in the residuals.")
    st.markdown(
        """
        **What should we do? Go back and refine the model:**
        1. **Review** the ACF and PACF graphs again.
        2. **Consider another model**, such as AR(2) or ARMA(1,1).
        3. **Estimate** the new model.
        4. **Check the residuals again** until they look like white noise.
        """
    )
    st.markdown('<div class="key-point"><b>Remember:</b> Never rush straight into forecasting with a model that fails diagnostic checks.</div>', unsafe_allow_html=True)
    speaker_notes(
        "If our model is not suitable, we do not immediately use it for forecasting. We review the model, "
        "make necessary changes, and perform diagnostic checking again."
    )

elif num == 33:
    slide_header(num, "5.10 Exponential Smoothing", "Exponential Smoothing")
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown("Exponential smoothing forecasts the next value by giving **more weight to recent observations**.")
        st.latex(r"F_{t+1} = \alpha Y_t + (1 - \alpha) F_t")
        st.markdown(
            """
            **Numerical Example:** Actual sales $Y_t = 120$, previous forecast $F_t = 110$, $\\alpha = 0.5$
            - Step 1: $F_{t+1} = (0.5 \\times 120) + (0.5 \\times 110)$
            - Step 2: $F_{t+1} = 60 + 55$
            """
        )
        st.markdown('<div class="answer-box">Fₜ₊₁ = 115</div>', unsafe_allow_html=True)
    with col2:
        df = pd.DataFrame({
            "Month": ["January", "February", "March", "April (Forecast)"],
            "Sales": ["100", "110", "120", "115"],
        })
        st.table(df)
    speaker_notes(
        "Exponential smoothing uses the actual value and the previous forecast. In this example, the new forecast is 115."
    )

elif num == 34:
    slide_header(num, "5.10 Exponential Smoothing", "Smoothing Constant (Alpha)")
    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.markdown("Alpha ($\\alpha$) sits between **0 and 1** and controls how much weight goes to the latest actual observation.")
        df = pd.DataFrame({
            "Alpha (α)": ["0.2", "0.5", "0.8"],
            "Meaning": [
                "Less weight on latest observation (slower response)",
                "Equal weight on latest observation & previous forecast",
                "More weight on latest observation (faster response)",
            ],
        })
        st.table(df)
        st.markdown(
            """
            **Example ($Y_t = 120$, $F_t = 100$):**
            - If $\\alpha = 0.2$: $0.2(120) + 0.8(100) = \\mathbf{104}$
            - If $\\alpha = 0.8$: $0.8(120) + 0.2(100) = \\mathbf{116}$
            """
        )
    with col2:
        alpha_val = st.slider("Interactive Alpha (α):", 0.0, 1.0, 0.5, 0.05)
        f_next = alpha_val * 120 + (1 - alpha_val) * 100
        st.metric("Forecast Fₜ₊₁ (Yₜ=120, Fₜ=100)", f"{f_next:.1f}")
        alphas = [0.2, alpha_val, 0.8]
        labels = ["α = 0.2", f"Your α = {alpha_val:.2f}", "α = 0.8"]
        vals = [a * 120 + (1 - a) * 100 for a in alphas]
        fig, ax = plt.subplots(figsize=(5.2, 3.0))
        ax.bar(labels, vals, color=[SLATE, TEAL, NAVY], width=0.5)
        ax.axhline(120, color=RED_ACCENT, linestyle="--", linewidth=1.2, label="Actual Yₜ = 120")
        ax.set_ylim(95, 126)
        style_ax(ax, "Effect of Alpha on Next Forecast", "", "Forecast Value")
        ax.legend(fontsize=8)
        st.pyplot(fig)
        plt.close(fig)
    speaker_notes(
        "When alpha is high, the forecast responds more quickly to recent changes. When alpha is low, "
        "the forecast changes more slowly and gives more importance to the previous forecast."
    )

elif num == 35:
    slide_header(num, "5.11 Forecasting in Econometrics", "Forecasting in Econometrics")
    col1, col2 = st.columns([1.1, 1.1])
    with col1:
        st.markdown(
            """
            - **Simple definition:** Forecasting means using available information to **estimate what may happen in the future**.
            - In econometrics, we combine past data with statistical models to generate predictions.
            - **Reminder:** A forecast is an estimate, **not a guarantee**.
            """
        )
        df = pd.DataFrame({
            "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "Share Price": ["100", "105", "110", "108", "?"],
        })
        st.table(df)
    with col2:
        fig, ax = plt.subplots(figsize=(5.5, 3.5))
        ax.plot(["Mon", "Tue", "Wed", "Thu"], [100, 105, 110, 108], marker="o", linewidth=2.5, color=NAVY, label="Actual Prices")
        ax.plot(["Thu", "Fri"], [108, 111], linestyle="--", marker="o", markersize=8, color=TEAL, label="Forecast (?)")
        style_ax(ax, "Forecasting Future Share Price", "Day", "Share Price")
        ax.legend()
        st.pyplot(fig)
        plt.close(fig)
    speaker_notes(
        "Forecasting means estimating a future value using information that we already have. "
        "Here, we use previous share prices to estimate the next share price."
    )

elif num == 36:
    slide_header(num, "5.11 Forecasting in Econometrics", "One-Step-Ahead and Multi-Step-Ahead Forecasting")
    comp = pd.DataFrame({
        "Forecast Type": ["One-Step-Ahead Forecasting", "Multi-Step-Ahead Forecasting"],
        "Definition": ["Predicting only the next single period", "Predicting several future periods ahead"],
        "Example (Today = Monday)": ["Predicting Tuesday's share price", "Predicting Tuesday, Wednesday, and Thursday's share prices"],
    })
    st.table(comp)
    fig, ax = plt.subplots(figsize=(8.2, 3.0))
    ax.plot(["Sat", "Sun", "Mon"], [98, 101, 103], marker="o", linewidth=2.5, color=NAVY, label="Actual (Past)")
    ax.plot(["Mon", "Tue"], [103, 105], marker="o", linestyle="--", linewidth=2.5, color=TEAL, label="One-Step-Ahead (Tue)")
    ax.plot(["Tue", "Wed", "Thu"], [105, 106.5, 107.8], marker="s", linestyle=":", linewidth=2.2, color=RED_ACCENT, label="Multi-Step-Ahead (Wed–Thu)")
    style_ax(ax, "One-Step vs Multi-Step-Ahead Forecast Horizon", "Day", "Share Price")
    ax.legend(fontsize=9)
    st.pyplot(fig)
    plt.close(fig)
    speaker_notes(
        "One-step forecasting predicts only the next period. Multi-step forecasting predicts more than one future period."
    )

elif num == 37:
    slide_header(num, "5.11 Forecasting in Econometrics", "Forecast Errors")
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown("A **forecast error** is the difference between the actual value and the predicted value.")
        st.latex(r"e_t = Y_t - F_t")
        st.markdown(
            """
            **Numerical Example:** Actual price $Y_t = 120$, forecast price $F_t = 115$
            $$e_t = 120 - 115$$
            """
        )
        st.markdown('<div class="answer-box">eₜ = 5 (We underestimated the actual value by 5)</div>', unsafe_allow_html=True)
    with col2:
        fig, ax = plt.subplots(figsize=(5.0, 3.2))
        ax.bar(["Forecast (Fₜ)", "Actual (Yₜ)"], [115, 120], color=[TEAL, NAVY], width=0.5)
        ax.annotate("Error = +5", xy=(0.5, 117.5), ha="center", color=RED_ACCENT, fontweight="bold", fontsize=11)
        ax.set_ylim(100, 126)
        style_ax(ax, "Actual vs Forecast Error", "", "Share Price")
        st.pyplot(fig)
        plt.close(fig)
    speaker_notes(
        "Our forecast was 115, but the actual value was 120. Therefore, our forecast error is 5. "
        "This means we underestimated the actual value by 5."
    )

elif num == 38:
    slide_header(num, "5.11 Forecasting in Econometrics", "Measuring Forecast Accuracy (MAE, MSE, RMSE)")
    st.markdown("Using the example forecast errors: **$e_1 = 2$, $e_2 = -1$, $e_3 = 3$** ($T = 3$):")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("#### 1. MAE (Mean Absolute Error)")
        st.latex(r"MAE = \frac{\sum |e_t|}{T}")
        st.markdown("$= \\frac{|2| + |-1| + |3|}{3} = \\frac{6}{3}$")
        st.markdown('<div class="answer-box">MAE = 2</div>', unsafe_allow_html=True)
    with c2:
        st.markdown("#### 2. MSE (Mean Squared Error)")
        st.latex(r"MSE = \frac{\sum e_t^2}{T}")
        st.markdown("$= \\frac{2^2 + (-1)^2 + 3^2}{3} = \\frac{14}{3}$")
        st.markdown('<div class="answer-box">MSE = 4.67</div>', unsafe_allow_html=True)
    with c3:
        st.markdown("#### 3. RMSE (Root Mean Squared Error)")
        st.latex(r"RMSE = \sqrt{MSE}")
        st.markdown("$= \\sqrt{4.67}$")
        st.markdown('<div class="answer-box">RMSE ≈ 2.16</div>', unsafe_allow_html=True)

    with st.expander("🎛️ Interactive Accuracy Calculator"):
        ec1, ec2, ec3 = st.columns(3)
        e1 = ec1.number_input("Error e₁", value=2.0, step=0.5)
        e2 = ec2.number_input("Error e₂", value=-1.0, step=0.5)
        e3 = ec3.number_input("Error e₃", value=3.0, step=0.5)
        mae_v = (abs(e1) + abs(e2) + abs(e3)) / 3
        mse_v = (e1**2 + e2**2 + e3**2) / 3
        rmse_v = np.sqrt(mse_v)
        m1, m2, m3 = st.columns(3)
        m1.metric("MAE", f"{mae_v:.2f}")
        m2.metric("MSE", f"{mse_v:.2f}")
        m3.metric("RMSE", f"{rmse_v:.2f}")
    speaker_notes(
        "These three measures help us understand forecast errors. A lower MAE, MSE, or RMSE generally means "
        "better forecasting accuracy when comparing forecasts on the same data and scale."
    )

elif num == 39:
    slide_header(num, "Wrap-Up", "Conclusion")
    st.markdown("In Chapter 5, we learned how **time series models** use past information to understand and forecast future values.")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            """
            - Univariate time series models
            - Stationarity & non-stationarity
            - Strict vs weak stationarity
            - Autocovariance & autocorrelation
            - ACF & PACF
            - White noise
            - Significance testing
            - Box-Pierce & Ljung-Box tests
            """
        )
    with col2:
        st.markdown(
            """
            - Moving Average (MA) processes
            - Autoregressive (AR) processes
            - ARMA models
            - Box-Jenkins 4-step approach
            - Exponential smoothing & alpha
            - Forecasting in econometrics
            - Forecast errors & accuracy (MAE, MSE, RMSE)
            """
        )
    speaker_notes(
        "To conclude, time series models help us understand patterns in past data and use them to estimate future values. "
        "Different models are available, and we select a suitable model according to the behaviour of the data. "
        "These methods are useful in financial markets for studying stock returns, share prices, and other financial variables."
    )

elif num == 40:
    st.markdown(
        """
        <div class="hero-slide">
            <div class="hero-badge">QUESTIONS & ANSWERS</div>
            <div class="hero-title">Thank You!</div>
            <div class="hero-subtitle">Univariate Time Series Modelling and Forecasting<br>Financial Econometrics — Chapter 5</div>
            <div class="hero-meta-grid">
                <div class="hero-meta-item">
                    <div class="hero-meta-label">Presented By</div>
                    <div class="hero-meta-value">Urooj Shahzad</div>
                </div>
                <div class="hero-meta-item">
                    <div class="hero-meta-label">Instructor</div>
                    <div class="hero-meta-value">Syed Waleed Mehmood Wasti</div>
                </div>
                <div class="hero-meta-item">
                    <div class="hero-meta-label">Date</div>
                    <div class="hero-meta-value">22 December 2026</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    speaker_notes(
        "Thank you all for listening! I am now happy to answer any questions you may have about the concepts, "
        "formulas, or examples covered in today's presentation."
    )

# -----------------------------------------------------------------------------
# BOTTOM NAVIGATION BAR (PREVIOUS | SLIDE INDICATOR | NEXT)
# -----------------------------------------------------------------------------
st.markdown("---")
nav_prev, nav_mid, nav_next = st.columns([1.2, 2.6, 1.2])
with nav_prev:
    st.button("⬅️ Previous Slide", on_click=go_prev, disabled=(idx == 0), use_container_width=True)
with nav_mid:
    st.markdown(
        f"<div style='text-align:center; padding-top:0.5rem; font-weight:700; color:#0B1F3A;'>"
        f"Slide {num} of {TOTAL_SLIDES} &nbsp;•&nbsp; {SLIDE_TITLES[idx]}</div>",
        unsafe_allow_html=True,
    )
with nav_next:
    st.button("Next Slide ➡️", on_click=go_next, disabled=(idx == TOTAL_SLIDES - 1), use_container_width=True)
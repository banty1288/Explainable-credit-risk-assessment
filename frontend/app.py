

import os
import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go

# =====================================================
# 1. CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="NOVA | Credit Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

try:
    API_URL = st.secrets.get(
        "API_URL",
        os.getenv("API_URL", "http://127.0.0.1:8000")
    )
except Exception:
    API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

API_URL = API_URL.strip().rstrip("/")

MODELS = [
    "Logistic Regression",
    "Decision Tree",
    "Random Forest",
    "XGBoost",
    "SVM"
]

# =====================================================
# 2. PREMIUM UI DESIGN
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #080c18;
    --panel: rgba(19, 29, 51, 0.78);
    --border: rgba(139, 160, 210, 0.16);
    --blue: #638cff;
    --cyan: #4ce0d0;
    --purple: #a78bfa;
    --text: #f0f4ff;
    --muted: #94a3bd;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, rgba(69, 101, 190, .22), transparent 35%),
        radial-gradient(ellipse at 90% 10%, rgba(35, 184, 177, .12), transparent 30%),
        linear-gradient(145deg, #080c18, #0b1222 55%, #080d19);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text) !important;
    letter-spacing: -0.5px;
}

p, label, span {
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101a30, #0b1221);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: var(--text);
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 7px 0;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 85% 20%, rgba(89, 132, 255, .23), transparent 35%),
        linear-gradient(120deg, #182b50, #14253b 55%, #102b36);
    border: 1px solid rgba(117, 155, 236, .28);
    border-radius: 25px;
    padding: 38px 40px;
    margin-bottom: 30px;
    box-shadow: 0 18px 60px rgba(0, 0, 0, .22);
}

.hero:after {
    content: "◈";
    position: absolute;
    right: 55px;
    top: 10px;
    font-size: 150px;
    color: rgba(130, 166, 255, .08);
}

.hero-kicker {
    color: #6ce5d8;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero-title {
    color: #ffffff;
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(30px, 4vw, 43px);
    font-weight: 700;
    letter-spacing: -1.8px;
    margin: 12px 0;
}

.hero-description {
    color: #b5c5df;
    font-size: 14px;
    max-width: 680px;
    line-height: 1.9;
}

/* SECTION LABEL */

.section-label {
    color: #83a8ff;
    font-size: 10px;
    letter-spacing: 2.5px;
    font-weight: 800;
    text-transform: uppercase;
    margin-bottom: 9px;
}

/* CARDS */

.metric-card {
    background: linear-gradient(145deg, rgba(29, 45, 75, .92), rgba(17, 27, 47, .92));
    border: 1px solid var(--border);
    border-radius: 19px;
    padding: 22px;
    min-height: 137px;
    box-shadow: 0 10px 35px rgba(0, 0, 0, .13);
    transition: all .25s ease;
}

.metric-card:hover {
    border-color: rgba(106, 147, 255, .55);
    transform: translateY(-3px);
    box-shadow: 0 15px 35px rgba(43, 88, 180, .13);
}

.metric-label {
    color: #9eafca;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.3px;
    margin-bottom: 16px;
}

.metric-value {
    color: #f3f6ff;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 29px;
    font-weight: 700;
}

.metric-caption {
    color: #8295b4;
    font-size: 11px;
    margin-top: 9px;
}

/* PANELS */

.panel {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 19px;
    padding: 24px;
    margin-bottom: 16px;
    box-shadow: 0 12px 35px rgba(0, 0, 0, .12);
}

/* RISK BADGES */

.low-risk {
    background: linear-gradient(105deg, rgba(20, 104, 86, .32), rgba(18, 65, 64, .45));
    border: 1px solid rgba(65, 219, 181, .48);
    color: #73efd0;
    border-radius: 15px;
    padding: 21px 23px;
    font-size: 20px;
    font-weight: 800;
    box-shadow: 0 8px 30px rgba(35, 190, 150, .08);
}

.high-risk {
    background: linear-gradient(105deg, rgba(139, 48, 74, .32), rgba(83, 35, 61, .45));
    border: 1px solid rgba(255, 112, 146, .48);
    color: #ff9fb6;
    border-radius: 15px;
    padding: 21px 23px;
    font-size: 20px;
    font-weight: 800;
    box-shadow: 0 8px 30px rgba(220, 65, 110, .08);
}

/* BUTTONS */

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(105deg, #527dff, #7665ed);
    color: white;
    border: 1px solid rgba(255,255,255,.13);
    border-radius: 12px;
    padding: 12px 22px;
    font-weight: 800;
    transition: all .25s ease;
    box-shadow: 0 7px 22px rgba(82, 125, 255, .2);
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: linear-gradient(105deg, #7196ff, #9582ff);
    color: white;
    border-color: rgba(255,255,255,.2);
    transform: translateY(-2px);
    box-shadow: 0 12px 28px rgba(82, 125, 255, .3);
}

/* INPUTS */

div[data-baseweb="input"] input,
div[data-baseweb="select"] > div,
div[data-testid="stNumberInput"] input {
    background: #111e34;
    color: #edf3ff;
    border-color: #344767;
    border-radius: 10px;
}

div[data-testid="stNumberInput"] button {
    background: #20324f;
    color: white;
    border-color: #344767;
}

div[data-testid="stForm"] {
    background: linear-gradient(145deg, rgba(20, 32, 55, .94), rgba(14, 23, 40, .94));
    border: 1px solid var(--border);
    border-radius: 22px;
    padding: 26px;
}

/* TABLE */

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 14px;
    overflow: hidden;
}

/* GENERAL */

hr {
    border-color: rgba(139, 160, 210, .17);
}

.small-note {
    color: #91a3c0;
    font-size: 11px;
    line-height: 1.8;
}

.stAlert {
    border-radius: 13px;
}

div[data-testid="stPlotlyChart"] {
    background: rgba(17, 27, 47, .4);
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 8px;
}

@media (max-width: 768px) {
    .hero {
        padding: 25px;
    }
    .hero:after {
        display: none;
    }
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. HELPER FUNCTIONS
# =====================================================

def check_api():
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False


def metric_card(label, value, caption):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


def probability_chart(high_risk, low_risk):

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=["High Risk", "Low Risk"],
        y=[high_risk, low_risk],
        marker=dict(
            color=["#ff7898", "#42dfbd"],
            line=dict(width=0)
        ),
        text=[f"{high_risk:.1%}", f"{low_risk:.1%}"],
        textposition="outside",
        textfont=dict(size=14, color="#edf3ff"),
        width=0.48
    ))

    fig.update_layout(
        template="plotly_dark",
        height=330,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=15, r=15, t=40, b=15),
        yaxis=dict(
            range=[0, 1.15],
            tickformat=".0%",
            gridcolor="rgba(139,160,210,.13)",
            title=""
        ),
        xaxis=dict(title=""),
        showlegend=False,
        font=dict(family="DM Sans", color="#dce8ff"),
        bargap=0.55
    )

    return fig


# =====================================================
# 4. SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:16px 0 27px 0;">
        <div style="font-size:10px;color:#64e1d6;letter-spacing:3px;font-weight:800;">
            NOVA INTELLIGENCE
        </div>
        <div style="font-family:Space Grotesk;font-size:29px;font-weight:800;color:#edf3ff;">
            CREDIT<span style="color:#7898ff;">.AI</span>
        </div>
        <div style="font-size:11px;color:#8da1c0;margin-top:4px;">
            Next-generation risk analytics
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### WORKSPACE")

    page = st.radio(
        "Navigation",
        ["Risk Assessment", "About Project"],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("#### SYSTEM STATUS")

    api_online = check_api()

    if api_online:
        st.success("● Backend Connected")
    else:
        st.error("● Backend Offline")

    st.caption("127.0.0.1:8000")

    st.divider()

    st.markdown("#### MODEL ENGINE")

    st.caption("Available classification models")

    for model_name in MODELS:
        st.markdown(
            f"<div style='padding:5px 0;color:#b8c7e0;font-size:12px;'>"
            f"<span style='color:#58dbc9;'>●</span> {model_name}</div>",
            unsafe_allow_html=True
        )

    st.divider()

    st.markdown("""
    <div class="small-note">
        <b style="color:#91aaff;">NOVA CREDIT INTELLIGENCE</b><br>
        Machine Learning Assessment Platform<br><br>
        Educational demonstration · 2026
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# 5. HERO SECTION
# =====================================================

st.markdown("""
<div class="hero">
    <div class="hero-kicker">◈ &nbsp; Intelligent Credit Analytics</div>
    <div class="hero-title">Credit Risk Intelligence</div>
    <div class="hero-description">
        A smarter way to explore borrower risk.
        Analyze financial profiles, generate machine learning predictions,
        and compare insights across five classification models.
    </div>
</div>
""", unsafe_allow_html=True)


# =====================================================
# 6. ABOUT PAGE
# =====================================================

if page == "About Project":

    st.markdown('<div class="section-label">PLATFORM OVERVIEW</div>',
                unsafe_allow_html=True)

    st.markdown("## About NOVA Credit Intelligence")

    st.markdown("""
    This platform demonstrates an end-to-end machine learning credit
    risk assessment pipeline. It uses borrower information to generate
    predictions and compare multiple classification algorithms.
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        metric_card("ML MODELS", "05", "Classification algorithms")

    with col2:
        metric_card("BACKEND", "FastAPI", "REST API inference service")

    with col3:
        metric_card("FRONTEND", "Streamlit", "Interactive dashboard")

    st.markdown("### Technology ecosystem")

    technologies = [
        ("Python", "Core programming language"),
        ("Pandas", "Data manipulation and analysis"),
        ("Scikit-learn", "Machine learning algorithms"),
        ("XGBoost", "Gradient boosting"),
        ("FastAPI", "Backend REST API"),
        ("Streamlit", "Interactive frontend"),
        ("Plotly", "Data visualization"),
        ("SHAP", "Model explainability — planned")
    ]

    for name, description in technologies:
        st.markdown(
            f"<div class='panel' style='padding:13px 18px;'>"
            f"<b style='color:#91aaff;'>{name}</b>"
            f"<span style='color:#9aacc8;font-size:12px;'>"
            f" &nbsp; — &nbsp; {description}</span></div>",
            unsafe_allow_html=True
        )

    st.warning(
        "Educational project using synthetic data. "
        "It is not validated for actual lending decisions."
    )

    st.stop()


# =====================================================
# 7. BORROWER INPUT
# =====================================================

st.markdown('<div class="section-label">01 — BORROWER PROFILE</div>',
            unsafe_allow_html=True)

st.markdown("## Start a new assessment")

st.caption(
    "Enter the borrower's financial and repayment information below."
)

with st.form("borrower_form"):

    st.markdown("#### ◈ Personal & Employment Details")

    c1, c2, c3 = st.columns(3)

    with c1:
        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=28
        )

    with c2:
        occupation = st.text_input(
            "Occupation",
            value="Salaried"
        )

    with c3:
        monthly_income = st.number_input(
            "Monthly Income (₹)",
            min_value=0.0,
            value=45000.0,
            step=1000.0
        )

    st.divider()

    st.markdown("#### ◈ Financial Behaviour")

    c4, c5, c6 = st.columns(3)

    with c4:
        income_consistency_score = st.number_input(
            "Income Consistency",
            min_value=0.0,
            max_value=1.0,
            value=0.85,
            step=0.05,
            help="Value between 0 and 1."
        )

    with c5:
        utility_delay_days = st.number_input(
            "Utility Delay (Days)",
            min_value=0,
            max_value=365,
            value=2
        )

    with c6:
        debt_to_income_ratio = st.number_input(
            "Debt-to-Income Ratio",
            min_value=0.0,
            max_value=1.0,
            value=0.30,
            step=0.05,
            help="Value between 0 and 1."
        )

    st.divider()

    st.markdown("#### ◈ Credit History")

    c7, c8, c9 = st.columns(3)

    with c7:
        active_loans = st.number_input(
            "Active Loans",
            min_value=0,
            max_value=50,
            value=1
        )

    with c8:
        upi_transactions = st.number_input(
            "Monthly UPI Transactions",
            min_value=0,
            max_value=10000,
            value=45
        )

    with c9:
        previous_default = st.selectbox(
            "Previous Loan Default",
            [0, 1],
            format_func=lambda x: "No" if x == 0 else "Yes"
        )

    st.divider()

    st.markdown("#### ◈ Analysis Configuration")

    c10, c11 = st.columns(2)

    with c10:
        selected_model = st.selectbox(
            "Machine Learning Model",
            MODELS,
            index=2
        )

    with c11:
        prediction_mode = st.selectbox(
            "Assessment Mode",
            [
                "Single Model Prediction",
                "Compare All Models"
            ]
        )

    submit = st.form_submit_button(
        "◈  Generate Risk Assessment",
        use_container_width=True
    )


# =====================================================
# 8. API REQUEST
# =====================================================

if submit:

    borrower_data = {
        "age": age,
        "occupation": occupation,
        "monthly_income": monthly_income,
        "income_consistency_score": income_consistency_score,
        "utility_delay_days": utility_delay_days,
        "debt_to_income_ratio": debt_to_income_ratio,
        "active_loans": active_loans,
        "upi_transactions": upi_transactions,
        "previous_default": previous_default
    }

    if not occupation.strip():
        st.error("Please enter an occupation.")
        st.stop()

    if not check_api():
        st.error("Backend is offline. Start FastAPI first.")
        st.stop()

    with st.spinner("◈ Analyzing borrower profile..."):

        try:

            if prediction_mode == "Single Model Prediction":

                payload = {
                    "model_name": selected_model,
                    "borrower_data": borrower_data
                }

                response = requests.post(
                    f"{API_URL}/predict",
                    json=payload,
                    timeout=30
                )

            else:

                payload = {
                    "borrower_data": borrower_data
                }

                response = requests.post(
                    f"{API_URL}/predict-all",
                    json=payload,
                    timeout=30
                )

            response.raise_for_status()

            st.session_state["result"] = response.json()
            st.session_state["borrower_data"] = borrower_data
            st.session_state["mode"] = prediction_mode
            st.session_state["model"] = selected_model

        except requests.exceptions.HTTPError as error:
            st.error(f"API returned an error: {error}")
            st.code(response.text)

        except requests.exceptions.RequestException as error:
            st.error(f"Connection error: {error}")


# =====================================================
# 9. RESULTS DASHBOARD
# =====================================================

if "result" in st.session_state:

    result = st.session_state["result"]
    mode = st.session_state["mode"]

    st.divider()

    st.markdown(
        '<div class="section-label">02 — INTELLIGENCE REPORT</div>',
        unsafe_allow_html=True
    )

    st.markdown("## Assessment results")

    if mode == "Single Model Prediction":

        prediction = result["prediction"]
        risk_label = result["risk_label"]

        high = result["probabilities"]["high_risk_probability"]
        low = result["probabilities"]["low_risk_probability"]

        st.caption(f"Analysis performed using {result['model']}")

        if risk_label == "Low Risk":
            st.markdown(
                '<div class="low-risk">✓ &nbsp; LOW RISK PREDICTION</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                '<div class="high-risk">! &nbsp; HIGH RISK PREDICTION</div>',
                unsafe_allow_html=True
            )

        st.write("")

        m1, m2, m3 = st.columns(3)

        with m1:
            metric_card(
                "PREDICTED CLASS",
                str(prediction),
                "1 = Low Risk · 0 = High Risk"
            )

        with m2:
            metric_card(
                "LOW RISK PROBABILITY",
                f"{low:.2%}",
                "Estimated probability of class 1"
            )

        with m3:
            metric_card(
                "HIGH RISK PROBABILITY",
                f"{high:.2%}",
                "Estimated probability of class 0"
            )

        st.markdown("### Probability distribution")

        chart_col, info_col = st.columns([1.5, 1])

        with chart_col:
            st.plotly_chart(
                probability_chart(high, low),
                use_container_width=True
            )

        with info_col:
            st.markdown(f"""
            <div class="panel">
                <div class="section-label">MODEL INTERPRETATION</div>
                <h3>Risk overview</h3>
                <p style="color:#a9bad3;font-size:13px;line-height:1.9;">
                    The selected machine learning model estimates
                    the likelihood of each outcome based on the
                    submitted borrower profile.
                </p>
                <hr>
                <p style="color:#40d9b7;font-size:13px;">
                    ● &nbsp; Low Risk — Class 1
                </p>
                <p style="color:#ff7898;font-size:13px;">
                    ● &nbsp; High Risk — Class 0
                </p>
                <p style="color:#8fa2bf;font-size:11px;line-height:1.8;">
                    These are model-generated probabilities,
                    not guarantees or lending recommendations.
                </p>
            </div>
            """, unsafe_allow_html=True)

    else:

        predictions = result["predictions"]

        rows = []

        for name, item in predictions.items():

            rows.append({
                "Model": name,
                "Prediction": item["prediction"],
                "Risk": item["risk_label"],
                "High Risk Probability": item["probabilities"]["high_risk_probability"],
                "Low Risk Probability": item["probabilities"]["low_risk_probability"]
            })

        df = pd.DataFrame(rows)

        low_count = int((df["Prediction"] == 1).sum())
        high_count = int((df["Prediction"] == 0).sum())

        m1, m2, m3 = st.columns(3)

        with m1:
            metric_card("MODELS ANALYZED", "05", "All trained models")

        with m2:
            metric_card(
                "LOW RISK PREDICTIONS",
                str(low_count),
                "Models predicting class 1"
            )

        with m3:
            metric_card(
                "HIGH RISK PREDICTIONS",
                str(high_count),
                "Models predicting class 0"
            )

        st.markdown("### Model comparison")

        display_df = df.copy()

        display_df["High Risk Probability"] = display_df[
            "High Risk Probability"
        ].map(lambda x: f"{x:.2%}")

        display_df["Low Risk Probability"] = display_df[
            "Low Risk Probability"
        ].map(lambda x: f"{x:.2%}")

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### Model probability comparison")

        fig = go.Figure()

        fig.add_trace(go.Bar(
            name="High Risk",
            x=df["Model"],
            y=df["High Risk Probability"],
            marker_color="#ff7898"
        ))

        fig.add_trace(go.Bar(
            name="Low Risk",
            x=df["Model"],
            y=df["Low Risk Probability"],
            marker_color="#42dfbd"
        ))

        fig.update_layout(
            template="plotly_dark",
            barmode="group",
            height=420,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=15, r=15, t=35, b=15),
            yaxis=dict(
                range=[0, 1],
                tickformat=".0%",
                gridcolor="rgba(139,160,210,.13)"
            ),
            font=dict(
                family="DM Sans",
                color="#dce8ff"
            ),
            legend=dict(
                orientation="h",
                y=1.12
            ),
            bargap=0.22
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    <div class="small-note">
        DISCLAIMER: This is an educational machine learning demonstration
        using synthetic data. It is not a validated credit scoring system
        and should not be used for real lending decisions.
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# =====================================================
# 10. SHAP EXPLAINABILITY
# =====================================================

if "borrower_data" in st.session_state:

    st.divider()

    st.markdown(
        '<div class="section-label">03 - MODEL EXPLAINABILITY</div>',
        unsafe_allow_html=True
    )

    st.markdown("## Understand the prediction")

    st.caption(
        "Explore which borrower features influenced the selected model."
    )

    explain_col1, explain_col2 = st.columns([1, 2])

    with explain_col1:
        explanation_model = st.selectbox(
            "Model to explain",
            ["Decision Tree", "Random Forest", "XGBoost"],
            index=1,
            key="shap_model"
        )

        explain_button = st.button(
            "Explain Prediction",
            use_container_width=True,
            key="run_shap"
        )

    if explain_button:

        with st.spinner("Calculating SHAP feature contributions..."):

            try:
                explain_response = requests.post(
                    f"{API_URL}/explain",
                    json={
                        "model_name": explanation_model,
                        "borrower_data": st.session_state["borrower_data"]
                    },
                    timeout=120
                )

                explain_response.raise_for_status()

                st.session_state["shap_result"] = explain_response.json()
                st.session_state["shap_model_used"] = explanation_model

            except requests.exceptions.HTTPError:
                st.error("SHAP API returned an error.")
                st.code(explain_response.text)

            except requests.exceptions.RequestException as error:
                st.error(f"Could not connect to the explanation API: {error}")

    if "shap_result" in st.session_state:

        shap_result = st.session_state["shap_result"]
        shap_features = shap_result.get("features", [])

        st.markdown("---")

        st.markdown(
            f"### Feature contributions - {shap_result.get('model', 'Selected model')}"
        )

        st.metric(
            "Base value",
            f"{shap_result.get('base_value', 0):.4f}"
        )

        if shap_features:

            shap_df = pd.DataFrame(shap_features)

            shap_df["absolute_impact"] = shap_df["shap_value"].abs()
            shap_df = shap_df.sort_values(
                "absolute_impact",
                ascending=True
            )

            chart_colors = [
                "#42dfbd" if value >= 0 else "#ff7898"
                for value in shap_df["shap_value"]
            ]

            fig_shap = go.Figure()

            fig_shap.add_trace(go.Bar(
                x=shap_df["shap_value"],
                y=shap_df["feature"],
                orientation="h",
                marker_color=chart_colors,
                text=shap_df["shap_value"].map(
                    lambda value: f"{value:+.4f}"
                ),
                textposition="outside",
                textfont=dict(color="#edf3ff", size=11),
                hovertemplate=(
                    "<b>%{y}</b><br>"
                    "SHAP value: %{x:.5f}<extra></extra>"
                )
            ))

            fig_shap.add_vline(
                x=0,
                line_color="rgba(220,232,255,.5)",
                line_width=1
            )

            fig_shap.update_layout(
                template="plotly_dark",
                height=max(380, len(shap_df) * 42),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=15, r=70, t=25, b=25),
                xaxis_title="SHAP value",
                yaxis_title="",
                font=dict(family="DM Sans", color="#dce8ff"),
                showlegend=False
            )

            st.plotly_chart(
                fig_shap,
                use_container_width=True
            )

            positive_count = int(
                (shap_df["shap_value"] > 0).sum()
            )
            negative_count = int(
                (shap_df["shap_value"] < 0).sum()
            )

            impact_col1, impact_col2 = st.columns(2)

            with impact_col1:
                st.success(
                    f"{positive_count} features support Low Risk"
                )

            with impact_col2:
                st.error(
                    f"{negative_count} features support High Risk"
                )

            st.markdown("### Detailed feature contributions")

            display_shap = shap_df[
                ["feature", "shap_value", "impact"]
            ].copy()

            display_shap["shap_value"] = display_shap[
                "shap_value"
            ].map(lambda value: round(value, 6))

            st.dataframe(
                display_shap.sort_values(
                    "shap_value",
                    key=lambda values: values.abs(),
                    ascending=False
                ),
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                "Green bars indicate positive contributions toward Low Risk. "
                "Pink bars indicate contributions toward High Risk. "
                "These explain the model's learned behavior, not causal effects."
            )

        else:
            st.warning("The API returned no feature contributions.")

# =====================================================
# 11. FOOTER
# =====================================================
# =====================================================

st.divider()

st.markdown("""
<div style="text-align:center;padding:20px 10px;">
    <div style="color:#86a4ff;font-family:Space Grotesk;
                font-size:16px;font-weight:800;letter-spacing:3px;">
        NOVA CREDIT INTELLIGENCE
    </div>
    <div style="color:#71839f;font-size:11px;margin-top:9px;">
        Engineered with Python · FastAPI · Scikit-learn · Streamlit · Plotly
    </div>
    <div style="color:#536580;font-size:10px;margin-top:6px;">
        Intelligent analytics. Explainable decisions.
    </div>
</div>
""", unsafe_allow_html=True)

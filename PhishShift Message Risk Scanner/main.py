
import streamlit as st
import joblib
import re
from datetime import datetime

# PAGE CONFIGURATION
st.set_page_config(
    page_title="PhishShift Security Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# LOAD TRAINED MODEL
@st.cache_resource
def load_model():
    model = joblib.load("models/logistic_regression.pkl")
    vectorizer = joblib.load("models/tfidf_vectorizer.pkl")
    return model, vectorizer

model, tfidf = load_model()

# RESET OLD HISTORY FORMAT SAFELY
if "history" not in st.session_state:
    st.session_state.history = []

# Keep only valid history records
st.session_state.history = [
    item for item in st.session_state.history
    if isinstance(item, dict) and "Result" in item
]

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(ellipse at 10% 10%, #25205c 0%, transparent 38%),
        radial-gradient(ellipse at 90% 15%, #073b55 0%, transparent 35%),
        radial-gradient(ellipse at 50% 100%, #241342 0%, transparent 45%),
        #070914;
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #15152e, #0c1528);
    border-right: 1px solid #423b79;
}

[data-testid="stSidebar"] * {
    color: #e0e7ff;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
}

header, footer {
    visibility: hidden;
}

.topbar {
    background: linear-gradient(115deg,
        rgba(49, 46, 129, 0.85),
        rgba(8, 92, 130, 0.75),
        rgba(40, 25, 75, 0.9));
    border: 1px solid #6258b8;
    border-radius: 20px;
    padding: 28px;
    margin-bottom: 28px;
    box-shadow: 0 10px 35px #312e8133;
}

.topbar h1 {
    color: #ffffff;
    font-size: 34px;
    margin: 0;
}

.topbar p {
    color: #c7d2fe;
    margin-top: 8px;
}

.status {
    color: #34d399 !important;
    font-weight: bold;
}

.heading {
    color: #a5b4fc;
    font-size: 21px;
    font-weight: 800;
    margin: 24px 0 14px;
    letter-spacing: 1px;
}

.stat {
    background: linear-gradient(145deg,
        rgba(38, 40, 83, 0.95),
        rgba(14, 28, 51, 0.95));
    border: 1px solid #5550a8;
    border-radius: 18px;
    padding: 23px;
    min-height: 115px;
    box-shadow: 0 8px 25px #00000044;
}

.stat-label {
    color: #b7c4e8;
    font-size: 14px;
}

.stat-value {
    color: #67e8f9;
    font-size: 29px;
    font-weight: 800;
    margin-top: 12px;
}

.panel {
    background: linear-gradient(145deg,
        rgba(27, 31, 66, 0.96),
        rgba(12, 25, 46, 0.96));
    border: 1px solid #45458d;
    border-radius: 20px;
    padding: 24px;
    box-shadow: 0 10px 30px #00000055;
}

div.stButton > button {
    background: linear-gradient(100deg, #6366f1, #0891b2);
    color: white;
    border: 1px solid #818cf8;
    border-radius: 12px;
    height: 50px;
    font-size: 17px;
    font-weight: 800;
    box-shadow: 0 5px 20px #4f46e544;
}

div.stButton > button:hover {
    background: linear-gradient(100deg, #4f46e5, #0e7490);
    color: white;
    border: 1px solid #a5b4fc;
}

textarea {
    background: #10162c !important;
    color: white !important;
    border: 1px solid #5550a8 !important;
    border-radius: 13px !important;
}

[data-testid="stMetric"] {
    background: #171b36;
    border: 1px solid #45458d;
    border-radius: 15px;
    padding: 18px;
}

[data-testid="stMetricValue"] {
    color: #67e8f9;
}

.stProgress > div > div > div {
    background: linear-gradient(90deg, #6366f1, #22d3ee);
}
</style>
""", unsafe_allow_html=True)


# SIDEBAR
with st.sidebar:
    st.markdown("# 🛡️ PhishShift")
    st.caption("SECURITY INTELLIGENCE")
    st.divider()

    st.markdown("### 🏠 Dashboard")
    st.markdown("### 🔍 Message Scanner")
    st.markdown("### 📊 Analysis")
    st.markdown("### 🕘 Scan History")

    st.divider()
    st.markdown("### SYSTEM STATUS")
    st.success("AI Model Loaded")
    st.info("NLP Engine Active")


# HEADER
st.markdown("""
<div class="topbar">
    <h1>🛡️ Security Operations Center</h1>
    <p>PhishShift | Intelligent Message Risk Scanner</p>
    <p>Advanced NLP & Machine Learning Threat Detection</p>
    <p class="status">● SYSTEM ONLINE</p>
</div>
""", unsafe_allow_html=True)


# DASHBOARD METRICS
total_scans = len(st.session_state.history)

phishing_count = sum(
    1 for item in st.session_state.history
    if item.get("Result") == "Potential Phishing"
)

legitimate_count = sum(
    1 for item in st.session_state.history
    if item.get("Result") == "Likely Legitimate"
)

st.markdown(
    '<div class="heading">📊 SECURITY OVERVIEW</div>',
    unsafe_allow_html=True
)

a, b, c, d = st.columns(4)

stats = [
    ("Total Scans", total_scans),
    ("Phishing Alerts", phishing_count),
    ("Legitimate Messages", legitimate_count),
    ("Model Status", "ACTIVE")
]

for col, (label, value) in zip([a, b, c, d], stats):
    with col:
        st.markdown(f"""
        <div class="stat">
            <div class="stat-label">{label}</div>
            <div class="stat-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)


# MESSAGE SCANNER
st.markdown(
    '<div class="heading">🔍 MESSAGE THREAT SCANNER</div>',
    unsafe_allow_html=True
)

left, right = st.columns([1.5, 1])

with left:
    st.markdown('<div class="panel">', unsafe_allow_html=True)

    message = st.text_area(
        "Enter Email or SMS Message",
        height=190,
        placeholder="Paste your message here..."
    )

    analyze = st.button(
        "⚡ ANALYZE MESSAGE",
        use_container_width=True
    )

    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="panel">', unsafe_allow_html=True)

    st.markdown("### 🛡️ Protection Engine")
    st.write("**Technology**")
    st.write("Natural Language Processing")

    st.write("**Classification Model**")
    st.write("Logistic Regression + TF-IDF")

    st.write("**Input Channels**")
    st.write("Email | SMS")

    st.write("**Detection Mode**")
    st.write("Automated Risk Assessment")

    st.markdown('</div>', unsafe_allow_html=True)


# MESSAGE ANALYSIS
if analyze:

    if not message.strip():
        st.warning("Please enter a message.")

    else:
        features = tfidf.transform([message])

        if features.nnz == 0:
            st.error("Unable to analyze this message reliably.")
            st.warning(
                "No words were recognized by the model vocabulary. "
                "Try a more detailed message."
            )

        else:
            probabilities = model.predict_proba(features)[0]

            phishing_index = list(model.classes_).index("Phishing")
            probability = float(probabilities[phishing_index])
            confidence = probability * 100

            if probability >= 0.60:
                result = "Potential Phishing"
                status = "danger"

            elif probability <= 0.40:
                result = "Likely Legitimate"
                status = "safe"

            else:
                result = "Manual Review Required"
                status = "warning"

            risk_words = [
                "verify your account",
                "urgent action",
                "click here",
                "account suspended",
                "claim your reward",
                "limited time",
                "confirm your details",
                "unusual activity",
                "immediately",
                "update your password"
            ]

            cues = [
                word for word in risk_words
                if word in message.lower()
            ]

            if re.search(
                r"https?://\S+|www\.\S+|bit\.ly|tinyurl",
                message.lower()
            ):
                cues.append("URL pattern detected")

            # SAVE SCAN HISTORY
            st.session_state.history.insert(0, {
                "Time": datetime.now().strftime("%H:%M:%S"),
                "Result": result,
                "Phishing Probability": f"{confidence:.2f}%"
            })

            st.divider()

            st.markdown(
                '<div class="heading">🎯 ANALYSIS RESULTS</div>',
                unsafe_allow_html=True
            )

            r1, r2, r3 = st.columns(3)

            with r1:
                st.metric(
                    "Phishing Probability",
                    f"{confidence:.2f}%"
                )

            with r2:
                st.metric("Risk Indicators", len(cues))

            with r3:
                st.metric("Recognized Features", features.nnz)

            # PREDICTION
            st.markdown("### 🚨 Detection Result")

            if status == "danger":
                st.error("⚠️ " + result)
                st.warning(
                    "Avoid clicking suspicious links or sharing "
                    "passwords and personal information."
                )

            elif status == "safe":
                st.success("✅ " + result)
                st.info(
                    "No strong phishing signal was detected. "
                    "Verify the sender independently."
                )

            else:
                st.warning("⚠️ " + result)
                st.info(
                    "Manual verification is recommended "
                    "before taking action."
                )

            st.markdown("### Risk Probability")
            st.progress(probability)

            # RISK EXPLANATION
            st.markdown(
                '<div class="heading">🔎 RISK INDICATORS</div>',
                unsafe_allow_html=True
            )

            if cues:
                for cue in cues:
                    st.write("⚠️", cue)
            else:
                st.write(
                    "No predefined suspicious indicators detected."
                )

            # RECOMMENDATION
            st.markdown(
                '<div class="heading">💡 SECURITY RECOMMENDATION</div>',
                unsafe_allow_html=True
            )

            if status == "danger":
                st.warning(
                    "Do not click suspicious links or share "
                    "personal information."
                )

            elif status == "warning":
                st.info(
                    "Verify the sender independently before "
                    "taking any action."
                )

            else:
                st.success(
                    "No strong phishing signal was detected. "
                    "Still verify the sender before trusting the message."
                )


# SCAN HISTORY
st.markdown(
    '<div class="heading">🕘 RECENT SCAN HISTORY</div>',
    unsafe_allow_html=True
)

if st.session_state.history:
    st.dataframe(
        st.session_state.history,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No messages scanned yet.")





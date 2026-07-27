import streamlit as st
import pandas as pd
import time
import joblib

# @st.cache_resource
# def load_model():
#     return joblib.load("college_model.pkl")

# model = load_model()


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Telangana College Recommendation System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- GLOBAL STYLES ----------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"]  {
    font-family: 'Poppins', sans-serif;
}

/* Hide default streamlit chrome for a cleaner look */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

/* ---------- Hero header ---------- */
.main-title{
    background: linear-gradient(120deg, #2563eb 0%, #7c3aed 50%, #db2777 100%);
    background-size: 200% 200%;
    animation: gradientShift 8s ease infinite;
    padding: 34px 25px;
    border-radius: 20px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 10px 30px rgba(124, 58, 237, 0.35);
}

@keyframes gradientShift {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

.main-title h1{
    font-weight: 800;
    letter-spacing: 0.5px;
    margin-bottom: 6px;
    text-shadow: 0 2px 10px rgba(0,0,0,0.25);
}

.main-title h4{
    font-weight: 400;
    opacity: 0.92;
    margin: 0;
}

.subtitle{
    text-align: center;
    font-size: 15px;
    color: #9ca3af;
    margin-top: -18px;
    margin-bottom: 22px;
}

/* ---------- Section headers ---------- */
.section-header{
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 22px;
    font-weight: 700;
    margin: 6px 0 14px 0;
    padding-bottom: 8px;
    border-bottom: 2px solid rgba(124, 58, 237, 0.25);
}

/* ---------- Cards ---------- */
.custom-card{
    background: #111827;
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 22px 22px 8px 22px;
    margin-bottom: 22px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.25);
}

/* ---------- Metrics ---------- */
div[data-testid="stMetric"]{
    background: linear-gradient(145deg, #111827, #1f2937);
    padding: 18px;
    border-radius: 14px;
    border: 1px solid rgba(255,255,255,0.05);
    box-shadow: 0 4px 14px rgba(0,0,0,0.25);
    transition: transform 0.2s ease;
}

div[data-testid="stMetric"]:hover{
    transform: translateY(-3px);
}

/* ---------- Buttons ---------- */
.stButton>button{
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border-radius: 12px;
    height: 52px;
    width: 100%;
    font-size: 17px;
    font-weight: 600;
    border: none;
    transition: all 0.2s ease;
    box-shadow: 0 4px 14px rgba(37, 99, 235, 0.35);
}

.stButton>button:hover{
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(124, 58, 237, 0.45);
    color: white;
}

/* ---------- Badges for chance level (visual only) ---------- */
.badge{
    display:inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
}

/* ---------- Divider ---------- */
.soft-divider{
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.15), transparent);
    margin: 28px 0;
    border: none;
}

/* ---------- Footer ---------- */
.footer-card{
    background: linear-gradient(145deg, #111827, #1f2937);
    border-radius: 16px;
    padding: 24px;
    text-align: center;
    margin-top: 10px;
    border: 1px solid rgba(255,255,255,0.06);
}

.footer-card h3{
    margin-bottom: 4px;
}

.footer-card p{
    color: #9ca3af;
    margin: 2px 0;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HERO ----------------
st.markdown("""
<div class="main-title">
<h1>🎓 Telangana College Recommendation System</h1>
<h4>Find the Best Engineering College Based on Your TG EAPCET Rank</h4>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="subtitle">📊 Powered by TG EAPCET 2025 First Phase Seat Allotment Data</div>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    df = pd.read_csv(
        "TGEAPCET_2025_LASTRANKS_FirstPhase.csv",
        header=1
    )

    # Clean column names
    df.columns = (  
        df.columns
        .str.strip()
        .str.replace(" ", "_")
        .str.replace(r"_+", "_", regex=True)
    )

    # Rename columns
    df.rename(columns={
        "Inst_Code": "Institute_Code",
        "Co_Educatio_n": "Co_Education"
    }, inplace=True)

    # District Mapping
    district_map = {
        "HYD": "Hyderabad",
        "MDL": "Medchal-Malkajgiri",
        "RR": "Ranga Reddy",
        "KGM": "Khammam",
        "SRP": "Suryapet",
        "WGL": "Warangal",
        "KHM": "Khammam",
        "MED": "Medak",
        "SRD": "Sangareddy",
        "KMR": "Kamareddy",
        "NZB": "Nizamabad",
        "KRM": "Karimnagar",
        "SDP": "Siddipet",
        "JTL": "Jagtial",
        "MHB": "Mahabubabad",
        "PDL": "Peddapalli",
        "SRC": "Rajanna Sircilla",
        "WNP": "Wanaparthy",
        "MBN": "Mahabubnagar",
        "HNK": "Hanamkonda",
        "NPT": "Nagarkurnool",
        "NLG": "Nalgonda",
        "YBG": "Yadadri Bhuvanagiri"
    }

    df["District"] = df["Dist_Code"].map(district_map)

    return df


with st.spinner("Loading dataset..."):
    df = load_data()
        
    # ---------------- LOAD ML MODEL ----------------

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("### ℹ️ About")
    st.write(
        "This tool helps TG EAPCET candidates shortlist engineering "
        "colleges based on last year's closing ranks, category, gender, "
        "branch and district preferences."
    )
    st.markdown("---")
    st.markdown("### 🧭 How to use")
    st.markdown(
        "1. Enter your **TG EAPCET rank**\n"
        "2. Pick your **category** and **gender**\n"
        "3. Choose a **branch** and (optionally) a **district**\n"
        "4. Click **Get Recommendations**"
    )
    st.markdown("---")
    st.markdown("### 🔥 Chance Legend")
    st.markdown("🔥 **Very High** — rank very close to closing rank")
    st.markdown("✅ **High** — good probability")
    st.markdown("⚠️ **Moderate** — worth trying as a backup")

# ---------------- METRICS ----------------
st.markdown('<div class="section-header">📈 Dataset Overview</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🏫 Total Colleges", len(df))

with col2:
    st.metric("📚 Branches", df["Branch_Name"].nunique())

with col3:
    st.metric("📍 Districts", df["District"].nunique())

st.markdown('<hr class="soft-divider">', unsafe_allow_html=True)

# ---------------- USER INPUT ----------------
st.markdown('<div class="section-header">📝 Enter Your Details</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        rank = st.number_input(
            "TG EAPCET Rank",
            min_value=1,
            value=1,
            help="Enter your TG EAPCET rank as shown on your rank card."
        )

        category = st.selectbox(
            "Category",
            ["OC", "BC_A", "BC_B", "BC_C", "BC_D", "BC_E", "SC", "ST", "EWS"],
            help="Select the reservation category applicable to you."
        )

        gender = st.selectbox(
            "Gender",
            ["BOYS", "GIRLS"]
        )

    with col2:

        branch = st.selectbox(
            "Branch",
            sorted(df["Branch_Name"].dropna().unique()),
            help="Choose the engineering branch you're interested in."
        )

        district = st.selectbox(
            "District",
            ["All"] + sorted(df["District"].dropna().unique()),
            help="Filter colleges by district, or choose 'All' to see every district."
        )

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- RECOMMENDATION ----------------

def chance_level(closing_rank, student_rank):

    diff = closing_rank - student_rank

    if diff <= 500:
        return "🔥 Very High"

    elif diff <= 1500:
        return "✅ High"

    else:
        return "⚠️ Moderate"


col_btn1, col_btn2 = st.columns(2)

with col_btn1:
    search_clicked = st.button("🔍 Get Recommendations", use_container_width=True)

with col_btn2:
    reset_clicked = st.button("🔄 Reset", use_container_width=True)

if reset_clicked:
    st.rerun()

if search_clicked:

    column = f"{category}_{gender}"
    
    # ---------------- MACHINE LEARNING PREDICTION ----------------

# Find the first matching college for the selected branch

    if column not in df.columns:
        st.error("Selected Category/Gender not available.")
        st.stop()

    with st.spinner("🔎 Finding the best colleges for you..."):
        time.sleep(0.4)

        result = df[df["Branch_Name"] == branch].copy()

        if district != "All":
            result = result[result["District"] == district]

        result = result[
            (result[column] >= rank) &
            (result[column] <= rank + 2500)
        ].copy()

    if result.empty:

        st.warning("😕 No colleges found. Try widening your search (different branch or district).")

    else:

        result = result.sort_values(column)

        result["Difference"] = result[column] - rank

        result["Chance"] = result[column].apply(
            lambda x: chance_level(x, rank)
        )

        st.markdown('<hr class="soft-divider">', unsafe_allow_html=True)
        st.markdown('<div class="section-header">🎯 Your Recommendations</div>', unsafe_allow_html=True)

        st.success(f"✅ {len(result)} Colleges Found")

        m1, m2, m3 = st.columns(3)
        with m1:
            st.metric("🥇 Best Match", result.iloc[0]["Institute_Name"][:22] + "…"
                       if len(result.iloc[0]["Institute_Name"]) > 22 else result.iloc[0]["Institute_Name"])
        with m2:
            st.metric("🔥 Very High Chance", int((result["Chance"] == "🔥 Very High").sum()))
        with m3:
            st.metric("✅ High Chance", int((result["Chance"] == "✅ High").sum()))

        st.dataframe(
            result[
                [
                    "Institute_Name",
                    "District",
                    "Place",
                    "Branch_Name",
                    column,
                    "Difference",
                    "Chance"
                ]
            ].rename(
                columns={
                    column: "Closing Rank"
                }
            ),
            use_container_width=True,
            hide_index=True
        )

        csv = result.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download Results",
            csv,
            "college_recommendations.csv",
            "text/csv",
            use_container_width=True
        )

# ---------------- FOOTER ----------------

st.markdown('<hr class="soft-divider">', unsafe_allow_html=True)

st.markdown("""
<div class="footer-card">
<h3>🎓 Telangana College Recommendation System</h3>
<p>Developed by <b>Shaik Mujahid</b></p>
<p>B.Tech CSE (AIML)</p>
<p>Lords Institute of Engineering &amp; Technology</p>
</div>
""", unsafe_allow_html=True)
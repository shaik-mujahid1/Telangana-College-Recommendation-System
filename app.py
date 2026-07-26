import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Telangana College Recommendation System",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>

.main-title{
background:linear-gradient(90deg,#2563eb,#7c3aed);
padding:25px;
border-radius:15px;
text-align:center;
color:white;
margin-bottom:20px;
box-shadow:0px 5px 15px rgba(0,0,0,0.25);
}

.subtitle{
text-align:center;
font-size:18px;
color:#d1d5db;
margin-top:-10px;
margin-bottom:20px;
}

.stButton>button{
background:#2563eb;
color:white;
border-radius:10px;
height:50px;
width:100%;
font-size:18px;
font-weight:bold;
border:none;
}

.stButton>button:hover{
background:#1d4ed8;
color:white;
}

div[data-testid="stMetric"]{
background:#111827;
padding:15px;
border-radius:12px;
box-shadow:0 0 10px rgba(0,0,0,0.2);
}

</style>
""",unsafe_allow_html=True)

st.markdown("""
<div class="main-title">
<h1>🎓 Telangana College Recommendation System</h1>
<h4>Find the Best Engineering College Based on Your TG EAPCET Rank</h4>
</div>
""",unsafe_allow_html=True)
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


df = load_data()

st.success("✅ Dataset Loaded Successfully")

col1,col2,col3=st.columns(3)

with col1:
    st.metric("🏫 Total Colleges",len(df))

with col2:
    st.metric("📚 Branches",df["Branch_Name"].nunique())

with col3:
    st.metric("📍 Districts",df["District"].nunique())  
# ---------------- USER INPUT ----------------

st.markdown("## 📝 Enter Your Details")

col1, col2 = st.columns(2)

with col1:
    rank = st.number_input(
        "TG EAPCET Rank",
        min_value=1,
        value=1
    )

    category = st.selectbox(
        "Category",
        ["OC", "BC_A", "BC_B", "BC_C", "BC_D", "BC_E", "SC", "ST", "EWS"]
    )

    gender = st.selectbox(
        "Gender",
        ["BOYS", "GIRLS"]
    )

with col2:

    branch = st.selectbox(
        "Branch",
        sorted(df["Branch_Name"].dropna().unique())
    )

    district = st.selectbox(
        "District",
        ["All"] + sorted(df["District"].dropna().unique())
    )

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

    if column not in df.columns:
        st.error("Selected Category/Gender not available.")
        st.stop()

    result = df[df["Branch_Name"] == branch].copy()

    if district != "All":
        result = result[result["District"] == district]

    result = result[
        (result[column] >= rank) &
        (result[column] <= rank + 2500)
    ].copy()

    if result.empty:

        st.warning("No colleges found.")

    else:

        result = result.sort_values(column)

        result["Difference"] = result[column] - rank

        result["Chance"] = result[column].apply(
            lambda x: chance_level(x, rank)
        )

        st.success(f"✅ {len(result)} Colleges Found")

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
            use_container_width=True
        )

        csv = result.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download Results",
            csv,
            "college_recommendations.csv",
            "text/csv"
        )

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown("""
<center>

### 🎓 Telangana College Recommendation System

Developed by **Shaik Mujahid**

B.Tech CSE (AIML)

Lords Institute of Engineering & Technology

</center>
""",unsafe_allow_html=True)
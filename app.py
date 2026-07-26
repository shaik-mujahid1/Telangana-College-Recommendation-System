import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Telangana College Recommendation System",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM CSS FOR ADVANCED UI/UX ----------------
st.markdown("""
<style>
    /* Global Styles */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Hero Banner Styling */
    .hero-container {
        background: linear-gradient(135deg, rgba(37, 99, 235, 0.9) 0%, rgba(124, 58, 237, 0.9) 100%),
                    url('https://images.unsplash.com/photo-1523050854058-8df90110c9f1?q=80&w=1200&auto=format&fit=crop');
        background-size: cover;
        background-position: center;
        padding: 40px 20px;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }

    .hero-title {
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        margin-bottom: 8px !important;
        color: #FFFFFF !important;
        letter-spacing: -0.5px;
    }

    .hero-subtitle {
        font-size: 1.1rem;
        opacity: 0.9;
        font-weight: 300;
        max-width: 600px;
        margin: 0 auto;
    }

    /* Metric Cards Redesign */
    div[data-testid="stMetric"] {
        background: rgba(17, 24, 39, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.08);
        padding: 20px;
        border-radius: 16px;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 20px rgba(0,0,0,0.15);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        border-color: rgba(37, 99, 235, 0.5);
    }

    div[data-testid="stMetricLabel"] {
        color: #9CA3AF !important;
        font-size: 0.9rem !important;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        color: #60A5FA !important;
        font-weight: 700 !important;
    }

    /* Custom Input Panel Cards */
    .input-card {
        background: rgba(17, 24, 39, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
    }

    /* Button Enhancements */
    .stButton > button {
        border-radius: 12px !important;
        height: 48px !important;
        font-size: 16px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 14px rgba(37, 99, 235, 0.3) !important;
    }

    /* Primary Action Button */
    .stButton > button[kind="primary"], div.row-widget.stButton > button:first-child {
        background: linear-gradient(90deg, #2563EB 0%, #3B82F6 100%) !important;
        color: white !important;
        border: none !important;
    }

    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(37, 99, 235, 0.4) !important;
    }

    /* Creator Profile Card */
    .creator-card {
        background: linear-gradient(180deg, rgba(31, 41, 55, 0.4) 0%, rgba(17, 24, 39, 0.8) 100%);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        margin-top: 40px;
    }

    .creator-badge {
        background: rgba(37, 99, 235, 0.15);
        color: #60A5FA;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 8px;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0F172A !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HERO HEADER ----------------
st.markdown("""
<div class="hero-container">
    <div class="hero-title">🎓 Telangana College Recommender</div>
    <div class="hero-subtitle">Discover your top engineering college options based on official TG EAPCET cutoffs</div>
</div>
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

df = load_data()

# ---------------- METRICS ROW ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🏫 Total Colleges", f"{len(df):,}")

with col2:
    st.metric("📚 Specialization Branches", f"{df['Branch_Name'].nunique():,}")

with col3:
    st.metric("📍 Districts Covered", f"{df['District'].nunique():,}")  

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- USER INPUT SIDEBAR UI ----------------
st.sidebar.markdown("### 🎛️ Filter Criteria")
st.sidebar.markdown("Configure your rank details below to discover matches.")

with st.sidebar:
    rank = st.number_input(
        "TG EAPCET Rank",
        min_value=1,
        value=1,
        help="Enter your official TG EAPCET entrance rank"
    )

    category = st.selectbox(
        "Reservation Category",
        ["OC", "BC_A", "BC_B", "BC_C", "BC_D", "BC_E", "SC", "ST", "EWS"]
    )

    gender = st.selectbox(
        "Gender Target",
        ["BOYS", "GIRLS"]
    )

    st.markdown("---")

    branch = st.selectbox(
        "Preferred Branch",
        sorted(df["Branch_Name"].dropna().unique())
    )

    district = st.selectbox(
        "District Preference",
        ["All"] + sorted(df["District"].dropna().unique())
    )

    st.markdown("<br>", unsafe_allow_html=True)
    
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        search_clicked = st.button("🔍 Search", use_container_width=True, type="primary")
    with col_btn2:
        reset_clicked = st.button("🔄 Reset", use_container_width=True)

if reset_clicked:
    st.rerun()

# ---------------- RECOMMENDATION LOGIC & UI ----------------

def chance_level(closing_rank, student_rank):
    diff = closing_rank - student_rank
    if diff <= 500:
        return "🔥 Very High"
    elif diff <= 1500:
        return "✅ High"
    else:
        return "⚠️ Moderate"

if search_clicked:  
    column = f"{category}_{gender}"

    if column not in df.columns:
        st.error("❌ Selected Category/Gender combination is unavailable in the records.")
        st.stop()

    result = df[df["Branch_Name"] == branch].copy()

    if district != "All":
        result = result[result["District"] == district]

    result = result[
        (result[column] >= rank) &
        (result[column] <= rank + 2500)
    ].copy()

    st.markdown("### 🎯 Recommended Colleges")

    if result.empty:
        st.info("💡 No matching colleges found within a close range (+2500 ranks) of your inputs. Try broadening your district selection or branch preferences.")
    else:
        result = result.sort_values(column)
        result["Difference"] = result[column] - rank
        result["Chance"] = result[column].apply(
            lambda x: chance_level(x, rank)
        )

        st.success(f"🎉 **{len(result)} Eligible Colleges Found** within your score range!")

        # Dynamic Data Table UI
        formatted_df = result[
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
                column: "Closing Rank",
                "Institute_Name": "College Name",
                "Branch_Name": "Branch"
            }
        )

        st.dataframe(
            formatted_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Closing Rank": st.column_config.NumberColumn(format="%d"),
                "Difference": st.column_config.NumberColumn(format="+%d"),
                "Chance": st.column_config.TextColumn(help="Admission likelihood indicator")
            }
        )

        csv = result.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download Recommendations CSV",
            csv,
            "college_recommendations.csv",
            "text/csv",
            use_container_width=False
        )

else:
    # Default State Context Callout
    st.info("👈 Please set your rank and preferences in the sidebar and click **Search** to view eligible colleges.")

# ---------------- FOOTER & CREATOR PROFILE ----------------
st.markdown("""
<div class="creator-card">
    <div class="creator-badge">DEVELOPER PROFILE</div>
    <h3 style="margin: 4px 0; color: white;">Shaik Mujahid</h3>
    <p style="color: #9CA3AF; margin-bottom: 12px; font-size: 0.95rem;">B.Tech CSE (AIML) &bull; Lords Institute of Engineering & Technology</p>
    <p style="color: #6B7280; font-size: 0.85rem; margin: 0;">Telangana College Recommendation System &copy; 2026</p>
</div>
""", unsafe_allow_html=True)
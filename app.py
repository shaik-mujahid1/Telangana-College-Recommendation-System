import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Telangana College Recommender Pro",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- ADVANCED SAAS CSS UI ----------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Full Page Background */
    .stApp {
        background: #0B0F19;
        color: #F3F4F6;
    }

    /* Hero Banner Gradient with Glow */
    .hero-box {
        position: relative;
        background: linear-gradient(135deg, rgba(37, 99, 235, 0.25) 0%, rgba(124, 58, 237, 0.25) 100%);
        border: 1px solid rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(20px);
        border-radius: 24px;
        padding: 40px 30px;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.2);
    }

    .hero-badge {
        background: linear-gradient(90deg, #3B82F6, #8B5CF6);
        color: #FFFFFF;
        padding: 6px 16px;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
        display: inline-block;
        margin-bottom: 12px;
        box-shadow: 0 0 15px rgba(59, 130, 246, 0.5);
    }

    .hero-title {
        font-size: 2.8rem;
        font-weight: 800;
        letter-spacing: -1px;
        background: linear-gradient(180deg, #FFFFFF 0%, #9CA3AF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }

    .hero-subtitle {
        color: #9CA3AF;
        font-size: 1.1rem;
        font-weight: 400;
        max-width: 650px;
        margin: 0 auto;
    }

    /* Metric Cards Glassmorphism */
    div[data-testid="stMetric"] {
        background: rgba(17, 24, 39, 0.7) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 20px !important;
        padding: 20px !important;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        border-color: rgba(59, 130, 246, 0.4) !important;
        box-shadow: 0 15px 35px rgba(37, 99, 235, 0.2) !important;
    }

    div[data-testid="stMetricLabel"] {
        color: #9CA3AF !important;
        font-size: 0.85rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    div[data-testid="stMetricValue"] {
        color: #60A5FA !important;
        font-weight: 800 !important;
        font-size: 2rem !important;
    }

    /* Custom College Cards */
    .college-card {
        background: linear-gradient(180deg, rgba(17, 24, 39, 0.8) 0%, rgba(11, 15, 25, 0.9) 100%);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 22px;
        margin-bottom: 16px;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }

    .college-card:hover {
        border-color: rgba(99, 102, 241, 0.4);
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.3);
    }

    .college-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #F9FAFB;
        margin-bottom: 6px;
    }

    .tag-district {
        background: rgba(59, 130, 246, 0.15);
        color: #60A5FA;
        border: 1px solid rgba(59, 130, 246, 0.3);
        padding: 3px 10px;
        border-radius: 8px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-block;
        margin-right: 6px;
    }

    .tag-branch {
        background: rgba(139, 92, 246, 0.15);
        color: #A78BFA;
        border: 1px solid rgba(139, 92, 246, 0.3);
        padding: 3px 10px;
        border-radius: 8px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-block;
    }

    .chance-high {
        color: #34D399;
        font-weight: 700;
    }

    .chance-very-high {
        color: #60A5FA;
        font-weight: 700;
    }

    .chance-mod {
        color: #FBBF24;
        font-weight: 700;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #2563EB 0%, #4F46E5 100%) !important;
        color: white !important;
        border-radius: 14px !important;
        height: 52px !important;
        font-weight: 700 !important;
        border: none !important;
        box-shadow: 0 8px 25px rgba(37, 99, 235, 0.35) !important;
        transition: all 0.3s ease !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 12px 30px rgba(37, 99, 235, 0.5) !important;
    }

    /* Footer Profile Card */
    .footer-card {
        background: rgba(17, 24, 39, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 30px;
        text-align: center;
        margin-top: 50px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HERO HEADER ----------------
st.markdown("""
<div class="hero-box">
    <div class="hero-badge">✨ TG EAPCET 2026 Admissions</div>
    <div class="hero-title">Engineering College Finder</div>
    <div class="hero-subtitle">Smart AI-powered cut-off match engine tailored for Telangana state engineering admissions</div>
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

# ---------------- DASHBOARD TOP STATS ----------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🏫 Colleges Indexed", f"{len(df):,}")

with col2:
    st.metric("📚 Active Branches", f"{df['Branch_Name'].nunique():,}")

with col3:
    st.metric("📍 Covered Districts", f"{df['District'].nunique():,}")

with col4:
    st.metric("⚡ Phase Data", "First Phase 2025")

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- SIDEBAR CONTROLS ----------------
st.sidebar.markdown("## 🎯 Filter Parameters")

with st.sidebar:
    rank = st.number_input(
        "Enter Your TG EAPCET Rank",
        min_value=1,
        value=15000,
        step=500,
        help="Type or select your achieved overall entrance rank"
    )

    category = st.selectbox(
        "Reservation Category",
        ["OC", "BC_A", "BC_B", "BC_C", "BC_D", "BC_E", "SC", "ST", "EWS"]
    )

    gender = st.selectbox(
        "Gender Preference",
        ["BOYS", "GIRLS"]
    )

    st.markdown("---")

    branch = st.selectbox(
        "Preferred Branch",
        sorted(df["Branch_Name"].dropna().unique())
    )

    district = st.selectbox(
        "Target District",
        ["All"] + sorted(df["District"].dropna().unique())
    )

    st.markdown("<br>", unsafe_allow_html=True)
    
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        search_clicked = st.button("🚀 Match Now", use_container_width=True, type="primary")
    with col_btn2:
        reset_clicked = st.button("🔄 Reset", use_container_width=True)

if reset_clicked:
    st.rerun()

# ---------------- RECOMMENDATION ENGINE & VISUAL CARDS ----------------

def chance_level(closing_rank, student_rank):
    diff = closing_rank - student_rank
    if diff <= 500:
        return "🔥 Very High Chance", "chance-very-high"
    elif diff <= 1500:
        return "✅ High Chance", "chance-high"
    else:
        return "⚠️ Moderate Chance", "chance-mod"

if search_clicked:
    column = f"{category}_{gender}"

    if column not in df.columns:
        st.error("⚠️ Selected Category/Gender configuration was not found in dataset columns.")
        st.stop()

    result = df[df["Branch_Name"] == branch].copy()

    if district != "All":
        result = result[result["District"] == district]

    result = result[
        (result[column] >= rank) &
        (result[column] <= rank + 3000)
    ].copy()

    if result.empty:
        st.warning("🔍 No colleges were matched within +3000 rank margin. Try selecting 'All' districts or a broader specialization branch.")
    else:
        result = result.sort_values(column)
        result["Difference"] = result[column] - rank
        
        st.markdown(f"### 🌟 Top Recommendation Results ({len(result)} Eligible Options Found)")

        # Display Top Interactive Chart
        fig = px.bar(
            result.head(10),
            x="Institute_Code",
            y=column,
            color="District",
            title="Top 10 College Cutoff Comparison (Closing Rank vs Yours)",
            labels={column: "Closing Rank", "Institute_Code": "College Code"},
            template="plotly_dark",
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_family="Plus Jakarta Sans"
        )
        st.plotly_chart(fig, use_container_width=True)

        # Tabbed View for Cards vs Table
        tab_cards, tab_table = st.tabs(["📇 Interactive Cards", "📊 Detailed Table View"])

        with tab_cards:
            for idx, row in result.iterrows():
                chance_str, chance_class = chance_level(row[column], rank)
                st.markdown(f"""
                <div class="college-card">
                    <div style="display: flex; justify-content: space-between; align-items: start;">
                        <div>
                            <span class="tag-district">📍 {row['District']}</span>
                            <span class="tag-branch">🎓 {row['Branch_Name']}</span>
                            <div class="college-title">{row['Institute_Name']} ({row['Institute_Code']})</div>
                            <div style="color: #9CA3AF; font-size: 0.88rem;">Location: {row['Place']}</div>
                        </div>
                        <div style="text-align: right;">
                            <div class="{chance_class}" style="font-size: 1.05rem;">{chance_str}</div>
                            <div style="color: #60A5FA; font-weight: 700; font-size: 1.2rem; margin-top: 4px;">
                                Cutoff: {int(row[column]):,}
                            </div>
                            <div style="color: #6B7280; font-size: 0.8rem;">(+{int(row['Difference']):,} ranks buffer)</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

        with tab_table:
            st.dataframe(
                result[[
                    "Institute_Code",
                    "Institute_Name",
                    "District",
                    "Place",
                    "Branch_Name",
                    column,
                    "Difference"
                ]].rename(columns={column: "Closing Rank"}),
                use_container_width=True,
                hide_index=True
            )

        csv = result.to_csv(index=False).encode("utf-8")
        st.download_button(
            "📥 Download Custom College Report",
            csv,
            "TG_EAPCET_Recommendations.csv",
            "text/csv"
        )

else:
    st.info("👈 Set your rank and target preferences in the side menu and click **🚀 Match Now** to view recommendations.")

# ---------------- FOOTER & CREATOR ----------------
st.markdown("""
<div class="footer-card">
    <div style="background: rgba(59, 130, 246, 0.2); color: #60A5FA; padding: 4px 14px; border-radius: 20px; display: inline-block; font-size: 0.8rem; font-weight: 700; margin-bottom: 10px;">
        ENGINEERED BY
    </div>
    <h2 style="margin: 0; color: #FFFFFF; font-weight: 800;">Shaik Mujahid</h2>
    <p style="color: #9CA3AF; font-size: 0.95rem; margin-top: 4px;">B.Tech CSE (Artificial Intelligence & Machine Learning)</p>
    <p style="color: #6B7280; font-size: 0.85rem; margin-bottom: 0;">Lords Institute of Engineering & Technology &bull; Hyderabad</p>
</div>
""", unsafe_allow_html=True)
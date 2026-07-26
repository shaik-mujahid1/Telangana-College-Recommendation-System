import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Telangana College Recommender Ultra",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session State for Option Entry Priority List
if "priority_list" not in st.session_state:
    st.session_state.priority_list = []

# ---------------- ADVANCED STYLING ----------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .stApp {
        background: #0B0F19;
        color: #F3F4F6;
    }

    .hero-box {
        background: linear-gradient(135deg, rgba(37, 99, 235, 0.25) 0%, rgba(124, 58, 237, 0.25) 100%);
        border: 1px solid rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(20px);
        border-radius: 24px;
        padding: 35px 30px;
        text-align: center;
        margin-bottom: 25px;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4);
    }

    .hero-badge {
        background: linear-gradient(90deg, #3B82F6, #8B5CF6);
        color: #FFFFFF;
        padding: 5px 14px;
        border-radius: 50px;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
        display: inline-block;
        margin-bottom: 10px;
    }

    .hero-title {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(180deg, #FFFFFF 0%, #9CA3AF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 8px;
    }

    /* College Cards */
    .college-card {
        background: linear-gradient(180deg, rgba(17, 24, 39, 0.8) 0%, rgba(11, 15, 25, 0.9) 100%);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 18px;
        padding: 20px;
        margin-bottom: 16px;
        transition: all 0.3s ease;
    }

    .college-card:hover {
        border-color: rgba(99, 102, 241, 0.4);
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.3);
    }

    .tag-district {
        background: rgba(59, 130, 246, 0.15);
        color: #60A5FA;
        border: 1px solid rgba(59, 130, 246, 0.3);
        padding: 3px 10px;
        border-radius: 8px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 6px;
    }

    .tag-epass {
        background: rgba(16, 185, 129, 0.15);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.3);
        padding: 3px 10px;
        border-radius: 8px;
        font-size: 0.75rem;
        font-weight: 600;
    }

    /* Footer */
    .footer-card {
        background: rgba(17, 24, 39, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 25px;
        text-align: center;
        margin-top: 40px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HERO HEADER ----------------
st.markdown("""
<div class="hero-box">
    <div class="hero-badge">⚡ TG EAPCET Web Counseling Suite</div>
    <div class="hero-title">Engineering Recommender Ultra</div>
    <div class="hero-subtitle">Option entry builder, side-by-side comparison matrix & scholarship eligibility engine</div>
</div>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    df = pd.read_csv(
        "TGEAPCET_2025_LASTRANKS_FirstPhase.csv",
        header=1
    )

    df.columns = (  
        df.columns
        .str.strip()
        .str.replace(" ", "_")
        .str.replace(r"_+", "_", regex=True)
    )

    df.rename(columns={
        "Inst_Code": "Institute_Code",
        "Co_Educatio_n": "Co_Education"
    }, inplace=True)

    district_map = {
        "HYD": "Hyderabad", "MDL": "Medchal-Malkajgiri", "RR": "Ranga Reddy",
        "KGM": "Khammam", "SRP": "Suryapet", "WGL": "Warangal", "MED": "Medak",
        "SRD": "Sangareddy", "KMR": "Kamareddy", "NZB": "Nizamabad", "KRM": "Karimnagar",
        "SDP": "Siddipet", "JTL": "Jagtial", "MHB": "Mahabubabad", "PDL": "Peddapalli",
        "SRC": "Rajanna Sircilla", "WNP": "Wanaparthy", "MBN": "Mahabubnagar",
        "HNK": "Hanamkonda", "NPT": "Nagarkurnool", "NLG": "Nalgonda", "YBG": "Yadadri Bhuvanagiri"
    }

    df["District"] = df["Dist_Code"].map(district_map)

    # Smart Regional Zone Mapping
    zone_map = {
        "HYD": "Central Hyderabad",
        "MDL": "Medchal-Malkajgiri Corridor",
        "RR": "Gachibowli / ORR South Belt",
        "SRD": "Patancheru / SRD Tech Belt",
        "HNK": "Warangal Hub",
        "WGL": "Warangal Hub"
    }
    df["Zone"] = df["Dist_Code"].map(lambda x: zone_map.get(x, "Regional Districts"))

    return df

df = load_data()

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.markdown("## 🎛️ Counseling Controls")

with st.sidebar:
    rank = st.number_input(
        "Enter Your TG EAPCET Rank",
        min_value=1,
        value=12000,
        step=500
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
        "Primary Choice Branch",
        sorted(df["Branch_Name"].dropna().unique())
    )

    zone_choice = st.selectbox(
        "Regional Hub Zone",
        ["All Zones"] + sorted(df["Zone"].dropna().unique())
    )

    st.markdown("<br>", unsafe_allow_html=True)
    search_clicked = st.button("🔍 Find & Build Options", use_container_width=True, type="primary")

# ---------------- MAIN CONTENT TABS ----------------
main_tab1, main_tab2, main_tab3 = st.tabs([
    "🎯 Recommender & Options Builder", 
    "⚔️ Side-by-Side Matrix", 
    "📑 Saved Counseling List"
])

# ---------------- TAB 1: RECOMMENDATIONS & OPTIONS ----------------
with main_tab1:
    if search_clicked:
        column = f"{category}_{gender}"

        if column not in df.columns:
            st.error("Category combination unavailable.")
            st.stop()

        result = df[df["Branch_Name"] == branch].copy()

        if zone_choice != "All Zones":
            result = result[result["Zone"] == zone_choice]

        result = result[
            (result[column] >= rank) &
            (result[column] <= rank + 3500)
        ].copy()

        if result.empty:
            st.warning("No colleges found within margin. Try broadening Regional Hub Zone or Branch.")
        else:
            result = result.sort_values(column)
            result["Difference"] = result[column] - rank

            st.success(f"🎉 **{len(result)} Eligible Options Found**")

            # EPASS Reimbursement Calculator
            st.markdown("### 💳 Fee & Scholarship (ePASS) Status")
            if rank <= 10000 or category in ["SC", "ST"]:
                st.info("🎉 **Full Tuition Fee Reimbursement Eligible** (Rank ≤ 10,000 or SC/ST Category).")
            else:
                st.warning("ℹ️ **Partial Reimbursement Eligible** (Standard ePASS ₹35,000 grant applicable for BC/EWS/OC).")

            st.markdown("---")

            # College Render Cards with Priority List Add Button
            for idx, row in result.iterrows():
                college_id = f"{row['Institute_Code']} - {row['Branch_Name']}"
                
                col_info, col_act = st.columns([4, 1])
                with col_info:
                    st.markdown(f"""
                    <div class="college-card">
                        <span class="tag-district">📍 {row['District']} ({row['Zone']})</span>
                        <span class="tag-epass">💰 ePASS Valid</span>
                        <h4 style="margin: 8px 0 2px 0; color: white;">{row['Institute_Name']} ({row['Institute_Code']})</h4>
                        <p style="color: #9CA3AF; margin: 0; font-size: 0.85rem;">Branch: <b>{row['Branch_Name']}</b> | Location: {row['Place']}</p>
                        <p style="color: #60A5FA; margin-top: 6px; font-weight: 700;">Closing Rank: {int(row[column]):,} (+{int(row['Difference']):,} buffer)</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col_act:
                    st.markdown("<br>", unsafe_allow_html=True)
                    if st.button(f"➕ Add Option", key=f"btn_{college_id}"):
                        if college_id not in st.session_state.priority_list:
                            st.session_state.priority_list.append(college_id)
                            st.toast(f"Added {college_id} to Web Option Entry List!", icon="✅")

    else:
        st.info("👈 Select rank and preferences in the sidebar and click **Find & Build Options**.")

# ---------------- TAB 2: SIDE-BY-SIDE MATRIX ----------------
with main_tab2:
    st.markdown("### ⚔️ Compare Colleges Side-by-Side")
    col_a, col_b = st.columns(2)

    all_colleges = sorted(df["Institute_Name"].unique())
    with col_a:
        choice_1 = st.selectbox("Select First College", all_colleges, index=0)
    with col_b:
        choice_2 = st.selectbox("Select Second College", all_colleges, index=min(1, len(all_colleges)-1))

    if choice_1 and choice_2:
        df1 = df[df["Institute_Name"] == choice_1].iloc[0]
        df2 = df[df["Institute_Name"] == choice_2].iloc[0]

        comp_data = {
            "Attribute": ["Code", "District", "Place", "Co-Education", "Zone Hub"],
            f"🏛️ {choice_1}": [df1["Institute_Code"], df1["District"], df1["Place"], df1["Co_Education"], df1["Zone"]],
            f"🏛️ {choice_2}": [df2["Institute_Code"], df2["District"], df2["Place"], df2["Co_Education"], df2["Zone"]]
        }
        st.table(pd.DataFrame(comp_data))

# ---------------- TAB 3: SAVED OPTION ENTRY LIST ----------------
with main_tab3:
    st.markdown("### 📜 Your Web Counseling Priority Options List")
    
    if st.session_state.priority_list:
        priority_df = pd.DataFrame({
            "Priority Order": range(1, len(st.session_state.priority_list) + 1),
            "College Option Code": st.session_state.priority_list
        })
        
        st.dataframe(priority_df, use_container_width=True, hide_index=True)

        col_dl, col_clr = st.columns(2)
        with col_dl:
            csv_data = priority_df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "📥 Export Web Counseling Priority CSV",
                csv_data,
                "TG_EAPCET_Web_Options_Priority.csv",
                "text/csv"
            )
        with col_clr:
            if st.button("🗑️ Clear Options List"):
                st.session_state.priority_list = []
                st.rerun()
    else:
        st.warning("Your Option Entry List is currently empty. Click '➕ Add Option' on recommended colleges in Tab 1 to build your preference sheet.")

# ---------------- FOOTER & CREATOR ----------------
st.markdown("""
<div class="footer-card">
    <div style="background: rgba(59, 130, 246, 0.2); color: #60A5FA; padding: 4px 14px; border-radius: 20px; display: inline-block; font-size: 0.8rem; font-weight: 700; margin-bottom: 8px;">
        LEAD DEVELOPER
    </div>
    <h2 style="margin: 0; color: #FFFFFF; font-weight: 800;">Shaik Mujahid</h2>
    <p style="color: #9CA3AF; font-size: 0.95rem; margin-top: 4px;">B.Tech CSE (Artificial Intelligence & Machine Learning)</p>
    <p style="color: #6B7280; font-size: 0.85rem; margin-bottom: 0;">Lords Institute of Engineering & Technology &bull; Hyderabad</p>
</div>
""", unsafe_allow_html=True)
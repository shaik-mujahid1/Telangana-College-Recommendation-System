import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Telangana College Recommendation System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Telangana College Recommendation System")
st.write("Based on TG EAPCET 2025 First Phase Last Rank Data")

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

# ---------------- USER INPUT ----------------

st.header("Enter Your Details")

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


if st.button("🔍 Get Recommendations"):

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
st.markdown(
    """
    ### 🎓 Telangana College Recommendation System

    Developed using **Python, Pandas and Streamlit**
    """
)
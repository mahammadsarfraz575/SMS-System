import streamlit as st
import pandas as pd

# ==============================
# CONFIG (SOFTWARE LOOK)
# ==============================
st.set_page_config(
    page_title="School MIS System",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🎓 SMS")

# ==============================
# UPLOAD
# ==============================
uploaded_file = st.file_uploader("📂 Upload Student Excel File", type=["xlsx"])

if uploaded_file is None:
    st.info("Upload file to continue system")
    st.stop()

# ==============================
# LOAD DATA
# ==============================
df = pd.read_excel(uploaded_file)
df.columns = df.columns.str.strip()

# Clean missing values
for col in ["Ethnicity", "Nationality", "Year Group", "Reg Group", "Gender"]:
    df[col] = df[col].fillna("Unknown")

# ==============================
# SIDEBAR MENU (SOFTWARE STYLE)
# ==============================
menu = st.sidebar.radio(
    "📌 System Menu",
    [
        "📊 Dashboard",
        "👨‍🎓 Students",
        "🏫 Classes",
        "🌍 Diversity",
        "📈 Analytics Hub",
        "📄 Data Explorer"
    ]
)

# ==============================
# GLOBAL FILTERS
# ==============================
st.sidebar.header("🔎 Filters")

year_filter = st.sidebar.multiselect("Year Group", df["Year Group"].unique(), df["Year Group"].unique())
reg_filter = st.sidebar.multiselect("Reg Group", df["Reg Group"].unique(), df["Reg Group"].unique())
gender_filter = st.sidebar.multiselect("Gender", df["Gender"].unique(), df["Gender"].unique())

filtered_df = df[
    (df["Year Group"].isin(year_filter)) &
    (df["Reg Group"].isin(reg_filter)) &
    (df["Gender"].isin(gender_filter))
]

# ==========================================================
# 📊 DASHBOARD (EXECUTIVE VIEW)
# ==========================================================
if menu == "📊 Dashboard":

    st.subheader("📊 Executive Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Students", len(filtered_df))
    col2.metric("Classes", filtered_df["Reg Group"].nunique())
    col3.metric("Ethnicity Groups", filtered_df["Ethnicity"].nunique())
    col4.metric("Nationality Types", filtered_df["Nationality"].nunique())

    st.divider()

    st.subheader("📘 Year Group Trend")
    st.bar_chart(filtered_df["Year Group"].value_counts())

# ==========================================================
# 👨‍🎓 STUDENTS PAGE (DETAILED VIEW)
# ==========================================================
elif menu == "👨‍🎓 Students":

    st.subheader("👨‍🎓 Student Records")

    search = st.text_input("🔍 Search Student (Name / ID)")

    if search:
        result = filtered_df[
            filtered_df.astype(str).apply(lambda row: search.lower() in row.to_string().lower(), axis=1)
        ]
        st.dataframe(result)
    else:
        st.dataframe(filtered_df)

# ==========================================================
# 🏫 CLASSES PAGE (FULL CLASS ANALYSIS)
# ==========================================================
elif menu == "🏫 Classes":

    st.subheader("🏫 Class Performance Overview")

    tab1, tab2 = st.tabs(["Class Count", "Class Matrix"])

    with tab1:
        class_summary = filtered_df["Reg Group"].value_counts().reset_index()
        class_summary.columns = ["Class", "Students"]
        st.bar_chart(class_summary.set_index("Class"))

    with tab2:
        st.dataframe(pd.crosstab(filtered_df["Reg Group"], filtered_df["Gender"]))

# ==========================================================
# 🌍 DIVERSITY PAGE (ETHNICITY + NATIONALITY)
# ==========================================================
elif menu == "🌍 Diversity":

    tab1, tab2 = st.tabs(["Ethnicity", "Nationality"])

    with tab1:
        st.subheader("🌍 Ethnicity Breakdown")
        eth = filtered_df["Ethnicity"].value_counts()
        st.bar_chart(eth)
        st.dataframe(eth)

    with tab2:
        st.subheader("🇦🇪 Nationality Breakdown")
        nat = filtered_df["Nationality"].value_counts()
        st.bar_chart(nat)
        st.dataframe(nat)

# ==========================================================
# 📈 ANALYTICS HUB (ALL INSIGHTS IN ONE PLACE)
# ==========================================================
elif menu == "📈 Analytics Hub":

    st.subheader("📈 Advanced Analytics")

    tab1, tab2, tab3 = st.tabs(["Year Analysis", "Gender Matrix", "Cross Analysis"])

    with tab1:
        st.bar_chart(filtered_df["Year Group"].value_counts())

    with tab2:
        gender = filtered_df.groupby(["Year Group", "Gender"]).size().unstack().fillna(0)
        st.bar_chart(gender)

    with tab3:
        st.write("Year vs Ethnicity")
        st.dataframe(pd.crosstab(filtered_df["Year Group"], filtered_df["Ethnicity"]))

        st.write("Nationality vs Gender")
        st.dataframe(pd.crosstab(filtered_df["Nationality"], filtered_df["Gender"]))

# ==========================================================
# 📄 DATA EXPLORER
# ==========================================================
elif menu == "📄 Data Explorer":

    st.subheader("📄 Raw Data Explorer")

    st.dataframe(filtered_df)

# ==============================
# FOOTER
# ==============================
st.success("By Mahammad Sarfraz")
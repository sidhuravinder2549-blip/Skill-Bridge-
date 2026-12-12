import streamlit as st

st.set_page_config(
    page_title="Dashboard | SkillBridge",
    page_icon="📊",
    layout="wide"
)

# Get profile information

name = st.session_state.get("name", "Student")
career = st.session_state.get("career", "Not selected")
skills = st.session_state.get("skills", [])


# ---------------- CSS ----------------

st.markdown("""
<style>

.card {
    background-color: #ffffff;
    padding: 25px;
    border-radius: 18px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.15);
    text-align: center;
    border: 1px solid #dbe3f0;
}

.card-title {
    color: #172554 !important;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 10px;
}

.big-number {
    font-size: 38px;
    font-weight: 900;
    color: #155eef !important;
}

</style>
""",unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.title(f"👋 Welcome, {name}!")

st.write(
    f"Your target career: **{career}**"
)

st.write("")


# ---------------- SCORE ----------------

# Temporary score
# Later we will replace this with real AI calculation.

skill_score = min(40 + len(skills) * 5, 95)


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        f"""
        <div class="card">
            <div style="color:#111827; font-size:18px; font-weight:800;">
                🎯 SkillBridge Score
            </div>
            <div style="color:#155eef; font-size:42px; font-weight:900; margin-top:10px;">
                {skill_score}/100
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class="card">
            <div style="color:#111827; font-size:18px; font-weight:800;">
                💻 Skills
            </div>
            <div style="color:#155eef; font-size:42px; font-weight:900; margin-top:10px;">
                {len(skills)}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
        <div class="card">
            <div style="color:#111827; font-size:18px; font-weight:800;">
                💼 Internship Matches
            </div>
            <div style="color:#155eef; font-size:42px; font-weight:900; margin-top:10px;">
                8
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col4:
    st.markdown(
        """
        <div class="card">
            <div style="color:#111827; font-size:18px; font-weight:800;">
                🚀 Projects
            </div>
            <div style="color:#155eef; font-size:42px; font-weight:900; margin-top:10px;">
                2
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


st.write("")
st.write("")


# ---------------- SKILLS ----------------

st.header("💻 Your Current Skills")

if skills:

    cols = st.columns(4)

    for i, skill in enumerate(skills):

        with cols[i % 4]:
            st.success(f"✓ {skill}")

else:
    st.info("No skills added yet.")


# ---------------- NEXT STEP ----------------

st.header("🧠 What should you do next?")

st.info(
    f"""
    Your selected career is **{career}**.

    SkillBridge will compare your current skills with the skills
    required for this career and identify your skill gaps.

    🚀 Next feature: **AI Skill Gap Analysis**
    """
)
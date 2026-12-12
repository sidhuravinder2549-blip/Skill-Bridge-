import streamlit as st

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="SkillBridge",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

.hero {
    padding: 80px 50px;
    border-radius: 25px;
    background: linear-gradient(135deg, #101936, #273b91);
    color: white;
    margin-bottom: 40px;
}

.hero h1 {
    font-size: 55px;
    font-weight: 800;
}

.hero h1 span {
    color: #7c6cff;
}

.hero p {
    font-size: 20px;
    color: #dce2ff;
}

.feature-card {
    background: white;
    padding: 25px;
    border-radius: 18px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    min-height: 180px;
}

.feature-card h3 {
    color: #172554;
}

.feature-card p {
    color: #64748b;
}

</style>
""", unsafe_allow_html=True)


# ---------------- NAVBAR ----------------

col1, col2, col3, col4, col5, col6 = st.columns(
    [2.5, 1, 1, 1, 1, 1]
)

with col1:
    st.markdown("## 🎓 SkillBridge")

with col2:
    st.write("Home")

with col3:
    st.write("Features")

with col4:
    st.write("Students")

with col5:
    st.write("Recruiters")

with col6:
    st.button("Login")


# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero">

<h1>
Bridge Your Skills<br>
to a <span>Brighter Future</span>
</h1>

<p>
An AI-powered platform that helps students analyze their skills,
find skill gaps, build personalized learning roadmaps,
and discover the right internships.
</p>

</div>
""", unsafe_allow_html=True)


# ---------------- BUTTONS ----------------

col1, col2, col3 = st.columns([1, 1, 4])

with col1:
    if st.button("🚀 Get Started"):
        st.success("Welcome to SkillBridge!")

with col2:
    if st.button("📚 Learn More"):
        st.info("SkillBridge connects student skills with industry opportunities.")


# ---------------- FEATURES ----------------

st.markdown("## ✨ What SkillBridge Offers")

st.write("")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">

    <h3>🧠 AI Skill Analysis</h3>

    <p>
    Analyze your current skills and discover exactly
    what skills you need to improve for your target career.
    </p>

    </div>
    """, unsafe_allow_html=True)


with col2:
    st.markdown("""
    <div class="feature-card">

    <h3>🗺️ Personalized Roadmap</h3>

    <p>
    Get a step-by-step learning roadmap based on
    your career goal and current skill level.
    </p>

    </div>
    """, unsafe_allow_html=True)


with col3:
    st.markdown("""
    <div class="feature-card">

    <h3>💼 Internship Matching</h3>

    <p>
    Find internships that match your skills and
    receive an AI-generated compatibility score.
    </p>

    </div>
    """, unsafe_allow_html=True)


# ---------------- HOW IT WORKS ----------------

st.markdown("## 🔥 How SkillBridge Works")

col1, col2, col3, col4 = st.columns(4)

steps = [
    ("01", "Create Profile", "Tell us about your education and skills."),
    ("02", "AI Analysis", "AI analyzes your skills and career goal."),
    ("03", "Build Skills", "Follow your personalized roadmap."),
    ("04", "Get Internship", "Find internships matching your profile.")
]

for column, step in zip ([col1, col2, col3, col4], steps):

    with column:
        st.markdown(f"""
        <div class="feature-card">

        <h2>{step[0]}</h2>

        <h3>{step[1]}</h3>

        <p>{step[2]}</p>

        </div>
        """, unsafe_allow_html=True)


# ---------------- FOOTER ----------------

st.write("")
st.markdown("---")

st.markdown(
    "<center>🎓 SkillBridge © 2026 | Bridge Your Skills to a Brighter Future</center>",
    unsafe_allow_html=True
)

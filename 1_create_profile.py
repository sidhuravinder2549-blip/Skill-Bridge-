import streamlit as st

st.set_page_config(
    page_title="Create Profile | SkillBridge",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CSS ----------------

st.markdown("""
<style>

.profile-box {
    background: white;
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.08);
    margin-top: 20px;
}

.title {
    font-size: 40px;
    font-weight: 800;
    color: #172554;
}

.subtitle {
    color: #64748b;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    '<div class="title">🎓 Create Your SkillBridge Profile</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Tell us about yourself so SkillBridge can build your personalized career path.</div>',
    unsafe_allow_html=True
)

st.write("")


# ---------------- PROFILE FORM ----------------

st.markdown('<div class="profile-box">', unsafe_allow_html=True)

st.subheader("👤 Basic Information")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Full Name", placeholder="Enter your name")

with col2:
    college = st.text_input("College / University", placeholder="Enter your college")


col1, col2 = st.columns(2)

with col1:
    degree = st.selectbox(
        "Degree",
        [
            "B.Tech",
            "BCA",
            "B.Sc",
            "MCA",
            "M.Tech",
            "Other"
        ]
    )

with col2:
    year = st.selectbox(
        "Current Year",
        [
            "1st Year",
            "2nd Year",
            "3rd Year",
            "4th Year",
            "Postgraduate"
        ]
    )


st.subheader("🎯 Career Goal")

career = st.selectbox(
    "What career do you want to pursue?",
    [
        "Machine Learning Engineer",
        "Data Scientist",
        "Data Analyst",
        "Software Developer",
        "Web Developer",
        "App Developer",
        "Cybersecurity Analyst",
        "Cloud Engineer",
        "Other"
    ]
)


st.subheader("💻 Your Current Skills")

skills = st.multiselect(
    "Select the skills you already know",
    [
        "Python",
        "C",
        "C++",
        "Java",
        "JavaScript",
        "HTML/CSS",
        "SQL",
        "Git/GitHub",
        "Data Structures",
        "Machine Learning",
        "Deep Learning",
        "Data Analysis",
        "React",
        "Node.js",
        "Communication"
    ]
)


st.subheader("🚀 Projects & Experience")

projects = st.text_area(
    "Tell us about your projects",
    placeholder="Example: Built a car price prediction project using Python and Machine Learning."
)


st.write("")

# ---------------- SUBMIT ----------------

if st.button("🚀 Analyze My Profile", use_container_width=True):

    if name == "":
        st.warning("Please enter your name.")

    elif len(skills) == 0:
        st.warning("Please select at least one skill.")

    else:

        # Save information temporarily
        st.session_state["name"] = name
        st.session_state["college"] = college
        st.session_state["degree"] = degree
        st.session_state["year"] = year
        st.session_state["career"] = career
        st.session_state["skills"] = skills
        st.session_state["projects"] = projects

        st.success("Profile created successfully! 🎉")

        st.switch_page("pages/2_Dashboard.py")


st.markdown("</div>", unsafe_allow_html=True)
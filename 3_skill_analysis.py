import streamlit as st

# ============================================================
# PAGE SETTINGS
# ============================================================

st.set_page_config(
    page_title="Skill Analysis | SkillBridge",
    page_icon="🧠",
    layout="wide"
)

# ============================================================
# STUDENT DATA
# ============================================================

name = st.session_state.get("name", "Student")
career = st.session_state.get("career", "Machine Learning Engineer")
user_skills = st.session_state.get("skills", [])

# ============================================================
# CAREER SKILL REQUIREMENTS
# ============================================================

career_requirements = {
    "Web Developer": [
        "HTML/CSS",
        "JavaScript",
        "Git/GitHub",
        "React",
        "SQL",
        "APIs"
    ],

    "App Developer": [
        "Java",
        "Kotlin",
        "Flutter",
        "APIs",
        "SQL",
        "Git/GitHub"
    ],

    "Machine Learning Engineer": [
        "Python",
        "SQL",
        "Statistics",
        "Machine Learning",
        "Deep Learning",
        "Git/GitHub"
    ],

    "Data Scientist": [
        "Python",
        "SQL",
        "Statistics",
        "Data Analysis",
        "Machine Learning",
        "Data Visualization"
    ],

    "Data Analyst": [
        "Python",
        "SQL",
        "Statistics",
        "Data Analysis",
        "Data Visualization",
        "Excel"
    ],

    "Software Developer": [
        "Python",
        "Java",
        "C++",
        "Data Structures",
        "Git/GitHub",
        "SQL"
    ],

    "Cybersecurity Analyst": [
        "Networking",
        "Linux",
        "Python",
        "Cybersecurity",
        "Cryptography",
        "Git/GitHub"
    ],

    "Cloud Engineer": [
        "Linux",
        "Networking",
        "Python",
        "AWS",
        "Docker",
        "Git/GitHub"
    ]
}

required_skills = career_requirements.get(
    career,
    career_requirements["Machine Learning Engineer"]
)

# ============================================================
# SKILL COMPARISON
# ============================================================

user_skills_lower = [
    skill.lower().strip()
    for skill in user_skills
]

matched_skills = []
missing_skills = []

for skill in required_skills:

    if skill.lower() in user_skills_lower:
        matched_skills.append(skill)
    else:
        missing_skills.append(skill)

# ============================================================
# SCORE
# ============================================================

if required_skills:
    score = int(
        (len(matched_skills) / len(required_skills)) * 100
    )
else:
    score = 0

# ============================================================
# CSS
# ============================================================

st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
}

.main-title {
    color: #111827;
    font-size: 42px;
    font-weight: 900;
}

.subtitle {
    color: #374151;
    font-size: 18px;
    margin-bottom: 25px;
}

.card {
    background-color: #ffffff;
    padding: 28px;
    border-radius: 20px;
    border: 1px solid #d6deea;
    box-shadow: 0px 5px 18px rgba(0,0,0,0.12);
    margin-bottom: 20px;
}

.card-title {
    color: #111827;
    font-size: 24px;
    font-weight: 800;
    margin-bottom: 15px;
}

.score {
    color: #155eef;
    font-size: 58px;
    font-weight: 900;
    text-align: center;
}

.score-text {
    color: #374151;
    font-size: 16px;
    font-weight: 600;
    text-align: center;
}

.progress-bg {
    background-color: #e5e7eb;
    height: 18px;
    border-radius: 20px;
    margin-top: 15px;
}

.progress-fill {
    background-color: #2563eb;
    height: 18px;
    border-radius: 20px;
}

.good {
    background-color: #dcfce7;
    color: #166534;
    padding: 14px;
    border-radius: 12px;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 10px;
}

.bad {
    background-color: #fee2e2;
    color: #991b1b;
    padding: 14px;
    border-radius: 12px;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 10px;
}

.recommendation {
    background-color: #ffffff;
    padding: 22px;
    border-radius: 16px;
    border-left: 6px solid #2563eb;
    box-shadow: 0px 4px 14px rgba(0,0,0,0.10);
    margin-bottom: 15px;
}

.rec-title {
    color: #155eef;
    font-size: 19px;
    font-weight: 800;
}

.rec-text {
    color: #374151;
    font-size: 16px;
    margin-top: 8px;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🧠 AI Skill Gap Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="subtitle">Hello <b>{name}</b>! We are analyzing your skills for the career of <b>{career}</b>.</div>',
    unsafe_allow_html=True
)

# ============================================================
# SCORE + SUMMARY
# ============================================================

col1, col2 = st.columns([1, 2])

with col1:

    progress_width = max(score, 1)

    st.markdown(
        f"""
<div class="card">
<div class="card-title">🎯 Career Readiness</div>

<div class="score">{score}/100</div>

<div class="score-text">
{len(matched_skills)} of {len(required_skills)}
required skills matched
</div>

<div class="progress-bg">
<div class="progress-fill" style="width:{progress_width}%;"></div>
</div>

</div>
""",
        unsafe_allow_html=True
    )

with col2:

    st.markdown(
        """
<div class="card">
<div class="card-title">📊 Skill Gap Summary</div>
""",
        unsafe_allow_html=True
    )

    if score >= 80:
        st.success(
            "Excellent! You are very close to being internship-ready."
        )

    elif score >= 50:
        st.warning(
            "Good progress! You have some important skills to develop."
        )

    else:
        st.error(
            "You have several important skill gaps. Follow the recommended roadmap."
        )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

# ============================================================
# REQUIRED SKILLS
# ============================================================

st.markdown(
    '<div class="card-title">🎯 Skills Required for Your Career</div>',
    unsafe_allow_html=True
)

skill_columns = st.columns(3)

for i, skill in enumerate(required_skills):

    with skill_columns[i % 3]:

        if skill in matched_skills:
            st.success(f"✓ {skill}")
        else:
            st.error(f"✕ {skill}")

# ============================================================
# CURRENT SKILLS
# ============================================================

st.write("")

st.markdown(
    '<div class="card-title">✅ Skills You Already Have</div>',
    unsafe_allow_html=True
)

if matched_skills:

    columns = st.columns(3)

    for i, skill in enumerate(matched_skills):

        with columns[i % 3]:

            st.markdown(
                f"""
<div class="good">
✓ {skill}
</div>
""",
                unsafe_allow_html=True
            )

else:

    st.info(
        "You currently don't have any of the required skills."
    )

# ============================================================
# MISSING SKILLS
# ============================================================

st.write("")

st.markdown(
    '<div class="card-title">❌ Skills You Need to Develop</div>',
    unsafe_allow_html=True
)

if missing_skills:

    columns = st.columns(3)

    for i, skill in enumerate(missing_skills):

        with columns[i % 3]:

            st.markdown(
                f"""
<div class="bad">
✕ {skill}
</div>
""",
                unsafe_allow_html=True
            )

else:

    st.success(
        "🎉 Amazing! You already have all the required skills."
    )

# ============================================================
# RECOMMENDATIONS
# ============================================================

st.write("")

st.markdown(
    '<div class="card-title">🤖 AI Recommendations</div>',
    unsafe_allow_html=True
)

recommendations = {

    "HTML/CSS":
        "Learn responsive design, Flexbox and CSS Grid. Build two responsive websites.",

    "JavaScript":
        "Learn ES6, DOM manipulation, events and asynchronous JavaScript.",

    "React":
        "Learn components, props, state, hooks and API integration.",

    "Git/GitHub":
        "Learn Git commands, branches and GitHub. Upload your projects.",

    "SQL":
        "Practice SELECT, WHERE, JOIN, GROUP BY, subqueries and database design.",

    "APIs":
        "Learn REST APIs, HTTP methods and JSON. Build an API-based project.",

    "Python":
        "Strengthen Python fundamentals and build practical projects.",

    "Statistics":
        "Study probability, descriptive statistics, distributions and data interpretation.",

    "Machine Learning":
        "Learn supervised and unsupervised learning and build practical ML projects.",

    "Deep Learning":
        "Learn neural networks, backpropagation and basic deep-learning architectures.",

    "Data Analysis":
        "Practice Pandas, NumPy, data cleaning and exploratory data analysis.",

    "Data Visualization":
        "Learn Matplotlib and Plotly and create interactive dashboards.",

    "Java":
        "Strengthen Java OOP concepts and build a small application.",

    "Kotlin":
        "Learn Kotlin fundamentals and Android development basics.",

    "Flutter":
        "Learn Dart and Flutter widgets, navigation and state management.",

    "Excel":
        "Practice formulas, lookup functions, pivot tables and data cleaning.",

    "Data Structures":
        "Practice arrays, linked lists, stacks, queues, trees and algorithms.",

    "C++":
        "Strengthen C++ OOP, STL and problem-solving skills.",

    "Linux":
        "Learn Linux commands, permissions, processes and shell scripting.",

    "Networking":
        "Study TCP/IP, DNS, HTTP, routing and networking fundamentals.",

    "Cybersecurity":
        "Learn cybersecurity fundamentals, vulnerabilities and defensive practices.",

    "Cryptography":
        "Learn encryption, hashing and digital signatures.",

    "AWS":
        "Learn AWS fundamentals and deploy a simple application.",

    "Docker":
        "Learn containers, Dockerfiles, images and deployment."
}

for skill in missing_skills:

    recommendation = recommendations.get(
        skill,
        f"Learn {skill} and build a practical project using it."
    )

    st.markdown(
        f"""
<div class="recommendation">
<div class="rec-title">🎯 {skill}</div>
<div class="rec-text">{recommendation}</div>
</div>
""",
        unsafe_allow_html=True
    )

# ============================================================
# NEXT STEP
# ============================================================

st.markdown(
    """
<div class="card">

<div class="card-title">
🚀 Your Next Step
</div>

<div style="color:#374151;font-size:17px;">
Follow your personalized learning roadmap to close these
skill gaps. As you complete skills and projects, your
Career Readiness Score will increase.
</div>

</div>
""",
    unsafe_allow_html=True
)
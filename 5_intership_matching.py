import streamlit as st

# ============================================================
# PAGE SETTINGS
# ============================================================

st.set_page_config(
    page_title="Internship Matching | SkillBridge",
    page_icon="💼",
    layout="wide"
)

# ============================================================
# STUDENT DATA
# ============================================================

name = st.session_state.get("name", "Student")

career = st.session_state.get(
    "career",
    "Machine Learning Engineer"
)

user_skills = st.session_state.get(
    "skills",
    []
)

if not isinstance(user_skills, list):
    user_skills = []


# ============================================================
# INTERNSHIP DATABASE
# ============================================================

internships = [

    {
        "company": "TechNova Solutions",
        "role": "Machine Learning Intern",
        "location": "Remote",
        "duration": "3 Months",
        "stipend": "₹15,000/month",
        "skills": [
            "Python",
            "Machine Learning",
            "Statistics",
            "SQL"
        ],
        "description":
            "Work on machine learning models and real-world data."
    },

    {
        "company": "DataSphere Analytics",
        "role": "Data Science Intern",
        "location": "Bangalore",
        "duration": "6 Months",
        "stipend": "₹20,000/month",
        "skills": [
            "Python",
            "SQL",
            "Statistics",
            "Machine Learning"
        ],
        "description":
            "Analyze datasets and develop predictive models."
    },

    {
        "company": "WebCraft Technologies",
        "role": "Web Development Intern",
        "location": "Remote",
        "duration": "3 Months",
        "stipend": "₹12,000/month",
        "skills": [
            "HTML/CSS",
            "JavaScript",
            "React",
            "Git/GitHub"
        ],
        "description":
            "Build responsive websites and web applications."
    },

    {
        "company": "AppWorks India",
        "role": "Android Development Intern",
        "location": "Delhi",
        "duration": "4 Months",
        "stipend": "₹15,000/month",
        "skills": [
            "Java",
            "Kotlin",
            "APIs",
            "SQL"
        ],
        "description":
            "Develop and test Android applications."
    },

    {
        "company": "CyberShield Labs",
        "role": "Cybersecurity Intern",
        "location": "Pune",
        "duration": "6 Months",
        "stipend": "₹18,000/month",
        "skills": [
            "Linux",
            "Networking",
            "Python",
            "Cybersecurity",
            "Cryptography"
        ],
        "description":
            "Assist with security analysis and defensive cybersecurity."
    },

    {
        "company": "CloudEdge Technologies",
        "role": "Cloud Engineering Intern",
        "location": "Hyderabad",
        "duration": "6 Months",
        "stipend": "₹20,000/month",
        "skills": [
            "Linux",
            "Networking",
            "AWS",
            "Docker",
            "Git/GitHub"
        ],
        "description":
            "Work with cloud infrastructure and deployment systems."
    },

    {
        "company": "CodeCore Systems",
        "role": "Software Development Intern",
        "location": "Chandigarh",
        "duration": "3 Months",
        "stipend": "₹14,000/month",
        "skills": [
            "Python",
            "C++",
            "Data Structures",
            "SQL",
            "Git/GitHub"
        ],
        "description":
            "Develop software features and solve programming problems."
    },

    {
        "company": "AI Vision Labs",
        "role": "Deep Learning Intern",
        "location": "Remote",
        "duration": "6 Months",
        "stipend": "₹22,000/month",
        "skills": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "Statistics"
        ],
        "description":
            "Build computer vision and deep learning solutions."
    }
]


# ============================================================
# CALCULATE MATCH
# ============================================================

def calculate_match(student_skills, required_skills):

    student_lower = [
        skill.lower().strip()
        for skill in student_skills
    ]

    matched = []

    for skill in required_skills:

        if skill.lower().strip() in student_lower:
            matched.append(skill)

    if len(required_skills) > 0:

        score = int(
            len(matched) /
            len(required_skills) *
            100
        )

    else:

        score = 0

    missing = [
        skill
        for skill in required_skills
        if skill not in matched
    ]

    return score, matched, missing


# ============================================================
# ADD MATCH INFORMATION
# ============================================================

for internship in internships:

    score, matched, missing = calculate_match(
        user_skills,
        internship["skills"]
    )

    internship["match"] = score
    internship["matched"] = matched
    internship["missing"] = missing


# ============================================================
# SORT BY MATCH SCORE
# ============================================================

internships = sorted(
    internships,
    key=lambda x: x["match"],
    reverse=True
)


# ============================================================
# HEADER
# ============================================================

st.title("💼 Internship Matching")

st.write(
    f"Hi **{name}**! SkillBridge found internships "
    f"based on your skills and career goal."
)

st.info(
    f"🎯 Target Career: **{career}**"
)

st.divider()


# ============================================================
# FILTERS
# ============================================================

st.header("🔎 Find Your Internship")

col1, col2, col3 = st.columns(3)

with col1:

    selected_location = st.selectbox(
        "📍 Location",
        [
            "All",
            "Remote",
            "Bangalore",
            "Delhi",
            "Pune",
            "Hyderabad",
            "Chandigarh"
        ]
    )


with col2:

    minimum_match = st.slider(
        "🎯 Minimum Match %",
        min_value=0,
        max_value=100,
        value=0,
        step=10
    )


with col3:

    sort_option = st.selectbox(
        "📊 Sort By",
        [
            "Best Match",
            "Highest Stipend"
        ]
    )


# ============================================================
# FILTER INTERNSHIPS
# ============================================================

filtered = []

for internship in internships:

    location_ok = (
        selected_location == "All"
        or internship["location"] == selected_location
    )

    match_ok = (
        internship["match"] >= minimum_match
    )

    if location_ok and match_ok:

        filtered.append(internship)


# ============================================================
# SORT
# ============================================================

if sort_option == "Best Match":

    filtered = sorted(
        filtered,
        key=lambda x: x["match"],
        reverse=True
    )


# ============================================================
# SUMMARY
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "💼 Internships Found",
        len(filtered)
    )

with col2:

    if filtered:

        st.metric(
            "🎯 Best Match",
            f"{filtered[0]['match']}%"
        )

    else:

        st.metric(
            "🎯 Best Match",
            "0%"
        )

with col3:

    st.metric(
        "👤 Your Skills",
        len(user_skills)
    )


st.divider()


# ============================================================
# INTERNSHIP CARDS
# ============================================================

st.header("✨ Recommended Internships")


if not filtered:

    st.warning(
        "No internships match your current filters. "
        "Try lowering the minimum match percentage."
    )


for internship in filtered:

    score = internship["match"]

    # --------------------------------------------------------
    # Match message
    # --------------------------------------------------------

    if score >= 80:

        match_message = "Excellent Match 🟢"

    elif score >= 60:

        match_message = "Good Match 🟡"

    elif score >= 40:

        match_message = "Partial Match 🟠"

    else:

        match_message = "Low Match 🔴"


    # --------------------------------------------------------
    # Card
    # --------------------------------------------------------

    with st.container(border=True):

        col1, col2 = st.columns([3, 1])

        with col1:

            st.subheader(
                internship["role"]
            )

            st.write(
                f"🏢 **{internship['company']}**"
            )

            st.write(
                f"📍 {internship['location']}   "
                f"⏱️ {internship['duration']}   "
                f"💰 {internship['stipend']}"
            )

            st.write(
                internship["description"]
            )

        with col2:

            st.metric(
                "🎯 Match",
                f"{score}%"
            )

            st.write(
                match_message
            )


        st.divider()


        # ----------------------------------------------------
        # MATCHED SKILLS
        # ----------------------------------------------------

        if internship["matched"]:

            st.write(
                "✅ **Your Matching Skills**"
            )

            matched_text = " • ".join(
                [
                    f"✓ {skill}"
                    for skill in internship["matched"]
                ]
            )

            st.success(
                matched_text
            )


        # ----------------------------------------------------
        # MISSING SKILLS
        # ----------------------------------------------------

        if internship["missing"]:

            st.write(
                "❌ **Skills You Need**"
            )

            missing_text = " • ".join(
                [
                    f"✕ {skill}"
                    for skill in internship["missing"]
                ]
            )

            st.error(
                missing_text
            )


        # ----------------------------------------------------
        # WHY MATCH
        # ----------------------------------------------------

        st.write("")

        if score >= 80:

            st.info(
                "💡 **Why you're a strong match:** "
                "Most of your current skills match the "
                "requirements of this internship."
            )

        elif score >= 60:

            st.info(
                "💡 **Why this internship is suitable:** "
                "You already have several relevant skills. "
                "Develop the missing skills to become a stronger candidate."
            )

        else:

            st.info(
                "💡 **How to improve your match:** "
                "Follow your SkillBridge learning roadmap "
                "to develop the missing skills."
            )


        # ----------------------------------------------------
        # APPLY BUTTON
        # ----------------------------------------------------

        st.link_button(
            "🚀 Apply / View Internship",
            "https://example.com"
        )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.success(
    "🤖 SkillBridge uses your skill profile to rank "
    "internships according to compatibility."
)

st.caption(
    "Demo internship data is being used for this prototype. "
    "Real internship APIs/database integration can be added later."
)
import streamlit as st

# ============================================================
# PAGE SETTINGS
# ============================================================

st.set_page_config(
    page_title="Learning Roadmap | SkillBridge",
    page_icon="🗺️",
    layout="wide"
)

# ============================================================
# STUDENT INFORMATION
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

# Make sure skills are stored as a list
if not isinstance(user_skills, list):
    user_skills = []


# ============================================================
# ROADMAP DATABASE
# ============================================================

roadmaps = {

    "Machine Learning Engineer": [
        {
            "skill": "Python",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build a Python data-processing project",
            "resources": "Python fundamentals, functions, OOP, NumPy and Pandas"
        },
        {
            "skill": "SQL",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Create and query a machine-learning dataset",
            "resources": "SELECT, WHERE, JOIN, GROUP BY and database design"
        },
        {
            "skill": "Statistics",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Analyze a real-world dataset statistically",
            "resources": "Probability, distributions, mean, variance and hypothesis testing"
        },
        {
            "skill": "Machine Learning",
            "duration": "4 weeks",
            "level": "Intermediate",
            "project": "Build a prediction model",
            "resources": "Regression, classification, clustering and model evaluation"
        },
        {
            "skill": "Deep Learning",
            "duration": "4 weeks",
            "level": "Intermediate",
            "project": "Build an image classification model",
            "resources": "Neural networks, CNNs and model training"
        },
        {
            "skill": "Git/GitHub",
            "duration": "1 week",
            "level": "Beginner → Intermediate",
            "project": "Create a professional ML GitHub portfolio",
            "resources": "Git commands, repositories, branches and GitHub"
        }
    ],

    "Web Developer": [
        {
            "skill": "HTML/CSS",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build a responsive portfolio website",
            "resources": "HTML, CSS, Flexbox and CSS Grid"
        },
        {
            "skill": "JavaScript",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build an interactive To-Do application",
            "resources": "JavaScript, DOM, events and APIs"
        },
        {
            "skill": "Git/GitHub",
            "duration": "1 week",
            "level": "Beginner",
            "project": "Upload your projects to GitHub",
            "resources": "Git commands, repositories and branches"
        },
        {
            "skill": "React",
            "duration": "3 weeks",
            "level": "Intermediate",
            "project": "Build a React dashboard",
            "resources": "Components, props, state and hooks"
        },
        {
            "skill": "SQL",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Create a student database",
            "resources": "Queries, joins and database design"
        },
        {
            "skill": "APIs",
            "duration": "2 weeks",
            "level": "Intermediate",
            "project": "Build a weather/API application",
            "resources": "REST APIs, HTTP and JSON"
        }
    ],

    "App Developer": [
        {
            "skill": "Java",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build a simple Java application",
            "resources": "Java fundamentals and OOP"
        },
        {
            "skill": "Kotlin",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build a basic Android application",
            "resources": "Kotlin and Android fundamentals"
        },
        {
            "skill": "Flutter",
            "duration": "4 weeks",
            "level": "Intermediate",
            "project": "Build a mobile shopping application",
            "resources": "Dart, widgets and navigation"
        },
        {
            "skill": "APIs",
            "duration": "2 weeks",
            "level": "Intermediate",
            "project": "Connect an app to a REST API",
            "resources": "REST, JSON and HTTP"
        },
        {
            "skill": "SQL",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Create an app database",
            "resources": "SQL queries and database design"
        },
        {
            "skill": "Git/GitHub",
            "duration": "1 week",
            "level": "Beginner",
            "project": "Upload your application project to GitHub",
            "resources": "Git and GitHub fundamentals"
        }
    ],

    "Data Scientist": [
        {
            "skill": "Python",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build a data analysis project",
            "resources": "Python, NumPy and Pandas"
        },
        {
            "skill": "SQL",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Analyze data using SQL",
            "resources": "Queries, joins and aggregation"
        },
        {
            "skill": "Statistics",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Perform statistical analysis",
            "resources": "Probability and statistics"
        },
        {
            "skill": "Data Analysis",
            "duration": "3 weeks",
            "level": "Intermediate",
            "project": "Perform exploratory data analysis",
            "resources": "Data cleaning, Pandas and EDA"
        },
        {
            "skill": "Machine Learning",
            "duration": "4 weeks",
            "level": "Intermediate",
            "project": "Build a machine-learning prediction model",
            "resources": "Regression, classification and evaluation"
        },
        {
            "skill": "Data Visualization",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build an interactive analytics dashboard",
            "resources": "Matplotlib and Plotly"
        }
    ],

    "Data Analyst": [
        {
            "skill": "Python",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Analyze a real-world dataset",
            "resources": "Python, NumPy and Pandas"
        },
        {
            "skill": "SQL",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build an SQL analytics project",
            "resources": "SELECT, JOIN and GROUP BY"
        },
        {
            "skill": "Statistics",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Perform statistical analysis",
            "resources": "Probability and descriptive statistics"
        },
        {
            "skill": "Data Analysis",
            "duration": "3 weeks",
            "level": "Intermediate",
            "project": "Clean and analyze a dataset",
            "resources": "Pandas and exploratory data analysis"
        },
        {
            "skill": "Data Visualization",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Create a data dashboard",
            "resources": "Charts, graphs and dashboards"
        },
        {
            "skill": "Excel",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build an Excel business report",
            "resources": "Formulas, pivot tables and lookups"
        }
    ],

    "Software Developer": [
        {
            "skill": "Python",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build a Python application",
            "resources": "Python fundamentals and OOP"
        },
        {
            "skill": "Java",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build an OOP-based application",
            "resources": "Java and object-oriented programming"
        },
        {
            "skill": "C++",
            "duration": "3 weeks",
            "level": "Intermediate",
            "project": "Build a C++ application",
            "resources": "C++, STL and OOP"
        },
        {
            "skill": "Data Structures",
            "duration": "4 weeks",
            "level": "Intermediate",
            "project": "Solve 50+ DSA problems",
            "resources": "Arrays, linked lists, trees, graphs and algorithms"
        },
        {
            "skill": "Git/GitHub",
            "duration": "1 week",
            "level": "Beginner",
            "project": "Create a GitHub portfolio",
            "resources": "Git and GitHub"
        },
        {
            "skill": "SQL",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build a database application",
            "resources": "SQL queries and database design"
        }
    ],

    "Cybersecurity Analyst": [
        {
            "skill": "Networking",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build a network analysis project",
            "resources": "TCP/IP, DNS, HTTP and networking"
        },
        {
            "skill": "Linux",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Practice Linux administration",
            "resources": "Linux commands, permissions and processes"
        },
        {
            "skill": "Python",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build a security automation script",
            "resources": "Python programming and automation"
        },
        {
            "skill": "Cybersecurity",
            "duration": "4 weeks",
            "level": "Intermediate",
            "project": "Build a security assessment project",
            "resources": "Security fundamentals and vulnerabilities"
        },
        {
            "skill": "Cryptography",
            "duration": "2 weeks",
            "level": "Intermediate",
            "project": "Build an encryption/decryption demo",
            "resources": "Hashing, encryption and digital signatures"
        },
        {
            "skill": "Git/GitHub",
            "duration": "1 week",
            "level": "Beginner",
            "project": "Create a cybersecurity project portfolio",
            "resources": "Git and GitHub"
        }
    ],

    "Cloud Engineer": [
        {
            "skill": "Linux",
            "duration": "2 weeks",
            "level": "Beginner → Intermediate",
            "project": "Deploy and manage a Linux server",
            "resources": "Linux commands and administration"
        },
        {
            "skill": "Networking",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Design a cloud network",
            "resources": "TCP/IP, routing and networking"
        },
        {
            "skill": "Python",
            "duration": "3 weeks",
            "level": "Beginner → Intermediate",
            "project": "Build a cloud automation script",
            "resources": "Python and automation"
        },
        {
            "skill": "AWS",
            "duration": "4 weeks",
            "level": "Intermediate",
            "project": "Deploy a web application on AWS",
            "resources": "EC2, S3, IAM and cloud fundamentals"
        },
        {
            "skill": "Docker",
            "duration": "2 weeks",
            "level": "Intermediate",
            "project": "Dockerize a web application",
            "resources": "Containers, images and Dockerfiles"
        },
        {
            "skill": "Git/GitHub",
            "duration": "1 week",
            "level": "Beginner",
            "project": "Create a DevOps project portfolio",
            "resources": "Git and GitHub"
        }
    ]
}


# ============================================================
# SELECT ROADMAP
# ============================================================

roadmap = roadmaps.get(
    career,
    roadmaps["Machine Learning Engineer"]
)


# ============================================================
# INITIALIZE COMPLETION STATUS
# ============================================================

for i, item in enumerate(roadmap):

    key = f"completed_{career}_{i}"

    if key not in st.session_state:

        # If the student already has the skill,
        # mark the roadmap step as completed.
        if item["skill"].lower() in [
            skill.lower().strip()
            for skill in user_skills
        ]:
            st.session_state[key] = True
        else:
            st.session_state[key] = False


# ============================================================
# CALCULATE PROGRESS
# ============================================================

completed = 0

for i in range(len(roadmap)):

    key = f"completed_{career}_{i}"

    if st.session_state.get(key, False):
        completed += 1


total = len(roadmap)

if total > 0:
    progress = int((completed / total) * 100)
else:
    progress = 0


# ============================================================
# HEADER
# ============================================================

st.title("🗺️ Personalized Learning Roadmap")

st.write(
    f"Hi **{name}**! This roadmap is designed for your goal: "
    f"**{career}**."
)

st.divider()


# ============================================================
# SUMMARY
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "🎯 Career Goal",
        career
    )


with col2:

    st.metric(
        "📚 Completed Steps",
        f"{completed}/{total}"
    )


with col3:

    st.metric(
        "📈 Roadmap Progress",
        f"{progress}%"
    )


st.progress(
    progress / 100
)

st.divider()


# ============================================================
# ROADMAP TITLE
# ============================================================

st.header("🚀 Your Step-by-Step Path")

st.write(
    "Complete each step to build the skills required for your career."
)


# ============================================================
# ROADMAP STEPS
# ============================================================

for i, item in enumerate(roadmap):

    key = f"completed_{career}_{i}"

    is_completed = st.session_state.get(
        key,
        False
    )

    # Card using Streamlit container
    with st.container(border=True):

        if is_completed:

            st.success(
                f"STEP {i + 1} — Completed"
            )

        else:

            st.info(
                f"STEP {i + 1}"
            )

        st.subheader(
            f"🎯 {item['skill']}"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.write(
                f"⏱️ **Estimated Time:** {item['duration']}"
            )

        with col2:

            st.write(
                f"📊 **Level:** {item['level']}"
            )

        st.write("")

        st.write(
            f"🚀 **Recommended Project:** "
            f"{item['project']}"
        )

        st.write(
            f"📚 **What to Learn:** "
            f"{item['resources']}"
        )

        st.write("")

        new_status = st.checkbox(
            f"Mark {item['skill']} as completed",
            value=is_completed,
            key=f"checkbox_{career}_{i}"
        )

        # Update status
        st.session_state[key] = new_status


# ============================================================
# REFRESH PROGRESS AFTER CHECKBOX CHANGES
# ============================================================

completed_now = 0

for i in range(len(roadmap)):

    key = f"completed_{career}_{i}"

    if st.session_state.get(key, False):
        completed_now += 1


progress_now = int(
    (completed_now / total) * 100
)


# ============================================================
# FINAL STATUS
# ============================================================

st.divider()

if progress_now == 100:

    st.balloons()

    st.success(
        "🎉 Congratulations! You completed your entire roadmap!"
    )

    st.write(
        "You are now ready to move toward internship opportunities."
    )

elif progress_now >= 50:

    st.info(
        "🔥 Great progress! You are more than halfway through your roadmap."
    )

else:

    st.info(
        "💪 Keep learning consistently. Complete each step to move closer to your internship goal."
    )


# ============================================================
# NEXT FEATURE
# ============================================================

st.divider()

st.header("💼 Coming Next: Internship Matching")

st.write(
    "SkillBridge will compare your skills with internship "
    "requirements and calculate an internship compatibility score."
)

st.write(
    "Example: **82% Match — Machine Learning Intern**"
)
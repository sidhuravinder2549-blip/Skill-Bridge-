import streamlit as st
import streamlit as st
from pypdf import PdfReader
# from pypdf import PdfReader

# ============================================================
# PAGE SETTINGS
# ============================================================

st.set_page_config(
    page_title="Resume Analyzer | SkillBridge",
    page_icon="📄",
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

profile_skills = st.session_state.get(
    "skills",
    []
)

if not isinstance(profile_skills, list):
    profile_skills = []


# ============================================================
# CAREER SKILLS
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
# SKILLS WE CAN DETECT FROM RESUMES
# ============================================================

skill_database = [

    "Python",
    "C",
    "C++",
    "Java",
    "Kotlin",
    "JavaScript",
    "HTML/CSS",
    "React",
    "SQL",
    "Git/GitHub",
    "Machine Learning",
    "Deep Learning",
    "Statistics",
    "Data Analysis",
    "Data Visualization",
    "Data Structures",
    "APIs",
    "Flutter",
    "Linux",
    "Networking",
    "Cybersecurity",
    "Cryptography",
    "AWS",
    "Docker",
    "Excel"
]


# ============================================================
# RECOMMENDATIONS
# ============================================================

recommendations = {

    "HTML/CSS":
        "Add HTML/CSS projects or demonstrate responsive web development.",

    "JavaScript":
        "Add JavaScript projects and mention the technologies you used.",

    "React":
        "Build or add a React project to your portfolio.",

    "Git/GitHub":
        "Add your GitHub profile and mention version-control experience.",

    "SQL":
        "Add SQL/database projects and mention the databases you have used.",

    "Python":
        "Add Python projects and mention important libraries you know.",

    "Statistics":
        "Mention statistical methods or data-analysis work you have completed.",

    "Machine Learning":
        "Add at least one practical machine-learning project.",

    "Deep Learning":
        "Add a deep-learning project using neural networks.",

    "Data Analysis":
        "Add a data-analysis project using Pandas, NumPy or similar tools.",

    "Data Visualization":
        "Add dashboards or visualization projects using Plotly, Matplotlib or similar tools.",

    "Java":
        "Mention Java projects and object-oriented programming experience.",

    "Kotlin":
        "Add Android/Kotlin projects to demonstrate mobile development.",

    "Flutter":
        "Add a Flutter/Dart application project.",

    "APIs":
        "Mention REST API integration or backend API projects.",

    "Data Structures":
        "Mention DSA practice, coding problems or algorithmic projects.",

    "Linux":
        "Mention Linux administration or command-line experience.",

    "Networking":
        "Add networking knowledge or networking-related projects.",

    "Cybersecurity":
        "Add cybersecurity projects, labs or security-related coursework.",

    "Cryptography":
        "Mention cryptography projects or encryption/decryption work.",

    "AWS":
        "Add cloud deployment experience or an AWS project.",

    "Docker":
        "Mention Docker/containerization experience and projects.",

    "Excel":
        "Mention Excel, pivot tables, formulas or data-analysis experience."
}


# ============================================================
# HEADER
# ============================================================

st.title("📄 AI Resume Analyzer")

st.write(
    f"Hi **{name}**! Upload your resume and SkillBridge will "
    f"analyze it for your target career: **{career}**."
)

st.divider()


# ============================================================
# UPLOAD RESUME
# ============================================================

st.header("📤 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload your resume in PDF format",
    type=["pdf"]
)


# ============================================================
# ANALYSIS
# ============================================================

if uploaded_file is not None:

    st.success(
        f"Resume uploaded: **{uploaded_file.name}**"
    )

    # --------------------------------------------------------
    # Read PDF
    # --------------------------------------------------------

    try:

        reader = PdfReader(uploaded_file)

        resume_text = ""

        for page in reader.pages:

            text = page.extract_text()

            if text:
                resume_text += text + "\n"

        resume_text_lower = resume_text.lower()


        # ----------------------------------------------------
        # Detect skills
        # ----------------------------------------------------

        detected_skills = []

        for skill in skill_database:

            if skill.lower() in resume_text_lower:

                detected_skills.append(skill)


        # ----------------------------------------------------
        # Compare with career
        # ----------------------------------------------------

        detected_lower = [
            skill.lower()
            for skill in detected_skills
        ]

        matched_career_skills = []

        missing_career_skills = []

        for skill in required_skills:

            if skill.lower() in detected_lower:

                matched_career_skills.append(skill)

            else:

                missing_career_skills.append(skill)


        # ----------------------------------------------------
        # Career score
        # ----------------------------------------------------

        if len(required_skills) > 0:

            career_score = int(
                len(matched_career_skills)
                / len(required_skills)
                * 100
            )

        else:

            career_score = 0


        # ----------------------------------------------------
        # Resume score
        # ----------------------------------------------------

        resume_score = 0

        if len(resume_text.strip()) > 200:
            resume_score += 30

        if "education" in resume_text_lower:
            resume_score += 15

        if "experience" in resume_text_lower:
            resume_score += 15

        if "project" in resume_text_lower:
            resume_score += 15

        if "skills" in resume_text_lower:
            resume_score += 15

        if "contact" in resume_text_lower or "email" in resume_text_lower:
            resume_score += 10

        resume_score = min(resume_score, 100)


        # ====================================================
        # SCORE DISPLAY
        # ====================================================

        st.header("📊 Resume Analysis")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "📄 Resume Score",
                f"{resume_score}/100"
            )

        with col2:

            st.metric(
                "🎯 Career Match",
                f"{career_score}%"
            )

        with col3:

            st.metric(
                "🧠 Skills Detected",
                len(detected_skills)
            )


        st.divider()


        # ====================================================
        # DETECTED SKILLS
        # ====================================================

        st.header("🧠 Skills Detected From Your Resume")

        if detected_skills:

            columns = st.columns(4)

            for i, skill in enumerate(detected_skills):

                with columns[i % 4]:

                    st.success(
                        f"✓ {skill}"
                    )

        else:

            st.warning(
                "No recognized technical skills were detected. "
                "Try uploading a resume with a clear Skills section."
            )


        # ====================================================
        # CAREER SKILLS
        # ====================================================

        st.header(
            f"🎯 Skills Required for {career}"
        )

        columns = st.columns(3)

        for i, skill in enumerate(required_skills):

            with columns[i % 3]:

                if skill in matched_career_skills:

                    st.success(
                        f"✓ {skill}"
                    )

                else:

                    st.error(
                        f"✕ {skill}"
                    )


        # ====================================================
        # MISSING SKILLS
        # ====================================================

        st.header("❌ Missing Skills")

        if missing_career_skills:

            for skill in missing_career_skills:

                st.warning(
                    f"⚠️ {skill}"
                )

        else:

            st.success(
                "🎉 Your resume contains all the main skills "
                "required for this career."
            )


        # ====================================================
        # RESUME IMPROVEMENTS
        # ====================================================

        st.header("💡 Resume Improvement Suggestions")

        suggestions_found = False

        for skill in missing_career_skills:

            if skill in recommendations:

                suggestions_found = True

                st.info(
                    f"**{skill}:** "
                    f"{recommendations[skill]}"
                )

        if resume_score < 70:

            suggestions_found = True

            st.info(
                "📌 Improve your resume structure by clearly "
                "showing Education, Skills, Projects and Experience."
            )

        if len(detected_skills) < 5:

            suggestions_found = True

            st.info(
                "📌 Add relevant technical skills that you actually "
                "know and can demonstrate through projects."
            )

        if not suggestions_found:

            st.success(
                "🎉 Your resume looks strong for your selected career."
            )


        # ====================================================
        # RESUME TEXT PREVIEW
        # ====================================================

        st.header("📃 Extracted Resume Text")

        with st.expander(
            "Show extracted text"
        ):

            if resume_text.strip():

                st.text_area(
                    "Resume content",
                    resume_text,
                    height=300
                )

            else:

                st.warning(
                    "The PDF appears to contain no selectable text. "
                    "A scanned/image-only PDF may require OCR."
                )


        # ====================================================
        # SAVE RESULTS
        # ====================================================

        st.session_state["resume_detected_skills"] = detected_skills

        st.session_state["resume_score"] = resume_score

        st.session_state["resume_career_score"] = career_score

        st.session_state["resume_missing_skills"] = missing_career_skills


    except Exception as e:

        st.error(
            "Unable to analyze this PDF."
        )

        st.write(
            "Please make sure the uploaded file is a valid PDF."
        )

else:

    st.info(
        "👆 Upload a PDF resume above to start the analysis."
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "SkillBridge Resume Analyzer — Prototype using PDF text extraction and skill matching."
)
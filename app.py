import streamlit as st
def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

st.set_page_config(
    page_title="JobSensei - AI Career Navigator",
    page_icon="💼",
    layout="wide"
)



with st.sidebar:

    st.image("https://img.icons8.com/color/96/briefcase.png", width=80)

    st.title("JobSensei")

    st.write("AI Career Navigator")
    if st.session_state.get("logged_in"):

      st.success(f"Welcome {st.session_state['user']}")

    if st.button("Logout"):
        st.session_state.clear()
        st.rerun()

    st.divider()

    page = st.radio(
    "Menu",
    [
        "🏠 Home",
        "📊 Skill Analysis",
        "💼 Job Recommendation",
        "📚 Course Recommendation",
        "🎥 YouTube Tutorials",
        "📄 Resume Analyzer",
        "📈 Dashboard",
        "🤖 AI Career Assistant",
        "📝 Register",
        "🔐 Login",
        "ℹ️ About"
    ]
)
if page == "🏠 Home":

    st.title("💼 JobSensei")
    st.subheader("Your AI Career Navigator")
    st.markdown("""
### 🎯 Find Your Dream Job

✔ AI Career Guidance

✔ Resume Analysis

✔ Job Recommendation

✔ Skill Gap Analysis

✔ Learning Resources
""")
    st.image("image/career.jpg", use_container_width=True)
    st.write("""
    Welcome to JobSensei!

    JobSensei helps students and job seekers discover the best career opportunities
    by analyzing their skills and recommending jobs, courses, and learning resources.
    """)

    col1, col2, col3 = st.columns(3)
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Jobs", "27,602")
    col2.metric("Companies", "2,000+")
    col3.metric("Courses", "500+")
    col4.metric("Users", "1,000+")

    with col1:
        st.info("📊 Skill Analysis")
        st.write("Analyze your current skills.")

    with col2:
        st.success("💼 Job Recommendation")
        st.write("Find jobs that match your profile.")

    with col3:
        st.warning("📚 Course Recommendation")
        st.write("Learn the skills required for your dream job.")

    st.divider()

    st.header("🚀 Features")

    st.markdown("""
    ✔ Skill Gap Analysis

    ✔ AI Career Guidance

    ✔ Job Recommendation

    ✔ Course Recommendation

    ✔ YouTube Learning Videos

    ✔ Resume Analysis

    ✔ Interactive Dashboard
    """)


    
elif page == "📊 Skill Analysis":
     if not st.session_state.get("logged_in"):
        st.warning("Please login first.")
        st.stop()

     st.header("📊 Skill Gap Analysis")

     job_roles = {
        "Data Analyst": ["Python", "SQL", "Power BI", "Excel", "Statistics"],
        "Data Scientist": ["Python", "SQL", "Machine Learning", "Statistics", "Pandas"],
        "Web Developer": ["HTML", "CSS", "JavaScript", "Python"],
        "AI Engineer": ["Python", "Machine Learning", "Deep Learning", "SQL"]
    }

     role = st.selectbox(
        "Select Your Dream Job",
        list(job_roles.keys())
    )

     st.subheader("Select Your Current Skills")

     all_skills = sorted(list(set(sum(job_roles.values(), []))))

     user_skills = st.multiselect(
        "Choose your skills",
        all_skills
    )

     if st.button("Analyze"):

        required_skills = job_roles[role]

        matched = []
        missing = []

        for skill in required_skills:
            if skill in user_skills:
                matched.append(skill)
            else:
                missing.append(skill)

        st.success("✅ Skills You Already Have")

        if matched:
            for skill in matched:
                st.write("✔", skill)
        else:
            st.write("No matching skills selected.")

        st.error("❌ Skills You Need to Learn")

        if missing:
            for skill in missing:
                st.write("✖", skill)
        else:
            st.success("Excellent! You have all the required skills.")

        progress = len(matched) / len(required_skills)

        st.progress(progress)

        st.info(f"Skill Match: {int(progress*100)}%")
elif page == "💼 Job Recommendation":
    if not st.session_state.get("logged_in"):
        st.warning("Please login first.")
        st.stop()

    import pandas as pd
    from db import get_connection

    st.header("💼 Job Recommendation")

    search = st.text_input("Search Job Title")

    connection = get_connection()

    query = """
     SELECT
        title,
        company_name,
        location,
        formatted_work_type,
        formatted_experience_level,
        min_salary,
        max_salary
    FROM mysql_jobs
    """

    df = pd.read_sql(query, connection)

    connection.close()

    if search:
        df = df[df["title"].str.contains(search, case=False, na=False)]
    st.success(f"Total Jobs Found: {len(df)}")
    st.dataframe(df, use_container_width=True)
elif page == "📚 Course Recommendation":
     if not st.session_state.get("logged_in"):
        st.warning("Please login first.")
        st.stop()

     st.header("📚 Course Recommendation")

     courses = {
        "Python": "Python for Everybody",
        "SQL": "SQL for Beginners",
        "Power BI": "Microsoft Power BI Desktop",
        "Excel": "Advanced Excel",
        "Statistics": "Statistics for Data Science",
        "Machine Learning": "Machine Learning with Scikit-learn",
        "Pandas": "Data Analysis with Pandas",
        "HTML": "HTML & CSS Bootcamp",
        "CSS": "CSS Complete Guide",
        "JavaScript": "JavaScript Fundamentals",
        "Deep Learning": "Deep Learning Specialization"
    }

     skill = st.selectbox(
        "Select Skill You Want to Learn",
        sorted(courses.keys())
    )

     st.subheader("Recommended Course")

     st.success(courses[skill])

     st.write("This course will help you improve your skills.")
elif page == "🎥 YouTube Tutorials":

    if not st.session_state.get("logged_in"):
        st.warning("Please login first.")
        st.stop()

    st.header("🎥 YouTube Learning Videos")

    videos = {
        "Python": "https://www.youtube.com/results?search_query=python+tutorial",
        "SQL": "https://www.youtube.com/results?search_query=sql+tutorial",
        "Power BI": "https://www.youtube.com/results?search_query=power+bi+tutorial",
        "Excel": "https://www.youtube.com/results?search_query=excel+tutorial",
        "Machine Learning": "https://www.youtube.com/results?search_query=machine+learning+tutorial",
        "HTML": "https://www.youtube.com/results?search_query=html+tutorial",
        "CSS": "https://www.youtube.com/results?search_query=css+tutorial",
        "JavaScript": "https://www.youtube.com/results?search_query=javascript+tutorial"
    }

    skill = st.selectbox("Select a Skill", sorted(videos.keys()))

    st.write(f"### Learn {skill}")

    st.link_button("▶ Watch YouTube Tutorials", videos[skill])
    
elif page == "📄 Resume Analyzer":

    if not st.session_state.get("logged_in"):
        st.warning("Please login first.")
        st.stop()

    import pdfplumber

    st.header("📄 Resume Analyzer")

    uploaded_file = st.file_uploader(
        "Upload your Resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:

        text = ""

        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""

        st.subheader("Resume Content")

        st.text_area(
            "Extracted Text",
            text,
            height=300
        )

        skills = [
            "Python",
            "SQL",
            "Power BI",
            "Excel",
            "Machine Learning",
            "HTML",
            "CSS",
            "JavaScript"
        ]

        st.subheader("Detected Skills")

        found = []

        for skill in skills:
            if skill.lower() in text.lower():
                found.append(skill)

        if found:
            for skill in found:
                st.success(skill)
        else:
            st.warning("No predefined skills detected.")


elif page == "📈 Dashboard":

    if not st.session_state.get("logged_in"):
        st.warning("Please login first.")
        st.stop()

    import pandas as pd
    from db import get_connection

    st.header("📈 Job Dashboard")

    connection = get_connection()

    query = "SELECT * FROM mysql_jobs"

    df = pd.read_sql(query, connection)

    connection.close()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Jobs", len(df))
    col2.metric("Companies", df["company_name"].nunique())
    col3.metric("Locations", df["location"].nunique())

    st.divider()

    st.subheader("Work Type")

    st.bar_chart(df["formatted_work_type"].value_counts())

    st.subheader("Top Locations")

    st.bar_chart(df["location"].value_counts().head(10))
elif page == "🤖 AI Career Assistant":

    if not st.session_state.get("logged_in"):
        st.warning("Please login first.")
        st.stop()

    from gemini_chat import ask_gemini

    st.header("🤖 AI Career Assistant")

    question = st.text_area(
        "Ask your career question:"
    )

    if st.button("Get Answer"):

        if question.strip():
            with st.spinner("Thinking..."):
                answer = ask_gemini(question)

            st.success("Answer")
            st.write(answer)
        else:
            st.warning("Please enter a question.")
elif page == "📝 Register":

    from auth import register_user

    st.header("📝 Register")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register"):

        if name and email and password:

            try:
                register_user(name, email, password)
                st.success("Registration Successful!")

            except Exception as e:
                st.error(f"Error: {e}")

        else:
            st.warning("Please fill all fields.")
elif page == "🔐 Login":

    from auth import login_user

    st.header("🔐 Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if login_user(email, password):
         st.session_state["logged_in"] = True
         st.session_state["user"] = email
         st.success("Login Successful!")
         st.rerun()
        else:
         st.error("Invalid Email or Password.")

elif page == "ℹ️ About":
    st.header("About JobSensei")
    st.write("AI Career Guidance System developed using Python and Streamlit.")
    st.divider()

st.markdown(
    """
    <div style="text-align:center;">
        © 2026 JobSensei | AI Career Navigator <br>
        Developed as a Final Year Project
    </div>
    """,
    unsafe_allow_html=True
)
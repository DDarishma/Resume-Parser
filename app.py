import streamlit as st
from parser.utils import save_to_csv, calculate_score   

from parser.extract_text import extract_pdf_text, extract_docx_text
from parser.extract_details import (
    extract_name,
    extract_email,
    extract_phone,
    extract_education,
    extract_experience
)
from parser.skill_extractor import extract_skills
from parser.utils import save_to_csv

st.set_page_config(
    page_title="Resume Parser",
    page_icon="📄",
    layout="centered"
)
st.markdown("""
<style>

.main{
    background-color:#f5fff4;
}

.stButton>button{
    background:#4CAF50;
    color:white;
    border-radius:10px;
    height:45px;
    width:100%;
    font-size:18px;
}

div[data-testid="stMetric"]{
    background:#0E1117;
    padding:20px;
    border-radius:12px;
    border:1px solid #31333F;
    color:white;
}

</style>
""", unsafe_allow_html=True)

st.title("📄 AI Resume Parser")

st.write("Upload a Resume (PDF or DOCX)")

uploaded_file = st.file_uploader(
    "Choose Resume",
    type=["pdf", "docx"]
)

if uploaded_file:

    if uploaded_file.name.endswith(".pdf"):
        text = extract_pdf_text(uploaded_file)
    else:
        text = extract_docx_text(uploaded_file)

    name = extract_name(text)
    email = extract_email(text)
    phone = extract_phone(text)
    education = extract_education(text)
    experience = extract_experience(text)
    skills = extract_skills(text)

    st.success("Resume Parsed Successfully!")

    st.subheader("Candidate Details")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("👤 Name", name)

    with c2:
        st.metric("💼 Experience", experience)

    c3, c4 = st.columns(2)

    with c3:
        st.metric("🎓 Education", education)

    with c4:
        st.metric("🛠 Skills", len(skills))

    st.write("### 📧 Email")
    st.info(email)

    st.write("### 📱 Phone")
    st.info(phone)

    st.write("### 🛠 Skills")

    if skills:
        cols = st.columns(3)
        for i, skill in enumerate(skills):
            cols[i % 3].success(skill)
    else:
        st.warning("No Skills Found")

    data = {
        "Name": name,
        "Email": email,
        "Phone": phone,
        "Education": education,
        "Experience": experience,
        "Skills": ", ".join(skills)
    }
    score = calculate_score(data)

    st.subheader("📊 Resume Score")
    st.progress(score / 100)
    st.success(f"{score}/100")

    csv_file = save_to_csv(data)
    

    with open(csv_file, "rb") as file:
        st.download_button(
            "⬇ Download CSV",
            file,
            file_name="parsed_resume.csv",
            mime="text/csv"
        )

    with st.expander("View Resume Text"):
        st.text(text)
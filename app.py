import streamlit as st
from docx import Document
from io import BytesIO

st.set_page_config(page_title="AI Resume & Portfolio Builder")

st.title("AI Resume & Portfolio Builder")
st.write("Generate a professional resume instantly")

# Basic Details
name = st.text_input("Full Name")
email = st.text_input("Email")
phone = st.text_input("Phone Number")

# Academic & Professional Details
career_goal = st.text_area("Career Objective")
education = st.text_area("Education Details")
technical_skills = st.text_area("Technical Skills")
skills = st.text_area("Skills (Soft Skills)")
academic_projects = st.text_area("Academic Projects")
internships = st.text_area("Internships / Training")

if st.button("Generate Resume"):
    if name and education and technical_skills:
        # Create Word document
        doc = Document()

        doc.add_heading(name.upper(), level=1)
        doc.add_paragraph(f"Email: {email}")
        doc.add_paragraph(f"Phone: {phone}")

        doc.add_heading("Career Objective", level=2)
        doc.add_paragraph(career_goal)

        doc.add_heading("Education", level=2)
        doc.add_paragraph(education)

        doc.add_heading("Technical Skills", level=2)
        doc.add_paragraph(technical_skills)

        doc.add_heading("Skills", level=2)
        doc.add_paragraph(skills)

        doc.add_heading("Academic Projects", level=2)
        doc.add_paragraph(academic_projects)

        doc.add_heading("Internships / Training", level=2)
        doc.add_paragraph(internships)

        # Save document to memory
        buffer = BytesIO()
        doc.save(buffer)
        buffer.seek(0)

        st.success("Resume generated successfully!")

        st.download_button(
            label="Download Resume (DOCX)",
            data=buffer,
            file_name="resume.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
    else:
        st.warning(
            "Please fill mandatory fields (Name, Education, Technical Skills)")

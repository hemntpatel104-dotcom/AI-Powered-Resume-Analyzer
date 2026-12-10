
from config import client, MODEL_NAME
def analyze_resume(resume_text):
    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")
    prompt = f"""
    You are an experienced Resume Analyzer and Career Advisor.

    Analyze the following resume carefully.

    Provide the analysis using these sections:

    1. Resume Summary
       - Briefly describe the candidate's profile.

    2. Skills Analysis
       - Identify technical skills and soft skills.
       - Mention the skills clearly found in the resume.

    3. Strengths
       - Highlight the strongest points of the resume.

    4. Weaknesses
       - Identify missing information and weak areas.

    5. Improvement Suggestions
       - Give practical suggestions to improve the resume.

    6. ATS Analysis
       - Review formatting, keywords and ATS readability.
       - Mention any missing important sections.

    7. Suitable Job Roles
       - Suggest relevant entry-level or experienced job roles
         according to the candidate's actual profile.

    8. Company Suggestions
       - Suggest suitable companies based on the candidate's
         skills, education and experience.
       - Include relevant Indian and international companies.
       - Briefly explain why each company could be a suitable match.
       - Do not claim that these companies are currently hiring.

    9. Skill Gap Analysis
       - Identify skills the candidate should learn or improve
         for the suggested job roles.

    Important Instructions:
    - Do not invent qualifications, skills or work experience.
    - Base your analysis only on the provided resume.
    - Clearly mention when information is unavailable.
    - Keep suggestions realistic and actionable.
    - Use simple, professional English.
    Resume Content:
    {resume_text}
    """
    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
        if not response.text:
            raise ValueError("Gemini returned an empty response.")
        return response.text
    except Exception as e:
        raise Exception(f"Resume analysis failed: {e}") from e

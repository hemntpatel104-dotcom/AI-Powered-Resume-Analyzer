# 🤖 AI-Powered Resume Analyzer & Career Recommendation System

### Python | Generative AI | Google Gemini | Streamlit | NLP | PDF Processing

An AI-powered Resume Analyzer that helps job seekers understand their resumes, identify skill gaps, evaluate resume quality, and discover suitable career opportunities using **Google Gemini AI**.

The application extracts information from uploaded PDF resumes and uses Generative AI to provide personalized insights, including resume summaries, technical skills, strengths, weaknesses, ATS-oriented feedback, suitable job roles, and company recommendations.

Built with Python, Streamlit, and Google's Gemini API, this project demonstrates how Generative AI can be integrated into practical applications to solve real-world career development problems.

---

## 🚀 Project Overview

Creating a good resume is an important step in the job application process. However, identifying missing skills, understanding resume weaknesses, and finding suitable career opportunities can be challenging.

The **AI-Powered Resume Analyzer** aims to simplify this process through AI-driven resume analysis and career recommendations.

Users can upload their PDF resumes and receive structured AI-generated insights without manually reviewing every section.

The application combines:

- **Generative AI:** Uses Google Gemini to analyze resume content.
- **PDF Processing:** Extracts text from uploaded PDF documents.
- **Resume Intelligence:** Identifies skills, strengths, weaknesses, and improvement areas.
- **ATS-Oriented Feedback:** Provides suggestions to improve resume readability and relevance.
- **Career Recommendations:** Suggests suitable job roles and companies based on resume information.
- **Interactive Interface:** Provides a simple user experience through Streamlit.

## ✨ Key Features

| Feature | Description |
|---|---|
| 📄 PDF Resume Upload | Upload resumes in PDF format. |
| 🤖 AI Resume Analysis | Analyzes resume content using Google Gemini. |
| 📝 Resume Summary | Generates a structured summary of the candidate's profile. |
| 💻 Skills Identification | Identifies technical and professional skills. |
| 💪 Strength Analysis | Highlights the candidate's key strengths. |
| ⚠️ Weakness Detection | Identifies potential weaknesses and improvement areas. |
| 📊 ATS-Oriented Analysis | Provides feedback on resume structure, keywords, and relevance. |
| 🎯 Job Role Recommendations | Suggests suitable job roles based on the resume. |
| 🏢 Company Suggestions | Recommends companies based on the candidate's profile. |
| 📈 Skill Gap Analysis | Highlights skills that could be improved or developed. |
| 💡 Improvement Suggestions | Provides actionable recommendations for resume improvement. |

## 🖥️ Application Workflow

The application follows a simple AI-powered workflow:

```text
       User Uploads Resume
                |
                v
        PDF Text Extraction
             (PyPDF2)
                |
                v
        Extracted Resume Text
                |
                v
          Google Gemini AI
                |
                v
        AI-Powered Analysis
                |
                v
       Structured AI Results
                |
       +--------+--------+
       |        |        |
       v        v        v
    Skills   Strengths  Weaknesses
       |        |        |
       +--------+--------+
                |
                v
        Career Recommendations
                |
                v
        Streamlit Dashboard
```

## 🧠 AI Analysis Capabilities

The application uses a structured Gemini prompt to generate insights across nine analysis areas.

### 1. Resume Summary
Generates an overview of the candidate's educational background, experience, and professional profile.

### 2. Skills Identification
Identifies technical skills, programming languages, tools, and relevant competencies.

### 3. Strength Analysis
Highlights the candidate's strongest qualifications and areas of expertise.

### 4. Weakness Analysis
Identifies missing information, weaker resume sections, and areas that may require improvement.

### 5. Resume Improvement Suggestions
Provides recommendations to improve resume content, clarity, and presentation.

### 6. ATS-Oriented Analysis
Reviews resume content for relevant keywords, structure, and readability, with suggestions for improvement.

### 7. Suitable Job Roles
Suggests potential job roles based on the candidate's skills, education, and profile.

### 8. Company Recommendations
Provides company suggestions based on the candidate's professional profile.

*Company recommendations are profile-based suggestions, not live hiring or vacancy information.*

### 9. Skill Gap Analysis
Highlights additional skills that could strengthen the candidate's profile for relevant career opportunities.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application frontend |
| Google Gemini API | AI-powered resume analysis |
| Google GenAI SDK | Integration with Gemini models |
| Gemini 3.5 Flash Lite | Generative AI model |
| PyPDF2 | PDF text extraction |
| Python-dotenv | Environment variable management |
| Git & GitHub | Version control and project hosting |

## 🏗️ Project Architecture

The project follows a modular structure to separate the application interface, AI integration, configuration, and PDF processing.

```text
AI-Powered-Resume-Analyzer/
│
├── app.py
│
├── config.py
│
├── utils/
│   ├── __init__.py
│   ├── pdf_extractor.py
│   └── ai_analyzer.py
│
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

### File Descriptions

| File | Responsibility |
|---|---|
| `app.py` | Streamlit application and user interface. |
| `config.py` | Gemini API configuration and client initialization. |
| `pdf_extractor.py` | Extracts text from uploaded PDF resumes and handles extraction errors. |
| `ai_analyzer.py` | Contains AI analysis functionality and structured Gemini prompts. |
| `requirements.txt` | Lists project dependencies. |
| `.env` | Stores the Gemini API key securely. |
| `.gitignore` | Excludes sensitive and unnecessary files from Git. |

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/hemntpatel104-dotcom/AI-Powered-Resume-Analyzer.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Powered-Resume-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the root project directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your actual API key.

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will start locally.

Open the URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## 🔍 How to Use

1. Launch the Streamlit application.
2. Upload your resume in PDF format.
3. Allow the application to extract the resume text.
4. Start the AI-powered analysis.
5. Wait for Google Gemini to process the resume.
6. Explore the generated analysis and career recommendations.
7. Review the suggested improvements and skill gaps.

## 🔐 Configuration & Security

The project uses environment variables to manage API credentials.

- API keys are stored in `.env`.
- Python-dotenv loads environment variables.
- Gemini client configuration is maintained separately.
- Sensitive configuration files are excluded through `.gitignore`.

This keeps API credentials separate from the application's source code.

## 🧪 Testing & Validation

The core application workflow has been implemented and tested.

The tested workflow includes:

- PDF resume uploading.
- PDF text extraction.
- Gemini API connectivity.
- AI-powered resume analysis.
- Structured analysis output.
- Streamlit frontend integration.
- End-to-end resume analysis workflow.

The application has been tested with actual resume input to verify the main workflow.

## 💡 Technical Skills Demonstrated

Building this project provided practical experience with:

- Python application development.
- Streamlit application development.
- Generative AI integration.
- Google Gemini API.
- Prompt engineering and structured AI outputs.
- PDF document processing.
- Text extraction and preprocessing.
- Modular Python architecture.
- Environment variable management.
- API integration.
- Git and GitHub version control.

## 🎯 Key Learning Outcomes

This project helped me understand how Generative AI can be used to build practical applications.

Key learnings include:

- Integrating Google's Gemini model into a Python application.
- Extracting and processing information from PDF documents.
- Designing structured prompts for AI-generated responses.
- Building an interactive frontend using Streamlit.
- Managing API credentials using environment variables.
- Separating application logic into reusable Python modules.
- Converting an AI model's capabilities into a user-facing application.

## 🔮 Future Improvements

The project can be extended with additional capabilities:

- Job Description (JD) matching.
- Resume-to-job compatibility analysis.
- Advanced ATS scoring and evaluation.
- Live job market and company information.
- More advanced career roadmaps.
- Enhanced dashboard UI and data visualizations.
- Automated testing and expanded error handling.
- Cloud deployment.

## 👨‍💻 About the Developer

**Hemant Patel**

B.Tech | Computer Science & Engineering (AI)

I am an aspiring Python Developer with an interest in Machine Learning, Generative AI, Data Science, and Backend Development.

I enjoy building practical projects that combine programming, AI, and software engineering to solve real-world problems.

Currently strengthening my skills in Python, SQL, Machine Learning, FastAPI, and Generative AI.

### Connect With Me

- **GitHub:** [@hemntpatel104-dotcom](https://github.com/hemntpatel104-dotcom)
- **LinkedIn:** Connect with me on LinkedIn.

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python, Streamlit, and Google Gemini AI.**



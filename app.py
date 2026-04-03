import streamlit as st
import google.generativeai as genai
import json
import time
from pypdf import PdfReader
import io

# --- Configuration & Styling ---
st.set_page_config(
    page_title="Carrier Pilot | AI Career Strategist",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for the "Executive" aesthetic
st.markdown("""
    <style>
    .main {
        background-color: #020617;
        color: #f1f5f9;
    }
    .stButton>button {
        background-color: #2563eb;
        color: white;
        border-radius: 12px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        border: none;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #1d4ed8;
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(37, 99, 235, 0.2);
    }
    .card {
        background-color: #0f172a;
        border: 1px solid #1e293b;
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
    }
    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        margin-right: 0.5rem;
        margin-bottom: 0.5rem;
    }
    .badge-blue { background-color: rgba(37, 99, 235, 0.1); color: #60a5fa; border: 1px solid rgba(37, 99, 235, 0.2); }
    .badge-green { background-color: rgba(34, 197, 94, 0.1); color: #4ade80; border: 1px solid rgba(34, 197, 94, 0.2); }
    .badge-orange { background-color: rgba(249, 115, 22, 0.1); color: #fb923c; border: 1px solid rgba(249, 115, 22, 0.2); }
    .footer {
        text-align: center;
        padding: 2rem;
        color: #64748b;
        font-size: 0.875rem;
        border-top: 1px solid #1e293b;
        margin-top: 4rem;
    }
    h1, h2, h3 { color: #f8fafc !important; }
    </style>
""", unsafe_content_allowed=True)

# --- AI Logic ---
def analyze_resume(pdf_file, api_key):
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    # Extract text from PDF
    reader = PdfReader(pdf_file)
    resume_text = ""
    for page in reader.pages:
        resume_text += page.extract_text()

    prompt = f"""
    You are a Senior Talent Acquisition Specialist and Career Coach. Analyze the following resume text and provide a sophisticated career strategy.
    
    Resume Text:
    {resume_text}

    Output MUST be in valid JSON format with the following structure:
    {{
      "profile": {{
        "name": "string",
        "skills": ["string"],
        "experienceLevel": "string",
        "education": "string",
        "coreCompetencies": ["string"]
      }},
      "topCompanies": [
        {{ "name": "string", "reason": "string", "fit": "High/Medium" }}
      ],
      "recommendedRoles": [
        {{ "title": "string", "type": "Current/Reach", "description": "string" }}
      ],
      "careerRoadmap": [
        {{ "year": number, "milestone": "string", "skillsToAcquire": ["string"], "certifications": ["string"] }}
      ]
    }}
    """
    
    response = model.generate_content(prompt)
    # Clean response text to ensure it's valid JSON
    json_str = response.text.strip().replace('```json', '').replace('```', '')
    return json.loads(json_str)

# --- UI Components ---
def main():
    # Header
    col1, col2 = st.columns([1, 4])
    with col1:
        st.markdown("### 🧭 Carrier Pilot")
    with col2:
        st.markdown("<p style='color: #64748b; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.2em; font-weight: bold; margin-top: 10px;'>AI Career Strategist</p>", unsafe_content_allowed=True)

    st.markdown("<h1 style='font-size: 3.5rem; font-weight: 900; margin-bottom: 0;'>Navigate Your <span style='color: #60a5fa;'>Future</span></h1>", unsafe_content_allowed=True)
    st.markdown("<p style='font-size: 1.2rem; color: #94a3b8; max-width: 700px;'>Upload your resume and let our AI-powered strategist map out your next five years.</p>", unsafe_content_allowed=True)

    # API Key Input (Sidebar)
    with st.sidebar:
        st.title("Settings")
        api_key = st.text_input("Gemini API Key", type="password")
        st.info("Get your key at [aistudio.google.com](https://aistudio.google.com/)")

    # File Upload
    uploaded_file = st.file_uploader("Upload your Resume (PDF)", type="pdf")

    if uploaded_file and api_key:
        if st.button("Generate Career Strategy"):
            try:
                with st.status("Analyzing Experience...", expanded=True) as status:
                    time.sleep(1)
                    st.write("Scanning Market Trends...")
                    time.sleep(1)
                    st.write("Mapping Career Trajectory...")
                    
                    data = analyze_resume(uploaded_file, api_key)
                    status.update(label="Analysis Complete!", state="complete", expanded=False)

                # --- Results Display ---
                st.markdown("---")
                
                # Profile Section
                st.markdown(f"""
                    <div class="card">
                        <h2 style='margin-top:0;'>{data['profile']['name']}</h2>
                        <p style='color: #60a5fa; font-weight: 600; text-transform: uppercase;'>{data['profile']['experienceLevel']} Professional</p>
                        <div style='display: flex; gap: 2rem; margin-top: 1.5rem;'>
                            <div>
                                <p style='color: #64748b; font-size: 0.75rem; font-weight: bold; text-transform: uppercase;'>Education</p>
                                <p>{data['profile']['education']}</p>
                            </div>
                            <div>
                                <p style='color: #64748b; font-size: 0.75rem; font-weight: bold; text-transform: uppercase;'>Core Competencies</p>
                                {''.join([f'<span class="badge badge-blue">{c}</span>' for c in data['profile']['coreCompetencies']])}
                            </div>
                        </div>
                    </div>
                """, unsafe_content_allowed=True)

                col_left, col_right = st.columns(2)

                with col_left:
                    st.markdown("### 🏢 Top Strategic Fits")
                    for company in data['topCompanies']:
                        fit_class = "badge-green" if company['fit'] == "High" else "badge-blue"
                        st.markdown(f"""
                            <div class="card">
                                <div style='display: flex; justify-content: space-between;'>
                                    <h4 style='margin:0;'>{company['name']}</h4>
                                    <span class="badge {fit_class}">{company['fit']} Fit</span>
                                </div>
                                <p style='color: #94a3b8; font-size: 0.875rem; margin-top: 0.5rem;'>{company['reason']}</p>
                            </div>
                        """, unsafe_content_allowed=True)

                with col_right:
                    st.markdown("### 💼 Target Roles")
                    for role in data['recommendedRoles']:
                        type_class = "badge-orange" if role['type'] == "Reach" else "badge-blue"
                        st.markdown(f"""
                            <div class="card">
                                <div style='display: flex; justify-content: space-between;'>
                                    <h4 style='margin:0;'>{role['title']}</h4>
                                    <span class="badge {type_class}">{role['type']}</span>
                                </div>
                                <p style='color: #94a3b8; font-size: 0.875rem; margin-top: 0.5rem;'>{role['description']}</p>
                            </div>
                        """, unsafe_content_allowed=True)

                # Roadmap
                st.markdown("### 📈 5-Year Developmental Roadmap")
                for step in data['careerRoadmap']:
                    skills_html = "".join([f'<span class="badge badge-blue">{s}</span>' for s in step['skillsToAcquire']])
                    certs_html = "".join([f'<span class="badge badge-green">{c}</span>' for c in step.get('certifications', [])])
                    
                    st.markdown(f"""
                        <div class="card" style="display: flex; gap: 2rem; align-items: flex-start;">
                            <div style="background: #1e293b; padding: 1rem; border-radius: 12px; text-align: center; min-width: 80px;">
                                <div style="font-size: 0.75rem; color: #64748b; font-weight: bold;">YEAR</div>
                                <div style="font-size: 1.5rem; font-weight: 900; color: #60a5fa;">{step['year']}</div>
                            </div>
                            <div>
                                <h4 style="margin:0 0 0.5rem 0;">{step['milestone']}</h4>
                                <div style="margin-bottom: 0.5rem;">
                                    <span style="font-size: 0.7rem; color: #64748b; font-weight: bold; display: block; margin-bottom: 0.25rem;">SKILLS TO MASTER</span>
                                    {skills_html}
                                </div>
                                {"<div><span style='font-size: 0.7rem; color: #64748b; font-weight: bold; display: block; margin-bottom: 0.25rem;'>RECOMMENDED CREDENTIALS</span>" + certs_html + "</div>" if certs_html else ""}
                            </div>
                        </div>
                    """, unsafe_content_allowed=True)

            except Exception as e:
                st.error(f"An error occurred: {e}")
    
    elif uploaded_file and not api_key:
        st.warning("Please enter your Gemini API Key in the sidebar to proceed.")

    # Footer
    st.markdown(f"""
        <div class="footer">
            Developed by <b>Sabariysh Pathmaram M B</b><br>
            Powered by Google Gemini AI • © 2026 Carrier Pilot
        </div>
    """, unsafe_content_allowed=True)

if __name__ == "__main__":
    main()

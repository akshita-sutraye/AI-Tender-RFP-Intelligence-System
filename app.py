import os
import tempfile
import json
import streamlit as st

st.set_page_config(page_title="AI Tender Intelligence", page_icon="📄", layout="wide")

os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
from backend import complete_intelligence_chain, load_document

st.title("AI Tender and RFP Intelligence System")
st.write("Analyse tender documents and generate intelligent business recommendations using Generative AI.")
st.divider()
st.header("Upload Tender Document")
uploaded_file = st.file_uploader("Choose a tender document", type=["pdf", "docx", "txt"])

tender_text = ""
if uploaded_file is not None:
    st.success("Document uploaded successfully!")
    st.write("File Name:", uploaded_file.name)
    st.write("File Size:", round(uploaded_file.size / 1024, 2), "KB")
    temp_path = None
    try:
        suffix = os.path.splitext(uploaded_file.name)[1].lower()
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            temp_path = temp_file.name
            temp_file.write(uploaded_file.getvalue())
        tender_text = load_document(temp_path)
        if tender_text.strip():
            st.success("Text extracted successfully!")
            st.write("Total Characters:", len(tender_text))
            st.write("Total Words:", len(tender_text.split()))
            with st.expander("View Extracted Text"):
                st.text_area("Tender Content", tender_text, height=300, disabled=True)
        else:
            st.warning("No readable text found.")
    except Exception as e:
        tender_text = ""
        st.error(f"Document extraction failed: {e}")
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

st.divider()
st.header("Company Profile")
col1, col2 = st.columns(2)
with col1:
    company_name = st.text_input("Company Name")
    industry = st.text_input("Industry")
    established_year = st.number_input("Established Year", min_value=1800, value=2016)
    years_of_experience = st.number_input("Years of Experience", min_value=0)
    annual_turnover = st.number_input("Annual Turnover (INR)", min_value=0)
    net_worth = st.number_input("Net Worth (INR)", value=0)
with col2:
    number_of_employees = st.number_input("Number of Employees", min_value=0)
    completed_projects = st.number_input("Completed Projects", min_value=0)
    government_projects = st.number_input("Government Projects", min_value=0)
    certifications = st.text_area("Certifications (comma separated)")
    registrations = st.text_area("Registrations (comma separated)")
    technical_capabilities = st.text_area("Technical Capabilities (comma separated)")
available_documents = st.text_area("Available Documents (comma separated)")
blacklisted = st.checkbox("Company is blacklisted")

company_profile = {
    "company_name": company_name,
    "industry": industry,
    "established_year": established_year,
    "years_of_experience": years_of_experience,
    "annual_turnover": annual_turnover,
    "net_worth": net_worth,
    "number_of_employees": number_of_employees,
    "completed_projects": completed_projects,
    "government_projects": government_projects,
    "certifications": [x.strip() for x in certifications.split(",") if x.strip()],
    "registrations": [x.strip() for x in registrations.split(",") if x.strip()],
    "technical_capabilities": [x.strip() for x in technical_capabilities.split(",") if x.strip()],
    "available_documents": [x.strip() for x in available_documents.split(",") if x.strip()],
    "blacklisted": blacklisted,
}
company_profile_text = json.dumps(company_profile, indent=4, ensure_ascii=False)
with st.expander("View Company Profile"):
    st.json(company_profile)

# Run analysis only when the user clicks the button.
st.divider()
st.header("Tender Analysis")
current_input = (uploaded_file.name if uploaded_file else None, tender_text, company_profile_text)
if st.session_state.get("analysis_input") != current_input:
    st.session_state.pop("analysis_result", None)

if st.button("Analyze Tender", type="primary"):
    if not tender_text.strip():
        st.warning("Please upload a document containing readable text.")
    elif not company_name.strip():
        st.warning("Please enter the company name.")
    else:
        st.session_state.pop("analysis_result", None)
        try:
            with st.spinner("Analyzing tender... Please wait."):
                result = complete_intelligence_chain.invoke(
                    {"tender_text": tender_text, "company_profile": company_profile_text},
                    config={"max_concurrency": 2},
                )
            st.session_state["analysis_result"] = result
            st.session_state["analysis_input"] = current_input
            st.success("Tender analysis completed!")
        except Exception as e:
            st.error(f"Analysis failed: {e}")

if "analysis_result" in st.session_state:
    result = st.session_state["analysis_result"]
    eligibility = result["eligibility"]
    risk = result["risk_analysis"]
    checklist = result["document_checklist"]
    bid = result["bid_recommendation"]

    st.subheader("Analysis Overview")
    decision = bid["recommendation"]
    if decision == "Bid":
        st.success(decision)
    elif decision == "No Bid":
        st.error(decision)
    else:
        st.warning(decision)
    a, b, c = st.columns(3)
    a.metric("Eligibility", eligibility["overall_status"])
    b.metric("Risk Level", risk["overall_risk_level"])
    c.metric("Document Readiness", checklist["submission_readiness"])
    st.caption("AI-generated assessment. Verify against the original tender before making a business decision.")

    tabs = st.tabs(["Summary", "Tender Details", "Eligibility", "Risks", "Checklist", "Recommendation", "Final Report"])
    with tabs[0]:
        st.markdown(result["summary"])
    with tabs[1]:
        st.json(result["tender_information"])
    with tabs[2]:
        if eligibility["requirement_analysis"]:
            st.dataframe(eligibility["requirement_analysis"], use_container_width=True)
        else:
            st.info("No eligibility requirements identified. This does not confirm eligibility.")
        st.json({k: v for k, v in eligibility.items() if k != "requirement_analysis"})
    with tabs[3]:
        if risk["identified_risks"]:
            st.dataframe(risk["identified_risks"], use_container_width=True)
        else:
            st.info("No risks identified from the available information.")
        st.json({k: v for k, v in risk.items() if k != "identified_risks"})
    with tabs[4]:
        if checklist["document_checklist"]:
            st.dataframe(checklist["document_checklist"], use_container_width=True)
        else:
            st.info("No document requirements identified from the available information.")
        st.json({k: v for k, v in checklist.items() if k != "document_checklist"})
    with tabs[5]:
        st.write(bid["justification"])
        st.json(bid)
    with tabs[6]:
        st.markdown(result["final_report"])

    st.subheader("Download Reports")
    st.download_button("Download Markdown Report", result["final_report"], "Tender_Intelligence_Report.md", "text/markdown")
    st.download_button("Download JSON Analysis", json.dumps(result, indent=4, ensure_ascii=False), "Tender_Intelligence_Analysis.json", "application/json")

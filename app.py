import streamlit as st
from backend import generate_email

st.set_page_config(page_title="AI Email Writer", layout="centered")

st.title("📧 AI-Powered Email Writing Agent")

email_type = st.selectbox("Select Email Type", 
                          ["Leave Request", "Meeting Request", "Complaint", "Feedback", "Other"])

receiver_type = st.selectbox("Receiver Type",
                             ["HR", "Professor", "Manager", "Friend", "Other"])

tone = st.selectbox("Select Tone",
                    ["Formal", "Semi-Formal", "Casual", "Urgent"])

description = st.text_area("Describe your situation:",
                           placeholder="Ex: I am not feeling well and need two days of leave")

if st.button("Generate Email"):
    if description.strip() == "":
        st.warning("Please enter a description!")
    else:
        with st.spinner("Generating email... please wait 2–4 seconds"):
            draft, refined = generate_email(email_type, receiver_type, tone, description)

        st.subheader("📄 Refined Email (Final Version)")
        st.write(refined)

        with st.expander("🔍 View Draft Email"):
            st.write(draft)

import streamlit as st

# Page config
st.set_page_config(page_title="Job Tracker", page_icon="🎯")

# Initialize session state to store jobs
if 'jobs' not in st.session_state:
    st.session_state.jobs = []

# Title
st.title("🎯 Job Application Tracker")
st.markdown("---")

# Dashboard metrics
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Applications", len(st.session_state.jobs))
with col2:
    offers = sum(1 for job in st.session_state.jobs if job['status'] == "Offer")
    st.metric("Offers", offers)
with col3:
    interviews = sum(1 for job in st.session_state.jobs if job['status'] == "Interview")
    st.metric("Interviews", interviews)
with col4:
    applied = sum(1 for job in st.session_state.jobs if job['status'] == "Applied")
    st.metric("Applied", applied)

# Input form
with st.form("job_form"):
    company = st.text_input("Company Name")
    role = st.text_input("Job Role")
    status = st.selectbox("Status", ["Applied", "Interview", "Offer", "Rejected"])
    submitted = st.form_submit_button("Add Job")
    
    if submitted and company and role:
        # Add to session state
        st.session_state.jobs.append({
            "company": company,
            "role": role,
            "status": status
        })
        st.success(f"Added: {company} - {role}")


# Show existing jobs
st.subheader("📋 Your Applications")

if st.session_state.jobs:
    for i, job in enumerate(st.session_state.jobs):
        col1, col2, col3, col4, col5 = st.columns([3, 3, 2, 1, 1])
        with col1:
            st.write(f"**{job['company']}**")
        with col2:
            st.write(job['role'])
        with col3:
            st.write(f"*{job['status']}*")
        with col4:
            if st.button("✏️", key=f"edit_{i}"):
                st.session_state.editing = i
                st.rerun()
        with col5:
            if st.button("🗑️", key=f"del_{i}"):
                st.session_state.jobs.pop(i)
                st.rerun()
else:
    st.info("No jobs added yet. Add your first job above!")

# Edit form
if 'editing' in st.session_state:
    i = st.session_state.editing
    job = st.session_state.jobs[i]
    
    with st.form("edit_form"):
        new_status = st.selectbox("Update Status", 
                                 ["Applied", "Interview", "Offer", "Rejected"],
                                 index=["Applied", "Interview", "Offer", "Rejected"].index(job['status']))
        if st.form_submit_button("Update"):
            st.session_state.jobs[i]['status'] = new_status
            del st.session_state.editing
            st.rerun()
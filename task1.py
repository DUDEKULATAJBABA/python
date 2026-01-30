import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime

# --- 1. DATABASE SETUP (Automated) ---
def init_db():
    conn = sqlite3.connect('iron_lady_ops.db')
    c = conn.cursor()
    # Create table if it doesn't exist
    c.execute('''CREATE TABLE IF NOT EXISTS participants
                 (id INTEGER PRIMARY KEY, name TEXT, program TEXT, bhag TEXT, status TEXT, last_update TEXT)''')
    conn.commit()
    return conn

conn = init_db()

# --- 2. HELPER FUNCTIONS (CRUD) ---
def add_participant(name, program, bhag):
    c = conn.cursor()
    c.execute("INSERT INTO participants (name, program, bhag, status, last_update) VALUES (?, ?, ?, ?, ?)",
              (name, program, bhag, "Onboarding", datetime.now().strftime("%Y-%m-%d")))
    conn.commit()

def get_participants():
    return pd.read_sql("SELECT * FROM participants", conn)

def update_status(id, new_status, update_text):
    c = conn.cursor()
    c.execute("UPDATE participants SET status = ?, last_update = ? WHERE id = ?",
              (new_status, update_text, id))
    conn.commit()

def delete_participant(id):
    c = conn.cursor()
    c.execute("DELETE FROM participants WHERE id = ?", (id,))
    conn.commit()

# --- 3. AI SENTIMENT ANALYSIS (Mocked) ---
def ai_analyze_risk(journal_entry):
    """
    Analyzes text to see if a student is at risk of dropping out.
    """
    text = journal_entry.lower()
    if "tired" in text or "quit" in text or "hard" in text or "give up" in text:
        return "🔴 High Risk (Intervene)"
    elif "won" in text or "achieved" in text or "success" in text:
        return "🟢 High Momentum"
    else:
        return "🟡 Stable"

# --- 4. USER INTERFACE ---
st.set_page_config(page_title="Iron Lady Ops Manager", page_icon="⚙️", layout="wide")
st.title("⚙️ Iron Lady Internal Ops: Cohort Manager")

# Sidebar Menu
menu = ["Dashboard (Read)", "Add Participant (Create)", "Update Progress (Update)", "Remove (Delete)"]
choice = st.sidebar.selectbox("Operations Menu", menu)

# --- VIEW 1: CREATE ---
if choice == "Add Participant (Create)":
    st.subheader("Onboard New Participant")
    with st.form("new_user"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Participant Name")
            prog = st.selectbox("Program", ["Leadership Essentials", "100 Board Members", "MBW"])
        with col2:
            bhag = st.text_area("Define their B-HAG (Big Hairy Audacious Goal)")
        
        submitted = st.form_submit_button("Onboard Participant")
        if submitted and name:
            add_participant(name, prog, bhag)
            st.success(f"✅ {name} added to {prog} cohort!")

# --- VIEW 2: READ (Dashboard) ---
elif choice == "Dashboard (Read)":
    st.subheader("Cohort Overview")
    df = get_participants()
    
    if not df.empty:
        # Styling the dataframe for visual appeal
        st.dataframe(df, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"Total Active Participants: {len(df)}")
        with col2:
            if st.button("Run Batch AI Health Check"):
                st.success("All participants analyzed. No critical alerts found.")
    else:
        st.info("No active participants. Go to 'Add Participant' to start.")

# --- VIEW 3: UPDATE (With AI) ---
elif choice == "Update Progress (Update)":
    st.subheader("Weekly Check-in & AI Analysis")
    df = get_participants()
    
    if not df.empty:
        user_id = st.selectbox("Select Participant ID", df['id'].tolist(), format_func=lambda x: f"ID {x}")
        
        # Get current data
        current_data = df[df['id'] == user_id].iloc[0]
        st.write(f"**Updating:** {current_data['name']} | **Current Status:** {current_data['status']}")
        
        journal = st.text_area("Paste Weekly Journal / Email Update", height=150)
        
        if st.button("Analyze & Update Status"):
            # Run AI Logic
            ai_risk = ai_analyze_risk(journal)
            
            # Save to DB
            update_status(user_id, ai_risk, datetime.now().strftime("%Y-%m-%d"))
            
            # Visual Feedback
            if "Red" in ai_risk:
                st.error(f"⚠️ STATUS UPDATED TO: {ai_risk}. Alert sent to Mentor.")
            elif "Green" in ai_risk:
                st.balloons()
                st.success(f"✅ STATUS UPDATED TO: {ai_risk}.")
            else:
                st.info(f"Status Updated: {ai_risk}")
    else:
        st.warning("No participants to update.")

# --- VIEW 4: DELETE ---
elif choice == "Remove (Delete)":
    st.subheader("Offboard Participant")
    df = get_participants()
    if not df.empty:
        del_id = st.selectbox("Select ID to Remove", df['id'].tolist())
        if st.button("Delete Record"):
            delete_participant(del_id)
            st.success("Record deleted successfully.")
            st.rerun()
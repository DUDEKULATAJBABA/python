import streamlit as st
import time

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(page_title="Iron Lady Strategy Commander", page_icon="🛡️", layout="centered")

# --- 2. IRON LADY BRANDING (CSS) ---
st.markdown("""
    <style>
    /* Dark Theme Background */
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }
    /* Input Fields */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        color: white;
        background-color: #262730;
        border: 1px solid #444;
    }
    /* Buttons (Iron Lady Red) */
    .stButton>button {
        background-color: #C1272D;
        color: white;
        border-radius: 5px;
        border: none;
        font-weight: bold;
        width: 100%;
        padding: 10px;
    }
    .stButton>button:hover {
        background-color: #a01e23;
        color: white;
    }
    /* Headings */
    h1, h2, h3 {
        color: #C1272D !important;
    }
    /* Success/Info Boxes */
    .stAlert {
        background-color: #262730;
        color: white;
        border-left: 5px solid #C1272D;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. MOCKED AI LOGIC ---
def get_iron_lady_advice(user_input):
    """
    Simulates the 'Business War Tactics' persona. 
    In a real app, this would call OpenAI/Gemini API.
    """
    time.sleep(1.5) # Simulate thinking time for effect
    
    user_input = user_input.lower()
    
    if "salary" in user_input or "pay" in user_input or "raise" in user_input:
        return {
            "tactic": "Shameless Pitching",
            "advice": "You are 'balancing' by waiting for them to notice your hard work. Stop. You need to Maximize. Document your revenue impact, walk into that cabin, and pitch your value, not your effort.",
            "program": "Master of Business Warfare (MBW)"
        }
    elif "boss" in user_input or "manager" in user_input or "credit" in user_input:
        return {
            "tactic": "The Art of War: Know Your Enemy",
            "advice": "This isn't about your boss; it's about your positioning. You are playing a support role. Shift the power dynamic by becoming indispensable. If they can't afford to lose you, you win.",
            "program": "Leadership Essentials Program (LEP)"
        }
    elif "tired" in user_input or "burnout" in user_input:
        return {
            "tactic": "Maximize, Don't Balance",
            "advice": "Work-life balance is a myth that keeps you average. You don't need balance; you need to increase your capacity and delegate the low-value work. Focus only on high-impact tasks.",
            "program": "100 Board Members Program"
        }
    else:
        return {
            "tactic": "Unapologetic Winning Mindset",
            "advice": "You are hesitating. In the business war, hesitation is defeat. Stop asking for permission. Define your 'Big Hairy Audacious Goal' (B-HAG) and attack it.",
            "program": "Leadership Essentials Program (LEP)"
        }

# --- 4. USER INTERFACE ---
st.title("🛡️ Iron Lady Strategy Commander")
st.markdown("### *Your Personal War Room for Career Breakthroughs*")
st.divider()

# Input
st.write("What is your current career battlefield?")
user_problem = st.text_area("Describe your challenge", height=100, 
                            placeholder="E.g., 'My boss takes credit for my work' or 'I am stuck at mid-level for 5 years'")

# Action
if st.button("GENERATE WAR STRATEGY"):
    if user_problem:
        with st.spinner("Analyzing competitive landscape..."):
            response = get_iron_lady_advice(user_problem)
        
        # Output Display
        st.success("✅ Strategy Formulated")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown(f"## ⚔️ Tactic: {response['tactic']}")
            st.info(f"**Commander's Orders:**\n\n{response['advice']}")
        
        with col2:
            st.markdown("### 🚀 Weapon")
            st.warning(f"**{response['program']}**")
            st.markdown("[Apply Now >](https://iamironlady.com)")
            
    else:
        st.error("⚠️ Please identify your battlefield first.")

# Sidebar
with st.sidebar:
    st.header("The Iron Lady Way")
    st.markdown("""
    * **Maximize**, Don't Balance
    * **Win** Without Fighting
    * **10x** Your Growth
    """)
    st.info("This AI tool helps potential leads understand which Iron Lady program solves their specific career crisis.")
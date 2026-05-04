import streamlit as st
import os
import glob
import json
import webbrowser
from datetime import datetime
from dotenv import load_dotenv
from manager import orchestrate_incident

# Load environment variables early so sidebar can detect API keys
load_dotenv()

# ממש בהתחלה, אחרי ה-imports
print("!!! DEBUG: ה-APP עלה לאוויר !!!")
# Auto-open browser
def open_browser():
    if not os.environ.get("BROWSER_OPENED"):
        try:
            webbrowser.open("http://localhost:8501")
            os.environ["BROWSER_OPENED"] = "1"
        except:
            pass

try:
    open_browser()
except:
    pass

# Configure page
st.set_page_config(
    page_title="סימולטור ניהול אירועים AI",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS Styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Assistant:wght@300;400;700&display=swap');
    html, body, [data-testid="stSidebar"], .main { 
        font-family: 'Assistant', sans-serif; 
        direction: RTL; 
        text-align: right; 
    }
    .stMarkdown, .stText, .stMetric, .stExpander { 
        direction: RTL; 
        text-align: right; 
    }
    .stTitle { 
        color: #1f77b4; 
        font-size: 3rem !important; 
        font-weight: bold; 
    }
    .severity-high { color: #d62728; font-weight: bold; }
    .severity-medium { color: #ff7f0e; font-weight: bold; }
    .severity-low { color: #2ca02c; font-weight: bold; }
    .cto-summary { 
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%); 
        color: white; 
        padding: 25px; 
        border-radius: 15px; 
        margin-top: 25px; 
        box-shadow: 0 4px 6px rgba(0,0,0,0.1); 
    }
    div.stButton > button { 
        width: 100%; 
        border-radius: 8px; 
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "simulation_result" not in st.session_state:
    st.session_state.simulation_result = None
if "show_history" not in st.session_state:
    st.session_state.show_history = False

# Main title
st.markdown("<h1 style='text-align: center;'>🚨 סימולטור ניהול אירועים (Incident Command)</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center;'>מערכת בינה מלאכותית מרובת-סוכנים לתגובה לתקלות בזמן אמת</h3>", unsafe_allow_html=True)
st.markdown("---")

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ הגדרות סימולציה")
    
    incident_option = st.radio(
        "בחר סוג אירוע:",
        ["🎲 אירוע אקראי", "📋 בחר סוג ספציפי"]
    )
    
    if incident_option == "📋 בחר סוג ספציפי":
        incident_types = [
            "Network Outage", "Ransomware Attack", "Email Phishing",
            "Disk Failure", "Printer Malfunction", "Software Bug"
        ]
        st.selectbox("סוג התקלה:", incident_types)
    
    st.markdown("---")
    st.info("""
     מערכת זו מדמה חדר מבצעים טכנולוגי עם שלוש צוותי מומחים:
    
     - **🔧 סוכן DevOps**: מנתח תשתיות וענן
     - **⚙️ סוכן Backend**: בודק שגיאות קוד ולוגיקה
     - **🔐 סוכן Security**: מזהה איומי אבטחה
     - **👔 מנהל טכנולוגי (CTO)**: מאחד ממצאים לתוכנית פעולה
    
     **טכנולוגיה:**
     - Google Gemini AI Studio as the primary model provider
     - OpenAI as fallback
     - Streamlit Web Interface
    """)

# Check API Key (Gemini priority; OpenAI fallback)
gemini_key = os.getenv("GEMINI_API_KEY")
openai_key = os.getenv("OPENAI_API_KEY")
claude_key = os.getenv("ANTHROPIC_API_KEY")

providers_available = []
# Gemini has priority 1 (primary)
if gemini_key:
    providers_available.append("🟢 Gemini (PRIMARY)")
    st.sidebar.success("🔑 GEMINI_API_KEY loaded (Priority: 1)")
else:
    if openai_key or claude_key:
        st.sidebar.warning("⚠️ GEMINI_API_KEY missing. The app will use fallback providers.")
# OpenAI has priority 2 (fallback)
if openai_key:
    providers_available.append("🔵 OpenAI (fallback)")
    st.sidebar.info("🔑 OPENAI_API_KEY loaded (Priority: 2)")
# Claude has priority 3 (fallback)
if claude_key:
    providers_available.append("🔴 Claude (fallback)")
    st.sidebar.info("🔑 ANTHROPIC_API_KEY loaded (Priority: 3)")

if not providers_available:
    st.sidebar.warning("🤖 No API Keys - using Mock LLM for demonstration")
    providers_available.append("🤖 Mock LLM (fallback)")
else:
    st.sidebar.info(f"📊 Available providers: {', '.join(providers_available)}")

# Run button
col_title, col_btn = st.columns([3, 1])
with col_title:
    st.markdown("### 🎬 בקרת סימולציה")
with col_btn:
    run_simulation = st.button("▶️ הרץ סימולציה", type="primary", key="run_btn")

# Run simulation
if run_simulation:
    with st.status("🔄 מריץ סימולציה...", expanded=True) as status:
        try:
            def status_callback(msg):
                status.update(label=f"🔄 {msg}")
            
            result = orchestrate_incident(return_report=True, status_callback=status_callback)
            
            if result:
                st.session_state.simulation_result = result
                status.update(label="✅ הסימולציה הושלמה בהצלחה!", state="complete")
            else:
                status.update(label="⚠️ הסימולציה נכשלה", state="error")
                st.error("הסימולציה נכשלה. בדוק את מפתח ה-API.")
        except Exception as e:
            status.update(label=f"❌ שגיאה", state="error")
            st.error(f"שגיאה: {str(e)}")

# Display results
if st.session_state.simulation_result:
    res = st.session_state.simulation_result
    
    st.markdown("---")
    provider = res.get("ai_provider", "Unknown")
    if provider == "Mock LLM":
        st.warning("⚠️ המערכת השתמשה ב-Mock LLM עקב חוסר זמינות ספקי API.")
    else:
        st.success(f"🤖 AI provider used: {provider}")
    
    st.markdown("---")
    st.markdown("## 📋 פרטי האירוע")
    
    try:
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric("סוג אירוע", res.get("incident", {}).get("type", "N/A"))
        with m2:
            st.markdown(f"**חומרה:** {res.get('incident', {}).get('severity', 'N/A').upper()}")
        with m3:
            st.metric("תסמינים", len(res.get("incident", {}).get("symptoms", [])))
        with m4:
            st.metric("זמן", res.get("timestamp", "")[-8:])
        
        st.warning(res.get("incident", {}).get("description", "אין פירוט זמין"))
        
        # --- תצוגה משודרגת של תסמינים ---
        st.markdown("### 📋 תסמינים שזוהו במערכת")
        symptoms = res.get("incident", {}).get("symptoms", [])
        
        if symptoms:
            # יצירת שורת כרטיסים קטנים לכל תסמין
            cols = st.columns(len(symptoms))
            for i, symptom in enumerate(symptoms):
                with cols[i]:
                    st.markdown(f"""
                        <div style="
                            background-color: #f0f2f6;
                            border-right: 5px solid #1f77b4;
                            padding: 10px;
                            border-radius: 5px;
                            text-align: right;
                            margin-bottom: 10px;
                            font-weight: bold;
                            color: #1e3a8a;
                        ">
                            ⚠️ {symptom}
                        </div>
                    """, unsafe_allow_html=True)
        else:
            st.info("לא זוהו תסמינים ספציפיים")

        st.markdown("<br>", unsafe_allow_html=True) # רווח קטן

        st.markdown("---") # קו מפריד ויזואלי


        # Agent reports
        st.markdown("## 🤖 ניתוח צוותי המומחים")
        reports = res.get("agent_reports", [])
        if reports:
            report_cols = st.columns(min(3, len(reports)))
            for idx, (name, content) in enumerate(reports):
                with report_cols[idx % len(report_cols)]:
                    with st.expander(f"🤖 {name}", expanded=True):
                        # Extract the 'text' content if it's in the expected format
                        if isinstance(content, list) and content and isinstance(content[0], dict) and 'text' in content[0]:
                            st.markdown(content[0]['text'])
                        else:
                            st.markdown(content)
        
        # CTO Summary
        st.markdown("---")
        st.markdown(f"""
            <div class="cto-summary">
                <h4>🎯 סיכום CTO ותוכנית פעולה</h4>
                <hr style='border-color: rgba(255,255,255,0.3)'>
                {res.get('cto_summary', 'אין סיכום זמין')}
            </div>
        """, unsafe_allow_html=True)
    
    except Exception as e:
        st.error(f"שגיאה בהצגה: {e}")
    
    # Action buttons
    st.markdown("---")
    b1, b2, b3 = st.columns(3)
    
    with b1:
        if st.button("📥 שמור דוח", use_container_width=True):
            os.makedirs("logs", exist_ok=True)
            t_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_path = f"logs/incident_{t_str}.json"
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(res, f, ensure_ascii=False, indent=4)
            st.success("✅ הדוח נשמר!")
    
    with b2:
        if st.button("🔄 אירוע חדש", use_container_width=True):
            st.session_state.simulation_result = None
            st.rerun()
    
    with b3:
        if st.button("📂 היסטוריה", use_container_width=True):
            st.session_state.show_history = not st.session_state.show_history
            st.rerun()
    
    # History
    if st.session_state.get("show_history", False):
        st.markdown("---")
        st.markdown("## 📜 היסטוריית אירועים")
        
        if os.path.exists("logs"):
            log_files = sorted(glob.glob("logs/incident_*.json"), reverse=True)
            
            if log_files:
                st.success(f"📌 נמצאו {len(log_files)} דוחות")
                
                for file_path in log_files[:10]:
                    try:
                        with open(file_path, "r", encoding="utf-8") as f:
                            data = json.load(f)
                        
                        file_name = os.path.basename(file_path)
                        incident_type = data["incident"].get("type", "Unknown")
                        severity = data["incident"].get("severity", "N/A")
                        
                        with st.expander(f"📅 {file_name} | {incident_type} ({severity})"):
                            st.markdown(f"**זמן:** {data.get('timestamp', 'N/A')}")
                            st.markdown(f"**תיאור:** {data['incident']['description'][:150]}...")
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                st.download_button(
                                    label="📥 הורד JSON",
                                    data=json.dumps(data, ensure_ascii=False, indent=2),
                                    file_name=file_name,
                                    mime="application/json"
                                )
                            with col2:
                                if st.button("🗑️ מחק", key=f"del_{file_name}"):
                                    os.remove(file_path)
                                    st.rerun()
                    except Exception as e:
                        st.error(f"שגיאה: {e}")

# Footer
st.markdown("""
<div style="text-align: center; color: gray; margin-top: 50px; border-top: 1px solid #eee; padding-top: 20px;">
    <p>🚨 <strong>Incident Command Simulator</strong> | מערכת AI מרובת-סוכנים</p>
    <p><small>בנוי בעזרת Streamlit | Google Gemini primary + OpenAI fallback | LangChain</small></p>
    <p><small>📧 Contact: shoham.dahan@mail.com</small></p>

</div>
""", unsafe_allow_html=True)

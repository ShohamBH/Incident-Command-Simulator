# import os
# import time
# from dotenv import load_dotenv
# from events import EventGenerator
# from agents import get_all_agents, get_llm_with_retry

# def orchestrate_incident(event=None, return_report=False, status_callback=None):
#     """
#     Main orchestrator for incident simulation.
#     Coordinates incident generation, agent analysis, and CTO summary.
#     """
#     load_dotenv()
    
#     print("\n" + "="*60)
#     print("🚨 מערכת ניהול אירועים - התחלת סימולציה")
#     print("="*60 + "\n")
    
#     # Step 1: Generate incident
#     try:
#         event_gen = EventGenerator()
#         incident = event if event is not None else event_gen.get_random_event()
#         print(f"📌 סוג אירוע: {incident.type}")
#         print(f"📋 תיאור: {incident.description}")
#         print(f"⚠️  חומרה: {incident.severity.upper()}\n")
#     except Exception as e:
#         print(f"[ERROR] Failed to generate incident: {e}")
#         return None

#     # Step 2: Initialize agents
#     try:
#         agents = get_all_agents()
#         print("✓ סוכנים אותחלו בהצלחה\n")
#     except Exception as e:
#         print(f"[CRITICAL] Failed to initialize agents: {e}")
#         return None

#     # Step 3: Run each agent
#     agent_reports = []
#     for idx, agent in enumerate(agents):
#         print(f"[RUNNING] {agent.name}...")
        
#         if status_callback:
#             status_callback(f"בדיקה עם {agent.name}...")
        
#         try:
#             # Rate limiting to avoid API quota issues
#             if idx > 0:
#                 print("⏳ ממתין 3 שניות לפני הסוכן הבא...")
#                 time.sleep(3)
            
#             # Prepare incident data for agent
#             input_text = f"אירוע: {incident.description}\nסימפטומים: {', '.join(incident.symptoms)}"
            
#             # Invoke agent
#             result = agent.invoke({"input": input_text})
#             agent_reports.append((agent.name, result["output"]))
#             print(f"✓ {agent.name} סיים בהצלחה\n")
        
#         except Exception as e:
#             print(f"✗ {agent.name} נכשל: {str(e)[:60]}")
#             agent_reports.append((agent.name, f"שגיאה: לא ניתן לבצע ניתוח"))

#     # Step 4: Generate CTO summary
#     print("[RUNNING] מייצר סיכום CTO...")
    
#     if status_callback:
#         status_callback("מייצר סיכום מנהלים...")
    
#     # Wait before CTO summary
#     time.sleep(2)
    
#     llm = get_llm_with_retry()
#     cto_summary = ""
    
#     if llm:
#         try:
#             cto_prompt = f"""אתה ה-CTO של החברה.
            
# אירוע: {incident.type} (חומרה: {incident.severity})
# תיאור: {incident.description}

# דוחות הצוותים:
# """
#             for name, report in agent_reports:
#                 cto_prompt += f"\n{name}:\n{report}\n"
            
#             cto_prompt += """
# נתח את המצב כמנהל וכתוב בעברית בלבד:

# 1. **סיכום הפגיעה:** (תיאור קצר של ההשפעה)
# 2. **ממצאים עיקריים:** (רשימת הנקודות החשובות מכל צוות)
# 3. **תוכנית פעולה:** (צעדים구体יים בדיוק זה לעשות)
# 4. **סדר עדיפויות:** (מה צריך להיעשות תחילה)
# """
            
#             print("🤖 קורא ל-Gemini AI...")
#             response = llm.invoke(cto_prompt)
#             cto_summary = response.content if hasattr(response, 'content') else str(response)
#             print("✓ סיכום CTO הוכן בהצלחה")
        
#         except Exception as e:
#             print(f"⚠️  שגיאה ב-LLM: {str(e)[:60]}, using fallback...")
#             cto_summary = _generate_cto_fallback(incident, agent_reports)
#     else:
#         print("⚠️  מערכת ה-AI לא זמינה, משתמש בתוכנית ברירת מחדל...")
#         cto_summary = _generate_cto_fallback(incident, agent_reports)

#     # Step 5: Prepare final report
#     report_data = {
#         "incident": {
#             "type": incident.type,
#             "severity": incident.severity,
#             "description": incident.description,
#             "symptoms": incident.symptoms
#         },
#         "agent_reports": agent_reports,
#         "cto_summary": cto_summary,
#         "timestamp": time.strftime('%Y-%m-%d %H:%M:%S')
#     }

#     print("\n" + "="*60)
#     print("✅ הסימולציה הושלמה בהצלחה!")
#     print("="*60 + "\n")

#     return report_data if return_report else None


# def _generate_cto_fallback(incident, agent_reports):
#     """Generate fallback CTO summary when AI is unavailable."""
#     findings = "\n".join([f"- {name}: {report[:100]}..." for name, report in agent_reports])
    
#     return f"""
# === סיכום מנהלים (CTO) ===

# **סוג אירוע:** {incident.type}
# **רמת חומרה:** {incident.severity.upper()}

# **סיכום הפגיעה:**
# {incident.description}

# **ממצאים עיקריים:**
# {findings}

# **תוכנית פעולה:**
# 1. התקנת צוות התגובה (DevOps, Backend, Security)
# 2. הפעלת הנוהלים המוגדרים מראש
# 3. ניטור צמוד של ביצועי המערכת
# 4. תיעוד מפורט של כל הצעדים

# **סדר עדיפויות:**
# 1. מיידי: בודד מערכות מושפעות
# 2. קצר טווח: בדיקה וניתוח שורש
# 3. בינוני: תיקון ויישום פתרון
# 4. ארוך טווח: מניעת חזרה על האירוע

# **הערות חשובות:**
# - המערכת פועלת כעת ללא מודל AI בגלל מגבלות API
# - כל דוח נמסר בהתבסס על כלים טכניים בלבד
# - מומלץ לבדוק את מצב ה-API של Google Gemini

# **סטטוס:** UNDER INVESTIGATION
# **זמן דוח:** {time.strftime('%Y-%m-%d %H:%M:%S')}
# """

import os
import time
from dotenv import load_dotenv
from events import EventGenerator
import agents as agents_module
from agents import get_all_agents, get_llm_with_retry, _invoke_with_retry

def orchestrate_incident(event=None, return_report=False, status_callback=None):
    load_dotenv()
    # Initialize variables
    cto_summary = "לא ניתן היה ליצור סיכום עקב שגיאה טכנית."
    agent_reports = []
    
    try:
        # Step 1: Generate incident
        print("\n" + "="*60)
        print("🚨 מערכת ניהול אירועים - התחלת סימולציה")
        print("="*60)
        
        event_gen = EventGenerator()
        incident = event if event is not None else event_gen.get_random_event()
        print(f"📌 סוג אירוע: {incident.type}")
        print(f"📋 תיאור: {incident.description}")
        print(f"⚠️  חומרה: {incident.severity.upper()}\n")
        
        # Step 2: Initialize agents
        if status_callback:
            status_callback("מאתחל סוכני AI...")
        agent_list = get_all_agents()
        print("✓ סוכנים אותחלו בהצלחה\n")

        # Step 3: Run each agent with significant delays to respect API rate limits
        for idx, agent in enumerate(agent_list):
            try:
                if status_callback:
                    status_callback(f"בדיקה עם {agent.name}...")
                
                print(f"[RUNNING] {agent.name}...")
                
                # Add substantial delay between agents to avoid rate limiting
                if idx > 0:
                    wait_time = 30  # Increased from 20 to 30 seconds
                    print(f"⏳ ממתין {wait_time} שניות להימנע מ-API exhaustion...")
                    if status_callback:
                        status_callback(f"⏳ ממתין {wait_time}s לפני {agent.name}...")
                    # Use smaller increments to keep UI responsive
                    for i in range(wait_time):
                        time.sleep(1)

                input_text = f"אירוע: {incident.description}\nסימפטומים: {', '.join(incident.symptoms)}"
                result = agent.invoke({"input": input_text})
                agent_reports.append((agent.name, result["output"]))
                print(f"✓ {agent.name} סיים בהצלחה\n")

            except Exception as agent_err:
                print(f"🔴 שגיאה בסוכן {agent.name}: {str(agent_err)[:60]}")
                agent_reports.append((agent.name, "ניתוח הסוכן נכשל עקב שגיאת תקשורת."))

        # Step 4: Generate CTO summary 
        print("[RUNNING] מייצר סיכום CTO...")
        if status_callback:
            status_callback("מייצר סיכום מנהלים...")
        
        # Wait substantially before CTO summary to let API quota recover
        print("⏳ ממתין 15 שניות לפני סיכום CTO (אפשרות ל-API recovery)...")
        time.sleep(15)
        
        llm = get_llm_with_retry()
        
        if llm:
            try:
                reports_text = "\n".join([f"{name}:\n{report}" for name, report in agent_reports])
                cto_prompt = f"""אתה ה-CTO של החברה.
                
אירוע: {incident.type} (חומרה: {incident.severity})
תיאור: {incident.description}

דוחות הצוותים:
{reports_text}

נתח את המצב כמנהל וכתוב בעברית בלבד:

1. **סיכום הפגיעה:** (תיאור קצר של ההשפעה)
2. **ממצאים עיקריים:** (רשימת הנקודות החשובות מכל צוות)
3. **תוכנית פעולה:** (צעדים구체יים לעשות)
4. **סדר עדיפויות:** (מה צריך להיעשות תחילה)"""
                
                print("🤖 קורא ל-AI...")
                cto_summary = _invoke_with_retry(llm, cto_prompt, max_retries=2)
                
                if cto_summary is None:
                    print("⚠️  LLM unavailable, using fallback...")
                    cto_summary = _generate_cto_fallback(incident, agent_reports)
                else:
                    print("✓ סיכום CTO הוכן בהצלחה")
                    
            except Exception as cto_err:
                print(f"🔴 שגיאה בסיכום CTO: {str(cto_err)[:60]}")
                cto_summary = _generate_cto_fallback(incident, agent_reports)
        else:
            print("⚠️  LLM not available, using fallback summary...")
            cto_summary = _generate_cto_fallback(incident, agent_reports)

        # Step 5: Prepare final report
        report_data = {
            "incident": {
                "type": incident.type,
                "severity": incident.severity,
                "description": incident.description,
                "symptoms": incident.symptoms
            },
            "agent_reports": agent_reports,
            "cto_summary": cto_summary,
            "ai_provider": getattr(agents_module, '_api_provider', 'unknown'),
            "timestamp": time.strftime('%Y-%m-%d %H:%M:%S')
        }

        print("\n" + "="*60)
        print("✅ הסימולציה הושלמה בהצלחה!")
        print("="*60 + "\n")

        return report_data if return_report else None
        
    except Exception as global_err:
        print(f"🔴 שגיאה קריטית ב-Orchestrator: {str(global_err)[:60]}")
        return None


def _generate_cto_fallback(incident, agent_reports):
    """Generate fallback CTO summary when AI is unavailable."""
    findings = "\n".join([f"- {name}: {report[:100]}..." for name, report in agent_reports])
    
    return f"""
=== סיכום מנהלים (CTO) ===

**סוג אירוע:** {incident.type}
**רמת חומרה:** {incident.severity.upper()}

**סיכום הפגיעה:**
{incident.description}

**ממצאים עיקריים:**
{findings}

**תוכנית פעולה:**
1. התקנת צוות התגובה (DevOps, Backend, Security)
2. הפעלת הנוהלים המוגדרים מראש
3. ניטור צמוד של ביצועי המערכת
4. תיעוד מפורט של כל הצעדים

**סדר עדיפויות:**
1. מיידי: בודד מערכות מושפעות
2. קצר טווח: בדיקה וניתוח שורש
3. בינוני: תיקון ויישום פתרון
4. ארוך טווח: מניעת חזרה על האירוע

**הערות חשובות:**
- המערכת פועלת כעת עם מגבלות API
- כל דוח נמסר בהתבסס על כלים טכניים וניתוחי Fallback
- מומלץ לעדכן את ה-API key ל-paid plan כדי לתמוך בעומסים גדולים יותר

**סטטוס:** UNDER INVESTIGATION
**זמן דוח:** {time.strftime('%Y-%m-%d %H:%M:%S')}
"""
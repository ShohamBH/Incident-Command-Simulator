# import os
# import time
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
# from tools import analyze_logs, check_system_metrics, restart_service, send_incident_report

# load_dotenv()

# def get_llm_with_retry(max_retries=3):
#     """initialize Gemini LLM with retry logic and model fallback."""
#     api_key = os.getenv("GEMINI_API_KEY")
#     if not api_key:
#         print("[ERROR] GEMINI_API_KEY not found!")
#         return None

#     # Try models in order of preference
#     models = ["gemini-pro", "gemini-1.5-pro", "gemini-1.5-flash"]
    
#     for model_name in models:
#         for attempt in range(max_retries):
#             try:
#                 print(f"[INFO] Trying {model_name} (attempt {attempt+1}/{max_retries})...")
#                 llm = ChatGoogleGenerativeAI(
#                     model=model_name,
#                     google_api_key=api_key,
#                     temperature=0.7,
#                     convert_system_message_to_human=True,
#                     max_retries=2,
#                     timeout=60
#                 )
#                 print(f"[SUCCESS] ✓ {model_name} initialized!")
#                 return llm
#             except Exception as e:
#                 error_msg = str(e)
#                 if "404" in error_msg or "NOT_FOUND" in error_msg or "MODEL_NOT_FOUND" in error_msg:
#                     print(f"[WARNING] {model_name} not available (404)")
#                     break
#                 elif "429" in error_msg or "RESOURCE_EXHAUSTED" in error_msg:
#                     print(f"[CRITICAL] Quota exceeded!")
#                     return None
#                 else:
#                     if attempt < max_retries - 1:
#                         print(f"[RETRY] Attempt {attempt+1} failed, retrying...")
#                         time.sleep(2)
#                     else:
#                         print(f"[ERROR] {str(e)[:80]}")
    
#     print("[WARNING] All LLM models failed - using fallback responses")
#     return None


# class IntelligentAgent:
#     """Custom agent with tool execution and LLM analysis."""
    
#     def __init__(self, name, tools, llm):
#         self.name = name
#         self.tools = tools
#         self.llm = llm

#     def invoke(self, input_dict):
#         """Execute agent analysis."""
#         try:
#             incident = input_dict['input']
#             print(f"\n[{self.name}] Starting analysis...")
            
#             # Execute tools
#             tool_results = self._execute_tools()
            
#             # If LLM is available, use it; otherwise use fallback
#             if self.llm:
#                 analysis_prompt = f"""אתה {self.name} בחברה.
            
# אירוע טכנולוגי:
# {incident}

# תוצאות הבדיקות:
# {self._format_tool_results(tool_results)}

# נתח את המצב בעברית בפורמט:
# **ניתוח סיבת שורש:**
# [נתח את הבעיה]

# **השפעה:**
# [תן הערכת השפעה]

# **פעולה מומלצת:**
# [מה צריך לעשות]"""
                
#                 try:
#                     print(f"[{self.name}] Requesting analysis from AI...")
#                     response = self.llm.invoke(analysis_prompt)
#                     output = response.content if hasattr(response, 'content') else str(response)
#                     print(f"[{self.name}] ✓ Analysis complete!")
#                     return {"output": output}
#                 except Exception as llm_error:
#                     print(f"[{self.name}] LLM failed: {str(llm_error)[:60]}, using fallback...")
#                     return {"output": self._fallback_analysis(tool_results)}
#             else:
#                 print(f"[{self.name}] LLM not available, using fallback...")
#                 return {"output": self._fallback_analysis(tool_results)}
            
#         except Exception as e:
#             print(f"[{self.name}] ERROR: {str(e)[:80]}")
#             return {"output": self._fallback_analysis({})}

#     def _execute_tools(self):
#         """Execute available tools."""
#         results = {}
#         for tool in self.tools:
#             tool_name = getattr(tool, 'name', 'unknown')
#             try:
#                 if 'restart' in tool_name.lower() or 'service' in tool_name.lower():
#                     result = tool("production_service")
#                 else:
#                     result = tool()
#                 results[tool_name] = str(result)
#                 print(f"[{self.name}] ✓ {tool_name}: OK")
#             except Exception as e:
#                 results[tool_name] = f"Error: {str(e)[:50]}"
#                 print(f"[{self.name}] ✗ {tool_name}: {str(e)[:30]}")
#         return results

#     def _format_tool_results(self, results):
#         """Format tool results for analysis."""
#         if not results:
#             return "לא הופעלו בדיקות."
#         return "\n".join([f"- {k}: {v}" for k, v in results.items()])

#     def _fallback_analysis(self, tool_results=None):
#         """Fallback response when LLM is unavailable."""
#         if tool_results is None:
#             tool_results = {}
        
#         tool_info = "\n".join([f"- {k}: {v}" for k, v in tool_results.items()]) if tool_results else "לא בוצעו בדיקות"
        
#         responses = {
#             "סוכן DevOps": f"""**ניתוח סיבת שורש:**
# בעיה בתשתית רשתית או שרתים.
# תוצאות הבדיקות: {tool_info}

# **השפעה:**
# - זמינות המערכת עלולה להיות מושפעת
# - יכול להיות הפסד זמנות

# **פעולה מומלצת:**
# 1. בדוק קישוריות רשת
# 2. בדוק מצב השרתים הגופניים
# 3. אתחל שירותים במידת הצורך""",
            
#             "סוכן Backend": f"""**ניתוח סיבת שורש:**
# שגיאה אפשרית בקוד באפליקציה או במסד הנתונים.
# תוצאות הבדיקות: {tool_info}

# **השפעה:**
# - ביצועי האפליקציה עלולים להיפגע
# - יכול להיות עיכוב בעיבוד בקשות

# **פעולה מומלצת:**
# 1. בדוק את הדוחות של שגיאות בקוד
# 2. בדוק מצב מסד הנתונים
# 3. סקור את הפריסות האחרונות""",
            
#             "סוכן Security": f"""**ניתוח סיבת שורש:**
# איום אבטחה פוטנציאלי או חדירה חשודה.
# תוצאות הבדיקות: {tool_info}

# **השפעה:**
# - שלמות הנתונים בסכנה
# - עלול להיות הפרה של פרטיות

# **פעולה מומלצת:**
# 1. בודד מערכות חשודות
# 2. הפעל ניטור מוגבר
# 3. בדוק לוגים של גישה"""
#         }
#         return responses.get(self.name, "שגיאה בניתוח")


# def get_all_agents():
#     """Initialize and return all three agents."""
#     llm = get_llm_with_retry()
    
#     if llm is None:
#         print("[WARNING] LLM not available - agents will use fallback responses")
    
#     devops_tools = [check_system_metrics, restart_service]
#     backend_tools = [analyze_logs, check_system_metrics]
#     security_tools = [analyze_logs, send_incident_report]
    
#     devops_agent = IntelligentAgent("סוכן DevOps", devops_tools, llm)
#     backend_agent = IntelligentAgent("סוכן Backend", backend_tools, llm)
#     security_agent = IntelligentAgent("סוכן Security", security_tools, llm)
    
#     return [devops_agent, backend_agent, security_agent]


import os
import time
import streamlit as st
from dotenv import load_dotenv
import hashlib
import json
from langchain_google_genai import ChatGoogleGenerativeAI
from tools import analyze_logs, check_system_metrics, restart_service, send_incident_report

load_dotenv()
print(f"DEBUG: Using API Key: {os.getenv('GEMINI_API_KEY')}")

# Response cache to reduce API calls
_response_cache = {}
# Global API provider tracker
_api_provider = "unknown"
_quota_exhausted = {"gemini": False, "openai": False, "claude": False}

class MockLLM:
    """Fallback LLM that generates intelligent responses without API calls"""
    def __init__(self):
        self.incident_templates = {
            "network": {
                "devops": """**🔍 סיבת שורש:** בעיה בתשתית הרשת - switch ראשי כשל.""",
                "backend": """**🔍 סיבת שורש:** ירידת שרת ראשי או בעיה בחיבור הרשת.""",
                "security": """**🔍 סיבת שורש:** אפשרות של DDoS attack או חסימת firewall."""
            },
            "disk": {
                "devops": """**🔍 סיבת שורש:** כשל בדיסק פיזי במערכת האחסון.""",
                "backend": """**🔍 סיבת שורש:** טריגר בביצועי מסד הנתונים או I/O bottleneck.""",
                "security": """**🔍 סיבת שורש:** סימפטומים של ransomware או כתיבה לא מורשית."""
            },
            "default": {
                "devops": """**🔍 סיבת שורש:** בעיה כללית בתשתית.""",
                "backend": """**🔍 סיבת שורש:** בעיה בתהליכי backend.""",
                "security": """**🔍 סיבת שורש:** סימן אפשרי לאיום אבטחה."""
            }
        }
    
    def _get_incident_type(self, prompt):
        prompt_lower = prompt.lower()
        if "network" in prompt_lower: return "network"
        if "disk" in prompt_lower: return "disk"
        return "default"
    
    def _get_agent_type(self, prompt):
        if "devops" in prompt.lower(): return "devops"
        if "backend" in prompt.lower(): return "backend"
        if "security" in prompt.lower(): return "security"
        return "devops"
    
    def invoke(self, prompt):
        """גרסה פשוטה של invoke לשימוש כ-fallback ללא קריאות API"""
        incident_type = self._get_incident_type(prompt)
        agent_type = self._get_agent_type(prompt)
        template = self.incident_templates.get(incident_type, self.incident_templates["default"])
        response_text = template.get(agent_type, template["devops"])
        labeled_response = f"🤖 **[Mock Analysis]** \n{response_text}"
        return type('obj', (object,), {'content': labeled_response})()

def get_llm_with_retry():
    """אתחול ה-LLM עם ניסיונות מעבר בין ספקים שונים - Gemini בעדיפות ראשונה"""
    global _api_provider, _quota_exhausted

    # 1. ניסיון ראשון: Gemini (עדיפות גבוהה)
    gemini_key = os.getenv("GEMINI_API_KEY")
    if gemini_key and not _quota_exhausted.get("gemini"):
        try:
            print("[INFO] Initializing Gemini LLM (Priority: 1)...")
            llm = ChatGoogleGenerativeAI(
                model="gemini-flash-latest",
                google_api_key=gemini_key,
                temperature=0.7,
                safety_settings={
                    "HARM_CATEGORY_HARASSMENT": "BLOCK_NONE",
                    "HARM_CATEGORY_HATE_SPEECH": "BLOCK_NONE",
                    "HARM_CATEGORY_SEXUALLY_EXPLICIT": "BLOCK_NONE",
                    "HARM_CATEGORY_DANGEROUS_CONTENT": "BLOCK_NONE",
                }
            )
            _api_provider = "Gemini"
            print("[SUCCESS] Gemini initialized successfully!")
            return llm
        except Exception as e:
            print(f"🟡 Gemini failed: {str(e)[:50]}")
            _quota_exhausted["gemini"] = True

    # 2. ניסיון שני: OpenAI (עדיפות שנייה)
    try:
        from langchain_openai import ChatOpenAI
        openai_key = os.getenv("OPENAI_API_KEY")
        if openai_key and not _quota_exhausted.get("openai"):
            print("[INFO] Initializing OpenAI LLM (Priority: 2)...")
            llm = ChatOpenAI(model="gpt-3.5-turbo", api_key=openai_key, temperature=0.7)
            _api_provider = "OpenAI"
            print("[SUCCESS] OpenAI initialized successfully!")
            return llm
    except Exception as e:
        print(f"🟡 OpenAI failed: {str(e)[:50]}")
        _quota_exhausted["openai"] = True

    # 3. ניסיון שלישי: Claude (עדיפות שלישית)
    try:
        from langchain_anthropic import ChatAnthropic
        claude_key = os.getenv("ANTHROPIC_API_KEY")
        if claude_key and not _quota_exhausted.get("claude"):
            print("[INFO] Initializing Claude LLM (Priority: 3)...")
            llm = ChatAnthropic(model="claude-3-haiku-20240307", api_key=claude_key, temperature=0.7)
            _api_provider = "Claude"
            print("[SUCCESS] Claude initialized successfully!")
            return llm
    except Exception as e:
        print(f"🟡 Claude failed: {str(e)[:50]}")
        _quota_exhausted["claude"] = True

    # fallback
    print("[WARNING] All primary LLM providers failed - using Mock LLM fallback")
    _api_provider = "Mock LLM"
    return MockLLM()

def _get_cache_key(text):
    return hashlib.md5(text.encode()).hexdigest()

def _cache_response(prompt, response):
    _response_cache[_get_cache_key(prompt)] = response

def _get_cached_response(prompt):
    return _response_cache.get(_get_cache_key(prompt))

def _invoke_with_retry(llm, prompt, max_retries=2):
    global _api_provider, _quota_exhausted
    
    cached = _get_cached_response(prompt)
    if cached: return cached
    
    if isinstance(llm, MockLLM):
        print(f"[MOCK] Using MockLLM - returning hardcoded response")
        response = llm.invoke(prompt)
        output = response.content
        _cache_response(prompt, output)
        return output

    print(f"[INVOKE] Using {_api_provider} with max_retries={max_retries}")
    for attempt in range(max_retries):
        try:
            print(f"[ATTEMPT {attempt+1}] Calling {_api_provider} API...")
            response = llm.invoke(prompt)
            output = response.content if hasattr(response, 'content') else str(response)
            print(f"[SUCCESS] Got response from {_api_provider}: {len(output)} chars")
            _cache_response(prompt, output)
            return output
        except Exception as e:
            error_str = str(e)
            print(f"[ERROR] {_api_provider} failed: {error_str[:100]}")
            if "429" in error_str or "quota" in error_str.lower() or "resource_exhausted" in error_str.lower():
                print(f"[QUOTA] {_api_provider} quota exceeded, trying next provider...")
                _quota_exhausted[_api_provider.lower().split()[0]] = True
                new_llm = get_llm_with_retry()
                return _invoke_with_retry(new_llm, prompt, max_retries=1)
            if attempt < max_retries - 1:
                wait_time = 2 ** (attempt + 1)
                print(f"[RETRY] Waiting {wait_time}s before retry {attempt+2}...")
                time.sleep(wait_time)
            else:
                print(f"[FALLBACK] All retries exhausted, falling back to MockLLM")
    
    print(f"[FINAL] Using MockLLM as last resort")
    return _invoke_with_retry(MockLLM(), prompt, max_retries=0)

class IntelligentAgent:
    def __init__(self, name, tools, llm):
        self.name = name
        self.tools = tools
        self.llm = llm

    def invoke(self, input_data):
        """ניתוח אירוע באמצעות הכלים וה-LLM"""
        # טיפול בקלט - מילון או מחרוזת
        if isinstance(input_data, dict):
            incident = input_data.get('input', 'Unknown Incident')
        else:
            incident = str(input_data)
            
        tool_results = self._execute_tools()
        formatted_tools = self._format_tool_results(tool_results)
        
        # בניית פרומפט מותאם אישית לכל סוג סוכן
        prompts = {
            "סוכן DevOps": f"""
                אתה מומחה DevOps ו-SRE בכיר. תפקידך לנתח את יציבות התשתית.
                אירוע: {incident}
                ממצאי הכלים: {formatted_tools}
                משימה: קבע אם הבעיה היא ב-Resource או ב-Service שקרס, הצע פקודת CLI לתיקון, ונסח בעברית מקצועית.
            """,
            "סוכן Backend": f"""
                אתה ארכיטקט Backend מומחה. נתח את זרימת הנתונים והלוגים.
                אירוע: {incident}
                ממצאי הכלים: {formatted_tools}
                משימה: זהה חריגות (Exceptions), הסבר את השפעת הבאג על המערכת והמלץ על תיקון קוד. נסח בעברית טכנית.
            """,
            "סוכן Security": f"""
                אתה אנליסט SOC בכיר. חפש סימנים למתקפה או פגיעות.
                אירוע: {incident}
                ממצאי הכלים: {formatted_tools}
                משימה: זהה דפוסי חדירה, הערך רמת סיכון והגדר פעולת מניעה מיידית. נסח בעברית מקצועית.
            """
        }

#         # בתוך agents.py - בתוך הדיקשנרי prompts
# prompts = {
#     "סוכן DevOps": f"""
#         נתח בקצרה: {incident}
#         ממצאי כלים: {formatted_tools}
#         פלט נדרש (עברית):
#         - **סיבת שורש:** (שורה אחת)
#         - **תיקון טכני:** (פקודת CLI או פעולה)
#         אל תוסיף הקדמות.
#     """,
#     "סוכן Backend": f"""
#         נתח בקצרה: {incident}
#         ממצאי כלים: {formatted_tools}
#         פלט נדרש (עברית):
#         - **אבחנה:** (מה נשבר בקוד)
#         - **המלצה:** (פעולה לתיקון)
#         אל תוסיף הקדמות.
#     """,
#     "סוכן Security": f"""
#         נתח בקצרה: {incident}
#         ממצאי כלים: {formatted_tools}
#         פלט נדרש (עברית):
#         - **רמת סיכון:** (High/Medium/Low)
#         - **פעולת מניעה:** (שורה אחת)
#         אל תוסיף הקדמות.
#     """
# }

        final_prompt = prompts.get(self.name, f"אתה {self.name}. נתח את האירוע: {incident} על בסיס הממצאים: {formatted_tools}")
        
        output = _invoke_with_retry(self.llm, final_prompt)
        return {"output": output if output else self._fallback_analysis(tool_results)}

    def _execute_tools(self):
        results = {}
        for tool in self.tools:
            t_name = getattr(tool, 'name', str(tool))
            try:
                res = tool.run("service_main") if "analyze" in t_name else tool.run({})
                results[t_name] = str(res)
            except Exception as e:
                results[t_name] = f"Error: {e}"
        return results

    def _format_tool_results(self, results):
        return "\n".join([f"- {k}: {v}" for k, v in results.items()])

    def _fallback_analysis(self, tool_results):
        return f"### 🛠️ ממצאים (מצב גיבוי)\n{self._format_tool_results(tool_results)}"

def get_all_agents():
    llm = get_llm_with_retry()
    return [
        IntelligentAgent("סוכן DevOps", [check_system_metrics, restart_service], llm),
        IntelligentAgent("סוכן Backend", [analyze_logs, check_system_metrics], llm),
        IntelligentAgent("סוכן Security", [analyze_logs, send_incident_report], llm)
    ]
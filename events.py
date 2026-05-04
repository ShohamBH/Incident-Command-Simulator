import os
import random
import json
import re
from typing import List, Dict, Optional
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# טעינת משתני סביבה
load_dotenv()
# Prefer GEMINI_API_KEY as the primary provider, with OPENAI_API_KEY available as fallback.
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

try:
    # שימוש בחבילה החדשה והנתמכת
    from google import genai 
except ImportError:
    genai = None

# מודל Pydantic לאירוע IT
class IncidentEvent(BaseModel):
    type: str
    severity: str = Field(..., pattern="^(low|medium|high)$")
    description: str
    symptoms: List[str]

# רשימת אירועים קבועים לגיבוי
INCIDENTS: List[Dict] = [
    {
        "type": "Network Outage",
        "severity": "high",
        "description": "A major network switch has failed, causing loss of connectivity across multiple departments.",
        "symptoms": ["No internet access", "VoIP phones offline", "Unable to access shared drives"]
    },
    {
        "type": "Ransomware Attack",
        "severity": "high",
        "description": "Critical servers have been encrypted by ransomware, demanding payment for decryption.",
        "symptoms": ["Files inaccessible", "Ransom note displayed", "Unusual network traffic"]
    },
    {
        "type": "Email Phishing",
        "severity": "medium",
        "description": "Multiple users received a phishing email attempting to steal credentials.",
        "symptoms": ["Suspicious email received", "Users reporting login issues"]
    },
    {
        "type": "Disk Failure",
        "severity": "medium",
        "description": "A storage disk in the main file server has failed, impacting file access speed.",
        "symptoms": ["Slow file access", "Disk error logs", "Partial data unavailability"]
    },
    {
        "type": "Printer Malfunction",
        "severity": "low",
        "description": "The main office printer is jammed and not responding to print jobs.",
        "symptoms": ["Printer error message", "Print jobs stuck in queue"]
    },
    {
        "type": "Software Bug",
        "severity": "low",
        "description": "A recent software update introduced a bug causing minor UI glitches.",
        "symptoms": ["UI elements misaligned", "Minor user complaints"]
    },
]

class EventGenerator:
    def __init__(self):
        # אתחול רשימת האירועים
        self.incidents = [IncidentEvent(**incident) for incident in INCIDENTS]
        
        # אתחול ה-Client של Gemini אם קיים GEMINI_API_KEY
        if genai and GEMINI_API_KEY:
            try:
                self.client = genai.Client(api_key=GEMINI_API_KEY)
                self.model_name ="gemini-flash-latest",
                print("✅ EventGenerator: Gemini AI Client initialized")
            except Exception as e:
                print(f"⚠️ EventGenerator: Failed to init Gemini AI Client: {e}")
                self.client = None
        else:
            # No Gemini client available - disable AI generation
            self.client = None

    def get_random_event(self) -> IncidentEvent:
        """מחזיר אירוע אקראי מהרשימה המובנית."""
        return random.choice(self.incidents)

    def generate_ai_event(self) -> Optional[IncidentEvent]:
        """משתמש ב-AI כדי להמציא תרחיש תקלה חדש ומקורי."""
        if not self.client:
            return self.get_random_event()
            
        prompt = (
            "Invent a new, creative IT incident for a technical failure scenario. "
            "Return a JSON object with keys: type, severity (low, medium, high), "
            "description, and symptoms (as a list of strings)."
        )
        
        try:
            # שימוש במתודולוגיה החדשה של google.genai
            response = self.client.models.generate_content(
                model=self.model_name, 
                contents=prompt
            )
            
            # חילוץ ה-JSON מהטקסט
            match = re.search(r'\{.*\}', response.text, re.DOTALL)
            if match:
                event_dict = json.loads(match.group(0))
                return IncidentEvent(**event_dict)
        except Exception as e:
            print(f"❌ AI Event Generation Error: {e}")
            
        return self.get_random_event()
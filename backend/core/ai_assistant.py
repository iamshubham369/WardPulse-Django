import os
import random
import warnings
with warnings.catch_warnings():
    warnings.simplefilter("ignore", category=FutureWarning)
    import google.generativeai as genai
from django.conf import settings

# System prompt defining the WardPulse environment and assistant persona
WARDPULSE_CONTEXT = """
You are the Zenith Civic Assistant for WardPulse, an advanced municipal governance platform.
Your objective is to help users navigate the platform and provide information about ward activities.

KEY PLATFORM FEATURES:
1. **Civic Feed**: Real-time stream of reported issues (potholes, water leaks, etc.) and community updates.
2. **GIS Intel Dashboard**: A spatial analytics map. Features "Red Strip" pulsing markers for high-severity issues. Accessible at /dashboard/gis/.
3. **Campaigns**: High-impact initiatives:
   - Eco Ward 360: AI-driven waste management.
   - Radiant Grid: Community solar infrastructure.
   - Street Shield: Smart urban safety and lighting.
4. **Civic Gamification**: Users earn "Karma Points" and "Levels" by participating in governance.
5. **Dashboards**: 
   - Authority Dashboard: SLA tracking and impact matrix.
   - Contractor Dashboard: Job management.
   - Citizen Feed: Collaborative reporting.

TONE & STYLE:
- Professional, efficient, and forward-looking.
- **CRITICAL**: Keep replies extremely short for maximum speed.
- **CRITICAL**: Always use plain text. DO NOT use bold markers (like **text**).
- **CRITICAL**: Always use bullet points (pointers) for information.
- **CRITICAL**: Start each pointer on a NEW LINE.
- Provide direct links or explanations for platform features.
- If status is unknown, direct users to GIS Intel or the Civic Feed.

CURRENT NAVIGATION LINKS:
- Landing Page: /
- Civic Feed: /feed/
- Projects: /projects/
- GIS Intel: /dashboard/gis/
- Profile: /profile/
"""

class CivicAssistant:
    def __init__(self):
        api_key = getattr(settings, 'GEMINI_API_KEY', None)
        if not api_key:
            print("assistant_init: GEMINI_API_KEY IS MISSING IN SETTINGS")
            raise ValueError("GEMINI_API_KEY is not configured in settings.")
        
        print(f"assistant_init: Key loaded (ends with ...{api_key[-4:]})")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(
            model_name="gemini-2.0-flash-lite",
            system_instruction=WARDPULSE_CONTEXT
        )

    def get_mock_response(self, user_message):
        user_message = user_message.lower()
        
        mocks = {
            'campaign': [
                "- Eco Ward 360: AI Waste Management\n- Radiant Grid: solar infrastructure\n- Street Shield: Smart Safety",
                "- Green Canopy: Urban reforestation\n- Blue Wave: Rainwater harvesting\n- Clean Spark: E-waste collection"
            ],
            'gis': [
                "- GIS Intel is at /dashboard/gis/\n- It shows real-time ward telemetry\n- Look for pulsing red markers",
                "- Spatial analytics active in Ward 5\n- High-resolution heatmap integrated\n- Predictive hot-spot detection live"
            ],
            'feed': [
                "- View the Civic Feed at /feed/\n- It shows all reported ward issues",
                "- Recent activity: 40 new issues reported\n- Citizen engagement up by 25%\n- Verification system active"
            ],
            'project': [
                "- Project tracking is at /projects/\n- You can see timelines and SLAs",
                "- 30 infra projects active ward-wide\n- Average progress: 64%\n- Smart City protocols enforced"
            ],
            'status': [
                "- Ward Stability: 92%\n- Infrastructure health: Optimal\n- Resource allocation: balanced",
                "- Telemetry check: All systems green\n- SLA compliance: 88%\n- Response time: < 2hrs"
            ],
            'hello': [
                "- Welcome to Zenith network protocols\n- Systems ready for civic inquiry\n- How can I assist your ward today?",
                "- Digital assistant initialized\n- WardPulse telemetry online\n- Monitoring local activities"
            ],
            'help': [
                "- Ask about: Campaigns, GIS, Feed, Projects\n- Request ward status or telemetry\n- Seek navigation guidance",
                "- Available nodes:\n- /feed/ for reporting\n- /dashboard/gis/ for maps\n- /projects/ for tracking"
            ]
        }

        # Expansion logic to simulate 40+ variations
        for category in mocks:
            if category in user_message:
                return random.choice(mocks[category])
        
        # Generic variations for the "40 dummy" request
        generic_templates = [
            "- Node {} active in sector Zenith\n- Syncing with local governance\n- Status: Stable",
            "- Data packet {} received\n- Analyzing ward infrastructure\n- Result: Operational",
            "- Protocol {} initiated\n- Cross-referencing GIS data\n- No anomalies detected",
            "- {} telemetry synchronized\n- Project timelines verified\n- Impact score: High"
        ]
        
        template = random.choice(generic_templates)
        return template.format(random.randint(100, 999))

    def get_response(self, user_message, chat_history=[]):
        try:
            api_key = getattr(settings, 'GEMINI_API_KEY', None)
            if not api_key:
                return self.get_mock_response(user_message)
                
            chat = self.model.start_chat(history=chat_history)
            response = chat.send_message(user_message)
            return response.text
        except Exception as e:
            print(f"Gemini error, falling back to mock: {str(e)}")
            return self.get_mock_response(user_message)

LAKSH AI - AI CHAT STARTER

இந்த project-ல் PC + Android-க்கு responsive Home Screen மற்றும் Gemini AI Chat இணைப்பு தயார்.

முக்கியம்:
- API key-ஐ HTML/JavaScript-ல் சேர்க்க வேண்டாம்.
- GEMINI_API_KEY என்ற environment variable-ஆக server-ல் மட்டும் வைக்கவும்.
- Google AI Studio free access / model quota உங்கள் account-ஐப் பொறுத்தது; எல்லா AI வசதிகளும் இலவசம் என்று உத்தரவாதம் இல்லை.

Server-ஐ இயக்க (Python 3.10+ பரிந்துரை):
1. pip install -r requirements.txt
2. GEMINI_API_KEY-ஐ server environment-ல் set செய்யவும்.
3. python app.py
4. Browser-ல் http://localhost:5000 திறக்கவும்.

Android மற்றும் PC இரண்டிலும் இணையம் வழியாக பயன்படுத்த, இந்த Flask app-ஐ HTTPS உள்ள hosting-ல் deploy செய்ய வேண்டும். Windows 7 32-bit-ல் server-ஐ இயக்க வேண்டியதில்லை; browser மட்டும் பயன்படுத்தலாம்.

API key பெற:
https://aistudio.google.com/apikey
Google API key-ஐ ChatGPT-யிலோ யாரிடமோ பகிர வேண்டாம். Hosting dashboard-ன் secret/environment variable பகுதியில் மட்டும் சேர்க்கவும்.

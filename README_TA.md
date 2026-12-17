# ANU AI Companion

## முக்கியம்
இது Backend + Web UI தொடக்கத் திட்டம். Chat மற்றும் கோப்பு upload API உள்ளது. Audio/video call, உண்மையான பேசும் avatar, generated media, நிரந்தர cloud memory ஆகியவை இந்த பதிப்பில் இன்னும் இணைக்கப்படவில்லை. அவை தனி Live API / avatar / database சேவைகள் மற்றும் சோதனை தேவைப்படும்.

## இயக்குவது
1. Python 3.11+ நிறுவவும்.
2. `pip install -r requirements.txt`
3. `.env.example`-ஐ `.env` என நகலெடுத்து `GEMINI_API_KEY` அமைக்கவும்.
4. `uvicorn app:app --reload` இயக்கவும்.
5. Browser-ல் `http://127.0.0.1:8000` திறக்கவும்.

## Deploy
GitHub repository-க்கு கோப்புகளை upload செய்து Render-ல் New Web Service உருவாக்கவும். Build: `pip install -r requirements.txt`; Start: `uvicorn app:app --host 0.0.0.0 --port $PORT`. `GEMINI_API_KEY`-ஐ Render Environment-ல் Secret ஆக அமைக்கவும். API key-ஐ HTML அல்லது GitHub-ல் வைக்காதீர்கள்.

## பாதுகாப்பு
Public repository-ல் API keys, passwords அல்லது தனிப்பட்ட தகவல்களை upload செய்ய வேண்டாம். API usage-க்கு கட்டணம்/வரம்புகள் இருக்கலாம்.

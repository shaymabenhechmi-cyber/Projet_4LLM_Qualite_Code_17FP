# Projet DeepSeek — 17 FP (Python Flask + React)

## Structure
- backend_python/ : 17 fichiers Flask (un par FP)
- frontend_react/ : 17 composants React (un par FP)

## Lancer le backend
cd backend_python
pip install flask
python fp01_login_email.py

## Lancer le frontend
cd frontend_react
npm create vite@latest . -- --template react
npm install
npm run dev

## Correspondance FP
FP01 Login email | FP02 Login external | FP03 Register email
FP04 Register external | FP05 View account | FP06 Edit account
FP07 Delete account | FP08 View conversations | FP09 Create conversation
FP10 Rename conversation | FP11 Delete conversation | FP12 Get conversation
FP13 Generate response | FP14 Regenerate response | FP15 Share conversation
FP16 Get shared conversation | FP17 Add feedback

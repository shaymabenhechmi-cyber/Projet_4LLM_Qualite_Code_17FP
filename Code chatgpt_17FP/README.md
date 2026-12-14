# Chatbot mini-project — ChatGPT-only deliverable

This package contains a ChatGPT-generated implementation for the 17 functional processes (FP01–FP17) listed in the ISIMS Course 2 case study.

## Structure
- `backend/processes/`: one Python module per FP.
- `backend/store.py`: small in-memory repository and event logging helpers.
- `app.py`: Flask REST endpoints exposing the 17 processes.
- `frontend/src/`: React-side JavaScript API functions, one module per FP.
- `prompts/`: the tailored prompt used for each FP.
- `analysis/`: measurement protocol and limitations.

## Run the Python API
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
The API listens on `http://127.0.0.1:5000`.

## Important implementation limits
1. The repository is in memory: data disappears when the process restarts.
2. Password hashing uses SHA-256 only as a demo; replace with Argon2/bcrypt and proper authentication.
3. External OAuth is mocked by accepting a provider/token/profile; verify tokens with the provider in production.
4. FP13/FP14 use deterministic demo responses, not a real LLM API.
5. Share links use `example.invalid`; replace with a real public URL and add expiry/revocation controls.
6. This is educational starter code, not production-ready software.

## Frontend
The `frontend/src` files export async functions that call the Flask endpoints. Add them to a React/Vite app and set `VITE_API_BASE` if the API is hosted elsewhere.

## Reproducible quality analysis
The workbook includes ChatGPT-only prompt and COSMIC movement entries. CMP values are explicitly marked as estimates. Run a fixed-version static-analysis tool (e.g. Ruff for Python and ESLint for JavaScript), record the exact version/configuration/rules, review findings manually, then fill the code-smell count and density fields. Do not report generic linter warnings as ISO/IEC 5055 weaknesses.

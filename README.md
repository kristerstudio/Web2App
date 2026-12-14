# WebForge — reusable Website-to-Android-App generator

This is the **generator**, not an app tied to one website. Each request supplies a new URL, app name and package ID. GitHub Actions generates a fresh Android project and compiles a separate APK.

## Contents
- `frontend/index.html`: browser-based builder UI
- `backend/main.py`: FastAPI service that validates settings and triggers GitHub Actions
- `builder/generate_android.py`: creates a fresh Android project for each submitted config
- `.github/workflows/build-apk.yml`: cloud APK workflow

## A. Upload this project to GitHub
Upload the **contents** of this folder to the root of your GitHub repository on `main`. Do not upload this project as a ZIP inside the repository.

## B. Configure the GitHub token
Create a fine-grained personal access token limited to this repository with **Actions: Read and write** permission. Keep it private.

## C. Deploy the backend
Deploy the `backend` folder as a Python web service. Install packages from `backend/requirements.txt`. Start command:
`uvicorn main:app --host 0.0.0.0 --port $PORT`

Set environment variables on the backend host:
- `GH_OWNER`: your GitHub username/organization
- `GH_REPO`: this generator repository name
- `GH_TOKEN`: the fine-grained token
The backend folder is the service root. A Dockerfile is included.

## D. Use the builder
Open `frontend/index.html` in a browser. Enter your deployed backend URL, a website URL, app name, unique package ID, and features. Tap Generate Android APK.

The backend triggers GitHub Actions. Open the repository's Actions tab, open the latest build run, and download its APK from Artifacts.

## E. Generate another website app
Return to the builder, change the URL, app name and package ID, and submit again. Each run creates a separate APK artifact. No new repository is needed.

## MVP limitations
- Output is a **debug APK** for testing, not a Play Store-ready signed release.
- Push notifications are not implemented yet; they need Firebase Cloud Messaging and a notification source.
- Custom launcher icon upload is not implemented yet.
- WebView compatibility varies; sites can block embedding or downloads. This tool does not bypass login controls, DRM, CAPTCHAs, site restrictions or terms.
- No JavaScript-to-native bridge is exposed to arbitrary third-party sites.
- Add authentication, rate limiting, quotas, build tracking and cleanup before public use.
- Never put `GH_TOKEN` in frontend code or commit it to GitHub.

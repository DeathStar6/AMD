# Food & Health AI Assistant

A lightweight Flask-based web application that acts as an AI-powered food assistant using the Google Gemini API. Built for the "Food & Health App" competition.

## Features
- Analyzes food/meals based on health goals, budget, and dietary preferences.
- Provides a structured response: Health Score, Calories, Pros/Cons, Alternatives, Budget Options, and Health Tips tailored for Indian users.
- Clean, accessible, responsive frontend using basic HTML, CSS, and JS.
- <1MB project size (excluding Python virtual environments).
- High reliability with built-in API retries and graceful fallback handling for Gemini API Quota Exceeded (429) errors.
- Production-ready Dockerfile for Google Cloud Run deployment.

## Local Setup

### Prerequisites
- Python 3.8+
- [Google Gemini API Key](https://aistudio.google.com/app/apikey)

### Steps
1. Clone the repository or extract the files.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set your API Key as an environment variable:
   **Windows (PowerShell):**
   ```powershell
   $env:GEMINI_API_KEY="your_actual_api_key_here"
   ```
   **Mac/Linux:**
   ```bash
   export GEMINI_API_KEY="your_actual_api_key_here"
   ```
5. Run the application:
   ```bash
   python app.py
   ```
6. Open your browser and navigate to `http://127.0.0.0:8080` (or `http://localhost:8080`).

## Deployment on Google Cloud Run

This project includes a `Dockerfile` pre-configured to run with Gunicorn on port 8080, making it ready for Google Cloud Run.

### 1. Push to GitHub
Before deploying, push your clean code to your GitHub repository:
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

### 2. Deploy to Google Cloud Run
Ensure you have the [Google Cloud CLI](https://cloud.google.com/sdk/docs/install) installed and authenticated.

1. Submit your build to Cloud Build:
   ```bash
   gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/food-app
   ```
2. Deploy to Cloud Run:
   ```bash
   gcloud run deploy food-app \
     --image gcr.io/YOUR_PROJECT_ID/food-app \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated \
     --set-env-vars GEMINI_API_KEY=your_actual_api_key_here
   ```

## Project Structure
- `app.py`: Flask backend and Gemini API integration.
- `requirements.txt`: Python dependencies.
- `Dockerfile`: Deployment configuration.
- `README.md`: Documentation.
- `templates/index.html`: Frontend layout.
- `static/style.css`: Stylesheet.
- `static/script.js`: Frontend logic and async fetch requests.

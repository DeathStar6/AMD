import os
import json
from flask import Flask, request, jsonify, render_template
import google.generativeai as genai

app = Flask(__name__)

# Configure Gemini API dynamically per request
def get_api_key():
    return os.environ.get("GEMINI_API_KEY")

def get_fallback_response():
    return {
        "health_score": "N/A",
        "calories": "N/A",
        "pros": ["Cannot analyze without API key or due to service failure."],
        "cons": ["Please provide a valid GEMINI_API_KEY or try again later."],
        "alternative": "N/A",
        "budget_option": "N/A",
        "tip": "Drink plenty of water and eat balanced meals."
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    api_key = get_api_key()
    if not api_key:
        return jsonify({"error": "GEMINI_API_KEY is not set.", "data": get_fallback_response()}), 500
        
    genai.configure(api_key=api_key)

    data = request.json
    if not data or 'food' not in data:
        return jsonify({"error": "Missing food input"}), 400
        
    food = data.get("food", "")
    goal = data.get("goal", "balanced diet")
    budget = data.get("budget", "medium")
    diet = data.get("diet", "veg")

    prompt = f"""
    You are an expert Indian nutritionist and AI food assistant. Analyze the following request:
    Food/Meal: {food}
    Health Goal: {goal}
    Budget: {budget}
    Dietary Preference: {diet}

    Return a STRICT JSON response ONLY. Do not include markdown formatting or comments.
    Use this exact structure:
    {{
      "health_score": "7/10",
      "calories": "350 kcal",
      "pros": ["Good for energy"],
      "cons": ["High in carbs"],
      "alternative": "Baked Samosa",
      "budget_option": "Poha",
      "tip": "Drink warm water after meals"
    }}
    """

    try:
        model = genai.GenerativeModel('gemini-1.5-flash-latest', generation_config={"response_mime_type": "application/json"})
        response = model.generate_content(prompt)
        text = response.text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.endswith("```"):
            text = text[:-3]
        result = json.loads(text.strip())
        return jsonify({"data": result})
    except Exception as e:
        error_str = str(e).lower()
        print(f"Error calling Gemini: {e}")
        
        fallback_data = get_fallback_response()
        
        if "429" in error_str or "quota" in error_str:
            fallback_data["warning"] = "Our AI is currently experiencing high demand (Quota Exceeded). Showing generic health suggestions."
        else:
            fallback_data["warning"] = "AI analysis is temporarily unavailable. Showing generic health suggestions."
            
        return jsonify({"data": fallback_data}), 200

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))

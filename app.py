from flask import Flask, request, jsonify, render_template
from openai import OpenAI
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
# Initialize the OpenAI client
client = OpenAI(
    api_key="AIzaSyBsImIOPLmS3bXl2Ok8pQsRnKc_CRRCi88",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Configuration settings
generation_config = {
    "temperature": 1,
    "top_p": 0.95,
    "max_tokens": 8192,
    "model": "gemini-1.5-flash",
}
# List of keywords related to career guidance and interview questions
career_keywords = [
    "career", "job", "interview", "resume", "CV", "professional", "industry", "topics"
    "skills", "cover letter","networking", "communication","learning",
    "career path", "job role", "internship", "who are you","profile"
    "hi","Hello","hey","good morning","good afternoon","good evening","employment", "hiring", "promotion", "workplace", "company culture", 
    "leadership", "negotiation", "job offer", "career transition","salary","what can you do"
]

# Function to check if the input is related to career or interview topics
def is_career_related(input_text):
    input_text_lower = input_text.lower()
    return any(keyword in input_text_lower for keyword in career_keywords)


# Function to generate response using the OpenAI client
def GenerateResponse(input_text):
    

    # Define conversation context with few-shot examples
    messages = [
        {"role": "system", "content": "You are a career mentor and interview coach chatbot. Your goal is to help users with career related queries, including interview preparation, job roles, and resume building."},
        {"role": "user", "content": input_text}
    ]
    # Check if the input is related to career guidance or interview questions
    if not is_career_related(input_text):
        return "I'm here to assist with career guidance and interview preparation. Feel free to ask about those topics, and I'll be happy to help!"

    # Call the OpenAI API
    response = client.chat.completions.create(
        model=generation_config["model"],
        n=1,
        temperature=generation_config["temperature"],
        top_p=generation_config["top_p"],
        max_tokens=generation_config["max_tokens"],
        messages=messages
    )

    # Extract and return the response text
    bot_response=response.choices[0].message.content
    return bot_response.replace("\n","<br>")
@app.route("/")
def serve_chatbot_page():
    return render_template('1index.html')
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    reply = GenerateResponse(user_message)
    return jsonify({"reply": reply})
if __name__ == "__main__":
    app.run(debug=True)


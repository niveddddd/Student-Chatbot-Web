from flask import Flask, render_template, request, jsonify
import re
import random

app = Flask(__name__)

# Chatbot logic
responses = {
    "cgpa": "CGPA (Cumulative Grade Point Average) is calculated by dividing the total grade points earned by the total credits taken.",
    "exam": "The semester exams are usually conducted in November–December and April–May.",
    "attendance": "Students must maintain at least 75% attendance to be eligible for exams.",
    "library": "The library is open from 9:00 AM to 6:00 PM, Monday to Saturday.",
    "sports": "The annual sports meet is conducted in January every year."
}

greetings = ["hello", "hi", "hey", "good morning", "good evening"]
greeting_responses = [
    "Hello! How can I help you?",
    "Hi there! What do you want to know?",
    "Hey! Ask me your query."
]

def chatbot_response(user_input):
    user_input = user_input.lower()
    if any(word in user_input for word in greetings):
        return random.choice(greeting_responses)
    for keyword, answer in responses.items():
        if re.search(rf"\b{keyword}\b", user_input):
            return answer
    return "Sorry, I don't have an answer for that. Please contact your department office."

@app.route("/")
def index():
    return render_template("chat.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    user_input = request.json.get("message")
    reply = chatbot_response(user_input)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
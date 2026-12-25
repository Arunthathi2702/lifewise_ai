from flask import Flask, request, jsonify, session, send_from_directory
from dotenv import load_dotenv
from pathlib import Path
import json
import os

import database
import ai_engine
import student
import teacher
import patient
import employee
import job_seeker
import other
import doctor_search

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "development-only-change-this")

database.init_db()

with open(BASE_DIR / "questions.json", encoding="utf-8") as file:
    QUESTIONS = json.load(file)

PLANNERS = {
    "student": student.create_plan,
    "teacher": teacher.create_plan,
    "patient": patient.create_plan,
    "employee": employee.create_plan,
    "job_seeker": job_seeker.create_plan,
    "other": other.create_plan
}


def current_user():
    return session.get("user_id")


def login_required():
    return current_user() is not None


@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/<path:filename>")
def frontend_files(filename):
    if filename in ("style.css", "script.js"):
        return send_from_directory(BASE_DIR, filename)
    return jsonify({"error": "Not found"}), 404


@app.route("/api/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    name = data.get("name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not name or not email or len(password) < 8:
        return jsonify({
            "error": "Enter your name, valid email and password with at least 8 characters."
        }), 400

    if not database.register_user(name, email, password):
        return jsonify({"error": "This email is already registered."}), 409

    user = database.login_user(email, password)
    session["user_id"] = user["id"]
    session["name"] = user["name"]

    return jsonify({"message": "Account created", "name": user["name"]})


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    user = database.login_user(
        data.get("email", "").strip().lower(),
        data.get("password", "")
    )

    if not user:
        return jsonify({"error": "Incorrect email or password."}), 401

    session["user_id"] = user["id"]
    session["name"] = user["name"]

    return jsonify({"message": "Login successful", "name": user["name"]})


@app.route("/api/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Logged out"})


@app.route("/api/me")
def me():
    if not login_required():
        return jsonify({"logged_in": False})

    return jsonify({
        "logged_in": True,
        "name": session.get("name"),
        "profile": database.get_profile(current_user())
    })


@app.route("/api/questions/<category>")
def questions(category):
    if not login_required():
        return jsonify({"error": "Please login first."}), 401

    if category not in QUESTIONS:
        return jsonify({"error": "Invalid category."}), 400

    return jsonify({"questions": QUESTIONS[category]})


@app.route("/api/profile", methods=["POST"])
def profile():
    if not login_required():
        return jsonify({"error": "Please login first."}), 401

    data = request.get_json() or {}
    category = data.get("category")
    answers = data.get("answers", {})

    if category not in QUESTIONS or not isinstance(answers, dict):
        return jsonify({"error": "Invalid profile details."}), 400

    database.save_profile(current_user(), category, answers)
    return jsonify({"message": "Profile saved"})


@app.route("/api/generate-plan", methods=["POST"])
def generate_plan():
    if not login_required():
        return jsonify({"error": "Please login first."}), 401

    profile = database.get_profile(current_user())

    if not profile:
        return jsonify({"error": "Please complete your profile first."}), 400

    category = profile["category"]
    plan = PLANNERS[category](profile["answers"])

    plan_id = database.save_plan(
        current_user(),
        plan["title"],
        plan["content"],
        plan["tasks"]
    )

    return jsonify({
        "message": "Plan created",
        "plan_id": plan_id,
        "plan": plan
    })


@app.route("/api/plans")
def plans():
    if not login_required():
        return jsonify({"error": "Please login first."}), 401

    return jsonify({"plans": database.get_plans(current_user())})


@app.route("/api/tasks")
def tasks():
    if not login_required():
        return jsonify({"error": "Please login first."}), 401

    return jsonify({"tasks": database.get_tasks(current_user())})


@app.route("/api/tasks/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    if not login_required():
        return jsonify({"error": "Please login first."}), 401

    data = request.get_json() or {}
    database.update_task(
        current_user(),
        task_id,
        bool(data.get("completed"))
    )
    return jsonify({"message": "Task updated"})


@app.route("/api/doctors", methods=["POST"])
def doctors():
    if not login_required():
        return jsonify({"error": "Please login first."}), 401

    data = request.get_json() or {}
    specialty = data.get("specialty", "").strip()
    location = data.get("location", "").strip()

    if not specialty or not location:
        return jsonify({"error": "Enter specialty and location."}), 400

    result = doctor_search.search_doctors(specialty, location)
    return jsonify(result)


@app.route("/api/chat", methods=["POST"])
def chat():
    if not login_required():
        return jsonify({"error": "Please login first."}), 401

    data = request.get_json() or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Please enter a message."}), 400

    if len(message) > 4000:
        return jsonify({"error": "Message is too long."}), 400

    profile = database.get_profile(current_user())
    category = profile["category"] if profile else "other"

    history = database.get_chat_history(current_user())

    database.save_chat(current_user(), "user", message)
    answer = ai_engine.ask_ai(message, category, history)
    database.save_chat(current_user(), "assistant", answer)

    return jsonify({"reply": answer})


@app.route("/api/chat-history")
def chat_history():
    if not login_required():
        return jsonify({"error": "Please login first."}), 401

    return jsonify({
        "history": database.get_chat_history(current_user())
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
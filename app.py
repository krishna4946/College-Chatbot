import os
from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from dotenv import load_dotenv
from database import initialize_database, save_chat, add_faq, delete_faq, get_all_faqs, get_chat_history
from chatbot import get_bot_response

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "change-this-secret-before-deployment")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = data.get("message", "").strip()
    if not user_message:
        return jsonify({"reply": "Please enter a question."}), 400
    if len(user_message) > 1000:
        return jsonify({"reply": "Please keep your question under 1000 characters."}), 400
       bot_response = get_bot_response(user_message)
    try:
        save_chat(user_message, bot_response)
    except Exception as e:
        print("DB save skipped:", e)
    return jsonify({"reply": bot_response})

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        if request.form.get("password", "") == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("admin"))
        flash("Incorrect password")
    return render_template("admin.html", login=True)

@app.route("/admin", methods=["GET", "POST"])
def admin():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))
    if request.method == "POST":
        question = request.form.get("question", "").strip()
        answer = request.form.get("answer", "").strip()
        if question and answer:
            add_faq(question, answer)
            flash("FAQ added successfully!")
        else:
            flash("Please enter both question and answer.")
        return redirect(url_for("admin"))
    return render_template("admin.html", login=False, faqs=get_all_faqs(), history=get_chat_history())

@app.route("/admin/delete/<int:faq_id>", methods=["POST"])
def delete_faq_route(faq_id):
    if not session.get("admin"):
        return redirect(url_for("admin_login"))
    delete_faq(faq_id)
    flash("FAQ deleted successfully!")
    return redirect(url_for("admin"))

@app.route("/admin/logout")
def admin_logout():
    session.pop("admin", None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
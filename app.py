from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime
def init_db():
    conn = sqlite3.connect("chat_history.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            answer TEXT,
            date_time TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    question = request.json["question"].lower()
    if question in ["hello", "hi", "hey"]:
        answer = "Hello! Welcome to MS Engineering College!"
        

    elif "admission" in question:
        answer = "Admissions are open for eligible students. Students can apply through the college admission office. For details about eligibility, required documents, fees and admission process, please contact MS Engineering College office."

    elif "course" in question:
        answer = "Our college offers different engineering courses."
    elif "department" in question or "branch" in question:
        answer = "Our college offers CSE, Mechanical, Civil, AI & ML, ECE, ISE, CSE Cyber Security and CSE Data Science."
    elif "hostel" in question:
        answer = "MS Engineering College provides hostel facilities for students. Separate accommodation details, room availability, fees and facilities can be obtained from the college office."
    elif "library" in question:
        answer = "MS Engineering College has a library facility for students. Students can use the library to read books, refer to study materials and prepare for examinations. For library timings and rules, please contact the college library."
    elif "placement" in question:
        answer = "MS Engineering College provides placement support to students. The placement cell helps students with training, aptitude tests, interview preparation and campus recruitment. For company details and placement updates, please contact the placement department."
    elif "fee" in question or "fees" in question:
        answer = "The college fee structure depends on the course and admission category. For exact tuition fees, hostel fees and payment details, please contact the MS Engineering College admission office."
    elif "location"         in question or "address" in question:
        answer =             "M.S. Engineering College is located at Sadahalli, Bengaluru."

    elif "contact" in question or "phone" in question:
        answer = "College contact number is 080 4121 5454."

    elif "working hours" in question or "timing" in question:
        answer = "Our college working hours are 9 AM to 4 PM."
    elif "exam" in question:
        answer = "Please check the college notice board for exam timetable and updates."
    elif "scholarship" in question:
        answer = "For scholarship details, please contact the college office."
    elif "holiday" in question:
        answer = "Please contact the college office for holiday details."
    elif "bus" in question or "transport" in question:
        answer = "For bus transport details, please contact the college office."
    elif "college name" in question or "name of college" in question:
        answer = "The name of our college is MS Engineering College, located at Sadahalli, Bengaluru."
    else:
        answer = "Sorry, I don't know. Please contact the college office."

    conn = sqlite3.connect("chat_history.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO chat_history (question, answer, date_time) VALUES (?, ?, ?)",
        (question, answer, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )

    conn.commit()
    conn.close()

    return jsonify({"answer": answer})
        
if __name__ == "__main__":
    app.run(debug=True)
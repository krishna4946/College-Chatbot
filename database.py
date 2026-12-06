import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "college_chatbot")
    )

def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS faqs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                question VARCHAR(500) NOT NULL,
                answer TEXT NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_message TEXT NOT NULL,
                bot_response TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        cursor.execute("SELECT COUNT(*) FROM faqs")
        count = cursor.fetchone()[0]
        if count == 0:
            sample_faqs = [
                ("What courses are available?", "Our college offers undergraduate and postgraduate courses in various departments. Contact the admission office for the current course list."),
                ("How can I apply for admission?", "You can apply through the college admission portal. Fill out the application form and upload the required documents."),
                ("What documents are required for admission?", "Generally, you need academic mark sheets, transfer certificate, identity proof, photographs and other applicable documents."),
                ("What is the fee structure?", "The fee structure depends on the selected course. Please contact the college accounts office for the latest details."),
                ("Does the college provide hostel facilities?", "Please contact the college administration to know about hostel availability, fees and facilities."),
                ("What are the library timings?", "The library timings are determined by the college administration. Please check the official college notice board."),
                ("Does the college provide placement facilities?", "The college placement cell provides career guidance, placement training and recruitment information."),
                ("Where is the college located?", "Please check the official college website for the campus address and directions."),
                ("How can I contact the college?", "You can contact the college through its official website, email or administration office."),
                ("What is the examination schedule?", "Examination schedules are announced by the examination department through official notices.")
            ]
            cursor.executemany("INSERT INTO faqs (question, answer) VALUES (%s, %s)", sample_faqs)
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def get_all_faqs():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM faqs ORDER BY id DESC")
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

def save_chat(user_message, bot_response):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO chat_history (user_message, bot_response) VALUES (%s, %s)", (user_message, bot_response))
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def add_faq(question, answer):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO faqs (question, answer) VALUES (%s, %s)", (question, answer))
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def delete_faq(faq_id):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM faqs WHERE id = %s", (faq_id,))
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def get_chat_history():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM chat_history ORDER BY id DESC LIMIT 100")
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

import sqlite3
import json
import os
import ollama


# Database path
DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "maintenance.db"
)


# Step 1: AI-based complaint classification
def classify_complaint(complaint):

    print("\nAI is analyzing the complaint...")

    try:

        response = ollama.chat(
            model="qwen2.5:3b",

            messages=[
                {
                    "role": "system",
                    "content": """
                    You are an intelligent industrial maintenance assistant.

                    Analyze the equipment complaint and classify it.

                    Select category:
                    Mechanical, Electrical, Sensor, or Other.

                    Select priority:
                    High, Medium, or Low.

                    Priority Guidelines:

                    - High: Motor vibration, unusual machine noise,
                      bearing damage, overheating, electrical faults,
                      power failure, or serious equipment problems.

                    - Medium: Sensor reading errors, minor performance
                      issues, or problems that need inspection but
                      have no immediate serious risk.

                    - Low: Minor cosmetic issues or unclear complaints.

                    Important Rules:

                    - If a motor has unusual vibration or strange noise,
                      always classify it as High priority.

                    - If electrical wiring is damaged or there is a
                      short circuit, classify it as High priority.

                    - If a sensor shows incorrect readings, classify
                      it as Medium priority unless a serious risk
                      is clearly mentioned.

                    - Give a clear and practical maintenance
                      recommendation.

                    - Recommend inspection by a qualified technician.

                    - Do not suggest risky repair actions to
                      unqualified people.

                    Return only the requested structured JSON.
                    """
                },
                {
                    "role": "user",
                    "content": complaint
                }
            ],

            format={
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "enum": [
                            "Mechanical",
                            "Electrical",
                            "Sensor",
                            "Other"
                        ]
                    },
                    "priority": {
                        "type": "string",
                        "enum": [
                            "High",
                            "Medium",
                            "Low"
                        ]
                    },
                    "recommendation": {
                        "type": "string"
                    }
                },
                "required": [
                    "category",
                    "priority",
                    "recommendation"
                ]
            }
        )

        ai_result = json.loads(response.message.content)

        return {
            "complaint": complaint,
            "category": ai_result["category"],
            "priority": ai_result["priority"],
            "recommendation": ai_result["recommendation"]
        }

    except Exception as error:

        print("\nAI Classification Error:", error)

        return None


# Step 2: Create SQLite database
def create_database():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            complaint TEXT,

            category TEXT,

            priority TEXT,

            recommendation TEXT

        )
    """)

    conn.commit()
    conn.close()


# Step 3: Save complaint into database
def save_complaint(result):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO complaints
        (complaint, category, priority, recommendation)

        VALUES (?, ?, ?, ?)
    """, (
        result["complaint"],
        result["category"],
        result["priority"],
        result["recommendation"]
    ))

    conn.commit()

    complaint_id = cursor.lastrowid

    conn.close()

    return complaint_id


# Step 4: Display saved complaints
def view_complaints():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM complaints")

    rows = cursor.fetchall()

    print("\nSaved Maintenance Complaints:")

    for row in rows:

        print("\nComplaint ID:", row[0])
        print("Complaint:", row[1])
        print("Category:", row[2])
        print("Priority:", row[3])
        print("Recommendation:", row[4])

    conn.close()


# Step 5: Main program
def main():

    create_database()

    print("\n===== Intelligent Maintenance Agent =====")

    complaint = input("\nEnter equipment complaint: ")

    if not complaint.strip():

        print("Please enter a valid complaint.")

        return

    # AI-based classification
    result = classify_complaint(complaint)

    if result is None:

        print("\nComplaint could not be classified.")

        return

    print("\nMaintenance Report:")

    print(json.dumps(result, indent=4))

    # Save complaint into database
    complaint_id = save_complaint(result)

    print("\nComplaint saved successfully!")

    print("Complaint ID:", complaint_id)

    # Display all saved complaints
    view_complaints()


# Step 6: Execute program
if __name__ == "__main__":

    main()

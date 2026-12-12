from flask import Flask, render_template

app = Flask(__name__)

EMPLOYEES = [
    {"id": 1, "name": "Akshay", "role": "Junior DevOps Engineer", "department": "IT"},
    {"id": 2, "name": "Priya", "role": "Software Developer", "department": "Engineering"},
    {"id": 3, "name": "Rahul", "role": "System Administrator", "department": "IT"},
    {"id": 4, "name": "Anjali", "role": "Data Analyst", "department": "Data Science"},
    {"id": 5, "name": "Vikram", "role": "Project Manager", "department": "Management"},
]

@app.route("/")
def home():
    return render_template("index.html", employees=EMPLOYEES)

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

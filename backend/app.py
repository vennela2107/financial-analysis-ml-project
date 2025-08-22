from flask import Flask, render_template
import os
import csv

# ✅ Step 1: Define your Flask app
app = Flask(__name__)

# ✅ Step 2: Home route (modern welcome page)
@app.route("/")
def home():
    return render_template("home.html")

# ✅ Step 3: Company Analysis route (for Pros & Cons)
@app.route("/company-analysis")
def company_analysis():
    insights = []
    file_path = os.path.join("data", "company_insights.csv")

    if os.path.exists(file_path):
        with open(file_path, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                symbol = row.get("Symbol", "N/A")
                pros_raw = row.get("Pros") or ""
                cons_raw = row.get("Cons") or ""
                insights.append({
                    "symbol": symbol,
                    "pros": "<br>".join(pros_raw.split(";")),
                    "cons": "<br>".join(cons_raw.split(";"))
                })
    else:
        print("❌ File not found:", file_path)

    return render_template("company_analysis.html", insights=insights)

# ✅ Step 4: Company List route (works with your logo+website+name CSV)
@app.route("/company-list")
def company_list():
    companies = []
    file_path = os.path.join("data", "company_list.csv")

    if os.path.exists(file_path):
        with open(file_path, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            companies = list(reader)
            print("✅ Loaded companies:", companies[:3])  # Optional: Show few in terminal
    else:
        print("❌ File not found:", file_path)

    return render_template("company_list.html", companies=companies)

# ✅ Step 5: Run the app
if __name__ == "__main__":
    app.run(debug=True)


import csv

SUBJECTS = ["Python", "Mathematics", "Physics"]
PASS_MARKS = 35


def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 35:
        return "E"
    else:
        return "F"


def add_student():
    name = input("\nEnter student name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    marks = {}

    for subject in SUBJECTS:
        marks[subject] = get_marks(subject)

    total = sum(marks.values())
    percentage = total / len(SUBJECTS)
    grade = calculate_grade(percentage)

    passed = all(mark >= PASS_MARKS for mark in marks.values())

    return {
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade,
        "result": "PASS" if passed else "FAIL"
    }


def display_report(students):
    print("\n========== STUDENT REPORT ==========")

    for student in students:
        print("\nName:", student["name"])

        for subject, marks in student["marks"].items():
            print(subject + ":", marks)

        print("Total:", student["total"])
        print("Percentage:", round(student["percentage"], 2), "%")
        print("Grade:", student["grade"])
        print("Result:", student["result"])

    print("\n========== CLASS SUMMARY ==========")

    average = sum(s["percentage"] for s in students) / len(students)
    topper = max(students, key=lambda s: s["percentage"])
    passed = sum(1 for s in students if s["result"] == "PASS")

    print("Class Average:", round(average, 2), "%")
    print("Topper:", topper["name"])
    print("Topper Percentage:", round(topper["percentage"], 2), "%")
    print("Students Passed:", passed)
    print("Students Failed:", len(students) - passed)


def export_csv(students):
    with open("student_results.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Name", *SUBJECTS,
            "Total", "Percentage", "Grade", "Result"
        ])

        for student in students:
            writer.writerow([
                student["name"],
                *student["marks"].values(),
                student["total"],
                round(student["percentage"], 2),
                student["grade"],
                student["result"]
            ])

    print("\nResults exported to student_results.csv")


def main():
    students = []

    print("===================================")
    print("   STUDENT PERFORMANCE ANALYZER")
    print("===================================")

    try:
        count = int(input("How many students? "))

        if count <= 0:
            print("Enter at least one student.")
            return

    except ValueError:
        print("Please enter a valid whole number.")
        return

    for i in range(count):
        print(f"\nStudent {i + 1}")
        students.append(add_student())

    display_report(students)
    export_csv(students)

    print("\nThank you for using the analyzer!")


if __name__ == "__main__":
    main()


# ============================================================
# STUDENT PERFORMANCE ANALYTICS DASHBOARD
# Version 2.0 | Python + Pandas + Plotly
# Google Colab | Light Professional Theme
# ============================================================

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from IPython.display import display, HTML

# ------------------------------------------------------------
# 1. STUDENT DATA
# ------------------------------------------------------------

data = {
    "Name": ["Pari", "Anand", "Rohak", "Shudhanshu"],
    "Python": [67, 78, 70, 67],
    "Mathematics": [80, 72, 70, 45],
    "Physics": [62, 70, 70, 80]
}

df = pd.DataFrame(data)

subjects = ["Python", "Mathematics", "Physics"]

# ------------------------------------------------------------
# 2. DATA ANALYSIS
# ------------------------------------------------------------

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = (
    df["Total"] / (len(subjects) * 100) * 100
).round(2)

# Grade calculation
def calculate_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# Pass if all subjects have at least 40 marks
df["Result"] = df[subjects].ge(40).all(axis=1)
df["Result"] = df["Result"].map({
    True: "PASS",
    False: "FAIL"
})

# Ranking
df = df.sort_values(
    by=["Percentage", "Name"],
    ascending=[False, True]
).reset_index(drop=True)

df.insert(0, "Rank", range(1, len(df) + 1))

# ------------------------------------------------------------
# 3. CLASS STATISTICS
# ------------------------------------------------------------

total_students = len(df)
class_average = df["Percentage"].mean()
topper = df.iloc[0]

passed = (df["Result"] == "PASS").sum()
failed = (df["Result"] == "FAIL").sum()

pass_percentage = (
    passed / total_students * 100
) if total_students else 0

subject_averages = df[subjects].mean()

# ------------------------------------------------------------
# 4. PROFESSIONAL DASHBOARD HEADER
# ------------------------------------------------------------

display(HTML("""
<style>
.dashboard {
    font-family: Arial, sans-serif;
    background: #F8FAFC;
    padding: 22px;
    border-radius: 14px;
    color: #1E293B;
}
.dashboard h1 {
    color: #0F172A;
    font-size: 27px;
    margin-bottom: 5px;
}
.subtitle {
    color: #64748B;
    margin-bottom: 24px;
}
.cards {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 13px;
}
.card {
    background: white;
    padding: 19px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    border-left: 5px solid #2563EB;
}
.card h2 {
    color: #2563EB;
    font-size: 27px;
    margin: 8px 0;
}
.card p {
    color: #64748B;
    font-size: 13px;
    margin: 0;
}
.section {
    background: white;
    padding: 15px;
    border-radius: 12px;
    margin-top: 18px;
    border: 1px solid #E2E8F0;
}
.footer {
    color: #64748B;
    text-align: center;
    font-size: 12px;
    padding: 20px;
}
</style>

<div class="dashboard">
    <h1>STUDENT PERFORMANCE ANALYTICS</h1>
    <div class="subtitle">
        Academic Performance Dashboard | Python Analytics Project
    </div>
    <div class="cards">
        <div class="card">
            <p>TOTAL STUDENTS</p>
            <h2 id="total">4</h2>
        </div>
        <div class="card">
            <p>CLASS AVERAGE</p>
            <h2 id="average">69.25%</h2>
        </div>
        <div class="card">
            <p>CLASS TOPPER</p>
            <h2 id="topper">Anand</h2>
        </div>
        <div class="card">
            <p>PASS PERCENTAGE</p>
            <h2 id="pass">100%</h2>
        </div>
    </div>
</div>
"""))

# ------------------------------------------------------------
# 5. DISPLAY LIVE STATISTICS
# ------------------------------------------------------------

display(HTML(f"""
<script>
document.getElementById('total').innerText = '{total_students}';
document.getElementById('average').innerText = '{class_average:.2f}%';
document.getElementById('topper').innerText = '{topper["Name"]}';
document.getElementById('pass').innerText = '{pass_percentage:.0f}%';
</script>
"""))

# ------------------------------------------------------------
# 6. STUDENT RANKING TABLE
# ------------------------------------------------------------

display(HTML("""
<div class="section">
<h3 style="color:#0F172A;">Student Ranking Report</h3>
</div>
"""))

display(
    df.style
    .format({
        "Percentage": "{:.2f}%",
        "Total": "{:.0f}"
    })
    .background_gradient(
        subset=["Percentage"],
        cmap="Blues"
    )
    .set_properties(**{
        "text-align": "center",
        "padding": "10px"
    })
    .hide(axis="index")
)

# ------------------------------------------------------------
# 7. SUBJECT-WISE PERFORMANCE
# ------------------------------------------------------------

display(HTML("""
<div class="section">
<h3 style="color:#0F172A;">Subject-wise Average Marks</h3>
</div>
"""))

subject_df = pd.DataFrame({
    "Subject": subjects,
    "Average Marks": subject_averages.values.round(2)
})

fig1 = px.bar(
    subject_df,
    x="Subject",
    y="Average Marks",
    color="Subject",
    text="Average Marks",
    title="Average Performance by Subject",
    color_discrete_sequence=[
        "#2563EB", "#0D9488", "#8B5CF6"
    ]
)

fig1.update_traces(textposition="outside")
fig1.update_layout(
    template="plotly_white",
    yaxis_range=[0, 110],
    height=420,
    showlegend=False,
    margin=dict(t=65, b=40)
)
fig1.show()

# ------------------------------------------------------------
# 8. STUDENT PERCENTAGE COMPARISON
# ------------------------------------------------------------

fig2 = px.bar(
    df,
    x="Name",
    y="Percentage",
    color="Percentage",
    text="Percentage",
    title="Student Performance Comparison",
    color_continuous_scale="Blues"
)

fig2.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

fig2.update_layout(
    template="plotly_white",
    yaxis_range=[0, 110],
    height=420
)
fig2.show()

# ------------------------------------------------------------
# 9. GRADE DISTRIBUTION
# ------------------------------------------------------------

grade_counts = (
    df["Grade"]
    .value_counts()
    .reindex(["A", "B", "C", "D", "F"], fill_value=0)
)

grade_df = pd.DataFrame({
    "Grade": grade_counts.index,
    "Students": grade_counts.values
})

grade_df = grade_df[grade_df["Students"] > 0]

fig3 = px.pie(
    grade_df,
    names="Grade",
    values="Students",
    hole=0.55,
    title="Student Grade Distribution",
    color_discrete_sequence=[
        "#2563EB", "#0D9488", "#8B5CF6",
        "#F59E0B", "#EF4444"
    ]
)

fig3.update_layout(
    template="plotly_white",
    height=420
)
fig3.show()

# ------------------------------------------------------------
# 10. CLASS SUMMARY
# ------------------------------------------------------------

display(HTML(f"""
<div class="section">
<h3 style="color:#0F172A;">Class Performance Summary</h3>
<p><b>Class Average:</b> {class_average:.2f}%</p>
<p><b>Topper:</b> {topper['Name']}</p>
<p><b>Topper Percentage:</b> {topper['Percentage']:.2f}%</p>
<p><b>Students Passed:</b> {passed}</p>
<p><b>Students Failed:</b> {failed}</p>
</div>
<div class="footer">
Student Performance Analytics | Built with Python, Pandas and Plotly
</div>
"""))

# ------------------------------------------------------------
# 11. EXPORT REPORT TO CSV
# ------------------------------------------------------------

df.to_csv(
    "student_performance_report.csv",
    index=False
)

print("Dashboard generated successfully!")
print("CSV report saved: student_performance_report.csv")

# To download the CSV in Google Colab, uncomment:
# from google.colab import files
# files.download("student_performance_report.csv")



display(HTML(f"""
<style>
.dashboard {{
    font-family: Arial, sans-serif;
    background: #F8FAFC;
    padding: 22px;
    border-radius: 14px;
    color: #1E293B;
}}
.dashboard h1 {{ color: #0F172A; font-size: 25px; }}
.subtitle {{ color: #64748B; margin-bottom: 24px; }}
.cards {{
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 13px;
}}
.card {{
    background: white;
    padding: 19px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    border-left: 5px solid #2563EB;
}}
.card h2 {{ color: #2563EB; font-size: 27px; }}
.card p {{ color: #64748B; font-size: 13px; }}
</style>

<div class="dashboard">
    <h1>STUDENT PERFORMANCE ANALYTICS</h1>
    <div class="subtitle">Academic Analytics | Python Project</div>
    <div class="cards">
        <div class="card">
            <p>TOTAL STUDENTS</p>
            <h2>{total_students}</h2>
        </div>
        <div class="card">
            <p>CLASS AVERAGE</p>
            <h2>{class_average:.2f}%</h2>
        </div>
        <div class="card">
            <p>CLASS TOPPER</p>
            <h2>{topper['Name']}</h2>
        </div>
        <div class="card">
            <p>PASS PERCENTAGE</p>
            <h2>{pass_percentage:.0f}%</h2>
        </div>
    </div>
</div>
"""))

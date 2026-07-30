class Employee:
    def __init__(self, emp_id, name, department, productivity, attendance, teamwork):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.productivity = productivity
        self.attendance = attendance
        self.teamwork = teamwork
        self.score = self.calculate_score()
        self.rating = self.assign_rating()

    # Calculate weighted performance score
    def calculate_score(self):
        return (
            self.productivity * 0.5 +
            self.attendance * 0.3 +
            self.teamwork * 0.2
        )

    # Assign rating based on score
    def assign_rating(self):
        if self.score >= 90:
            return "Excellent"
        elif self.score >= 75:
            return "Good"
        elif self.score >= 60:
            return "Average"
        else:
            return "Poor"


# ---------------- Sample Employee Data ---------------- #

employees = [
    Employee(101, "Alice", "IT", 95, 90, 88),
    Employee(102, "Bob", "HR", 80, 85, 75),
    Employee(103, "Charlie", "IT", 92, 96, 90),
    Employee(104, "David", "Finance", 70, 72, 68),
    Employee(105, "Eva", "HR", 98, 95, 97),
    Employee(106, "Frank", "Finance", 60, 65, 70)
]

# ---------------- Display Employee Details ---------------- #

print("=" * 75)
print("{:<5} {:<10} {:<12} {:<10} {:<10}".format(
    "ID", "Name", "Department", "Score", "Rating"))
print("=" * 75)

for emp in employees:
    print("{:<5} {:<10} {:<12} {:<10.2f} {:<10}".format(
        emp.emp_id,
        emp.name,
        emp.department,
        emp.score,
        emp.rating
    ))

# ---------------- Top 3 Employees ---------------- #

print("\nTop 3 Employees")

sorted_employees = sorted(
    employees,
    key=lambda x: x.score,
    reverse=True
)

for i in range(3):
    emp = sorted_employees[i]
    print(
        f"{i+1}. {emp.name} ({emp.department}) - Score: {emp.score:.2f}"
    )

# ---------------- Department-wise Average ---------------- #

department_scores = {}

for emp in employees:
    if emp.department not in department_scores:
        department_scores[emp.department] = []

    department_scores[emp.department].append(emp.score)

print("\nDepartment-wise Average Scores")

for dept, scores in department_scores.items():
    average = sum(scores) / len(scores)
    print(f"{dept}: {average:.2f}")
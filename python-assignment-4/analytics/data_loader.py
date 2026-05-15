import csv


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, mode="r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.students = list(reader)
                print(f"Data loaded successfully: {len(self.students)} students")
        except FileNotFoundError:
            print(f"Error: {self.filename} not found.")
        except Exception as e:
            print(f"Error while loading data: {e}")

    def preview(self, count=5):
        print("\nFirst 5 rows:")
        print("-" * 30)

        for student in self.students[:count]:
            student_id = student.get("student_id", "N/A")
            age = student.get("age", "N/A")
            gender = student.get("gender", "N/A")
            country = student.get("country", "N/A")
            gpa = student.get("GPA", "N/A")

            print(f"{student_id} | {age} | {gender} | {country} | GPA: {gpa}")

        print("-" * 30)

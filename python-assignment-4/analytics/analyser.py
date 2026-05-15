class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        try:
            gpas = list(map(lambda student: float(student["GPA"]), self.students))

            high_performers = list(
                filter(lambda student: float(student["GPA"]) > 3.5, self.students)
            )

            self.result = {
                "total_students": len(self.students),
                "average_gpa": round(sum(gpas) / len(gpas), 2),
                "max_gpa": max(gpas),
                "min_gpa": min(gpas),
                "high_performers": len(high_performers)
            }

        except ZeroDivisionError:
            print("Error: student list is empty.")
            self.result = {}
        except KeyError:
            print("Error: GPA column not found.")
            self.result = {}
        except ValueError:
            print("Error: GPA value is not valid.")
            self.result = {}

    def print_results(self):
        print("=" * 30)
        print("GPA ANALYSIS REPORT")
        print("=" * 30)
        super().print_results()
        print("=" * 30)

    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"


class CountryAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        try:
            countries = list(map(lambda student: student["country"], self.students))
            country_counts = {}

            for country in countries:
                country_counts[country] = country_counts.get(country, 0) + 1

            top_3 = sorted(
                country_counts.items(),
                key=lambda item: item[1],
                reverse=True
            )[:3]

            self.result = {
                "total_students": len(self.students),
                "total_countries": len(country_counts),
                "top_3": top_3,
                "all_countries": country_counts
            }

        except KeyError:
            print("Error: country column not found.")
            self.result = {}

    def print_results(self):
        print("=" * 30)
        print("COUNTRY ANALYSIS REPORT")
        print("=" * 30)
        super().print_results()
        print("=" * 30)

    def __str__(self):
        return f"CountryAnalyser: Country Analysis, {len(self.students)} students"

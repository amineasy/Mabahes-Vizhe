class Student:
    def __init__(self, name, family):
        self.name = name
        self.family = family
        self.grades = []  # لیست (نمره، واحد)

    def add_grade(self, grade, units):
        self.grades.append((grade, units))

    def gpa(self):
        total_units = sum(u for _, u in self.grades)
        if total_units == 0:
            return 0
        return sum(g * u for g, u in self.grades) / total_units


def input_students():
    students = []
    n = int(input("تعداد دانشجو: "))
    for _ in range(n):
        name = input("نام: ")
        family = input("نام خانوادگی: ")
        s = Student(name, family)
        c = int(input("تعداد درس‌ها: "))
        for _ in range(c):
            grade = float(input("  نمره: "))
            units = int(input("  واحد: "))
            s.add_grade(grade, units)
        students.append(s)
    return students


def print_sorted_by_gpa(students):
    # بر اساس معدل (نزولی)، چاپ نام خانوادگی
    for s in sorted(students, key=lambda x: x.gpa(), reverse=True):
        print(f"{s.family:<15} {s.gpa():.2f}")


def print_min_max(students):
    best = max(students, key=lambda x: x.gpa())
    worst = min(students, key=lambda x: x.gpa())
    print(f"بیشترین معدل: {best.family} - {best.gpa():.2f}")
    print(f"کمترین معدل: {worst.family} - {worst.gpa():.2f}")


def print_all_gpas(students):
    for s in students:
        print(f"{s.name} {s.family}: {s.gpa():.2f}")


def print_probation(students, limit=12):
    result = [s for s in students if s.gpa() < limit]
    if not result:
        print("هیچ دانشجوی مشروطی وجود ندارد")
    for s in result:
        print(f"{s.name} {s.family}: {s.gpa():.2f}")


def main():
    students = input_students()
    while True:
        print("\n1) چاپ بر اساس معدل")
        print("2) بیشترین و کمترین معدل")
        print("3) معدل هر دانشجو")
        print("4) لیست مشروطی‌ها")
        print("0) خروج")
        choice = input("انتخاب: ")
        if choice == "1":
            print_sorted_by_gpa(students)
        elif choice == "2":
            print_min_max(students)
        elif choice == "3":
            print_all_gpas(students)
        elif choice == "4":
            print_probation(students)
        elif choice == "0":
            break


if __name__ == "__main__":
    main()
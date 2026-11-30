from datetime import datetime
from collections import defaultdict

# هر رکورد: (زمان لاگین، نام کاربری)
logins = []


def add_login(time_str, username):
    # فرمت زمان: 2026-11-30 14:25
    t = datetime.strptime(time_str, "%Y-%m-%d %H:%M")
    logins.append((t, username))


def input_logins():
    n = int(input("تعداد لاگین‌ها: "))
    for _ in range(n):
        time_str = input("زمان (YYYY-MM-DD HH:MM): ")
        username = input("نام کاربری: ")
        add_login(time_str, username)


def group_by_day_user():
    # {روز: {کاربر: [زمان‌ها]}}
    data = defaultdict(lambda: defaultdict(list))
    for t, u in logins:
        data[t.date()][u].append(t)
    return data


def logins_per_user_per_day():
    data = group_by_day_user()
    for day in sorted(data):
        print(f"\nروز {day}:")
        for user, times in data[day].items():
            print(f"  {user}: {len(times)} بار")


def unique_users_per_day():
    data = group_by_day_user()
    for day in sorted(data):
        users = list(data[day].keys())
        print(f"روز {day}: {len(users)} کاربر منحصربه‌فرد -> {users}")


def single_login_users():
    count = defaultdict(int)
    for _, u in logins:
        count[u] += 1
    result = [u for u, c in count.items() if c == 1]
    print("کاربرانی که فقط یک‌بار لاگین کرده‌اند:", result)


def frequent_users_intervals():
    # کاربرانی که در یک روز بیشتر از ۳ بار لاگین کرده‌اند
    data = group_by_day_user()
    found = False
    for day in sorted(data):
        for user, times in data[day].items():
            if len(times) > 3:
                found = True
                times.sort()
                print(f"\n{user} در روز {day} ({len(times)} بار):")
                for a, b in zip(times, times[1:]):
                    print(f"  {a:%H:%M} -> {b:%H:%M} : فاصله {b - a}")
    if not found:
        print("کاربری با بیشتر از ۳ بار لاگین در یک روز وجود ندارد")


def main():
    input_logins()
    while True:
        print("\n1) تعداد لاگین هر کاربر در روز")
        print("2) کاربران منحصربه‌فرد هر روز")
        print("3) کاربران با فقط یک لاگین")
        print("4) فاصله لاگین‌ها (بیش از ۳ بار)")
        print("0) خروج")
        choice = input("انتخاب: ")
        if choice == "1":
            logins_per_user_per_day()
        elif choice == "2":
            unique_users_per_day()
        elif choice == "3":
            single_login_users()
        elif choice == "4":
            frequent_users_intervals()
        elif choice == "0":
            break


if __name__ == "__main__":
    main()
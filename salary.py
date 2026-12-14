def calculate_salary(hours, rate):
    return hours * rate


def main():
    hours = float(input("Введіть кількість годин: "))
    rate = float(input("Введіть ставку за годину: "))

    if hours < 0 or rate < 0:
        print("Значення не можуть бути від'ємними")
        return

    salary = calculate_salary(hours, rate)
    print(f"Зарплата: {salary:.2f} грн")


main()
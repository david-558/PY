DEFAULT_NORM = 160
DEFAULT_TAX = 23
OVERTIME_MULTIPLIER = 2


def calculate_salary(hours, rate, norm):
    if hours > norm:
        regular_hours = norm
        overtime_hours = hours - norm
    else:
        regular_hours = hours
        overtime_hours = 0

    gross = regular_hours * rate + overtime_hours * rate * OVERTIME_MULTIPLIER
    return regular_hours, overtime_hours, gross


def ask_yes_no(question):
    while True:
        answer = input(question + " (т/н): ").strip().lower()
        if answer in ("т", "так"):
            return True
        if answer in ("н", "ні"):
            return False
        print("Некоректна відповідь. Введіть 'т' (так) або 'н' (ні).")


def ask_number(question, min_value=0, max_value=None, default=None):
    while True:
        text = input(question).strip().replace(",", ".")

        if text == "" and default is not None:
            return default

        try:
            value = float(text)
        except ValueError:
            print("Це не число. Введіть число, наприклад 160 або 138.6")
            continue

        if value < min_value:
            print(f"Значення не може бути менше {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Значення не може бути більше {max_value}.")
            continue

        return value


def main():
    hours = ask_number("Введіть кількість годин: ")
    rate = ask_number("Введіть ставку за годину: ")
    norm = ask_number(
        f"Норма годин за місяць (Enter = {DEFAULT_NORM}): ",
        min_value=1,
        default=DEFAULT_NORM,
    )

    regular_hours, overtime_hours, gross = calculate_salary(hours, rate, norm)

    tax_percent = None

    if ask_yes_no("Вирахувати податки?"):
        tax_percent = DEFAULT_TAX

        if not ask_yes_no(f"Відсоток податків {tax_percent}%. Залишити?"):
            if ask_yes_no("Бажаєте ввести інший відсоток?"):
                tax_percent = ask_number("Введіть відсоток податків (0-100): ", 0, 100)
            else:
                tax_percent = None

    print()
    print(f"Звичайні години: {regular_hours:g}")
    if overtime_hours > 0:
        print(f"Надурочні години: {overtime_hours:g} (оплата ×{OVERTIME_MULTIPLIER})")

    if tax_percent is None:
        print(f"Зарплата без вирахування податків (брутто): {gross:.2f} грн")
    else:
        tax = gross * tax_percent / 100
        net = gross - tax

        print(f"Брутто (нараховано): {gross:.2f} грн")
        print(f"Податки ({tax_percent:g}%): {tax:.2f} грн")
        print(f"Нетто (на руки): {net:.2f} грн")


main()
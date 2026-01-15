from worker import WORKER


def read_int(text):
    while True:
        try:
            return int(input(text))
        except ValueError:
            print("Ошибка! Введите целое число.")

n = read_int("Введите колличество сотрудников? ")
workers = []

for i in range(n):
    print("\nСотрудник", i + 1)
    fio = input("ФИО: ")
    pos = input("Должность: ")

    salary = read_int("Зарплата: ")
    year = read_int("Год поступления на работу в Синергию: ")

    workers.append(WORKER(fio, pos, salary, year))

k = read_int("\nВведите значение стажа (лет): ")

found = False
for w in workers:
    if w.experience() > k:
        print(w.full_name)
        found = True

if not found:
    print("Сотрудников со стажем больше", k, "лет нет.")


from datetime import datetime
class WORKER:
    def __init__(self, full_name="", position="", salary=0, year_hired=0):
        self.full_name = full_name
        self.position = position
        self.salary = salary
        self.year_hired = year_hired

    def __del__(self):
        pass

    def set_data(self, full_name, position, salary, year_hired):
        self.full_name = full_name
        self.position = position
        self.salary = salary
        self.year_hired = year_hired

    def show(self):
        print("ФИО:", self.full_name)
        print("Должность:", self.position)
        print("Зарплата:", self.salary)
        print("Год поступления:", self.year_hired)

    def experience(self):
        return datetime.now().year - self.year_hired

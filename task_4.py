class EmployeeSalary:
    hourly_payment = 400 
    def __init__(self, name, hours = None, rest_days = 0, email = None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
    # Инициализируем метод класса для подсчета рабочих часов
    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if hours == None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)
    # Инициализируем метод класса для добавления почты
    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        if email == None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)
    # Инициализируем метод класса для изменения ставки за час
    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment
    # Инициализуем метод для подсчета зарплаты
    def salary(self):
        salary = self.hours * self.hourly_payment
        return salary
  
emp1 = EmployeeSalary.get_hours("Dmitriy", None, 2, None)
emp1 = EmployeeSalary.get_email(emp1.name, emp1.hours, emp1.rest_days, emp1.email)
print(emp1.name)
print(emp1.hours)
print(emp1.rest_days)
print(emp1.email)
print(emp1.salary())
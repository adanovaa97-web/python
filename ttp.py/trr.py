# a = 0  
# b = 0 
# c = 0  

# for i in range(1, 11):
#     print(i, "человек")
#     sany = int(input("Введите возраст: "))

#     if sany < 0:
#         print("Неверный возраст")
#         a += 1
#     elif sany < 11:
#         print("Ребёнок")
#         b += 1
#     elif sany < 17:
#         print("Подросток")
#         b += 1
#     elif sany < 59:
#         print("Взрослый человек")
#         c += 1
#     else:
#         print("Пожилой человек")

# print("Неверный возраст:", a)
# print("Дети и подростки:", b)
# print("Взрослые:", c)

# expenses = []

# while True:
#     print("\n1 — добавить покупку")
#     print("2 — показать покупки")
#     print("3 — выйти")

#     choice = input("Выбери действие: ")

#     if choice == "1":
#         name = input("Что купил(а)? ")
#         cost = float(input("Сколько это стоило? "))
#         expenses.append((name, cost))
#         print("Покупка добавлена!")

#     elif choice == "2":
#         total = 0

#         if len(expenses) == 0:
#             print("Покупок пока нет.")
#         else:
#             for name, cost in expenses:
#                 print(f"{name}: {cost} сом")
#                 total += cost

#             print(f"Всего потрачено: {total} сом")

#     elif choice == "3":
#         print("Пока!")
#         break

#     else:
#         print("Такого действия нет. Выбери 1, 2 или 3.")

# a = int(input("сколько у вас уроков !"))
# if a <= 5:
#     print('у вас меньше уроков')
# else:
#     print("большее уроков")


# c = int(input("Введите число: "))

# if c %2==0:
#     print(" чётное число")
# else:
#     print("не чётное число")



# rows = int(input('саптардын саны: '))
# cols = int(input('мамычалардын саны: '))

# for i in range(rows):
#     for d in range(cols):
#         print("*",end="")
#     print()

# def salam(name,age,city):
#     print("Салам,",name,"мен менин жашым",age,"жашта",city,"дан болом")

# salam('Айбек',20,"osh")
# salam('Айжан',25,"бишкек")
# salam('Бек',30,"озгон")

# def student_info(name,age):
#     print("Аты: ",name)
#     print("Жашы: ",age)

# student_info("Али",18)
# student_info("Айбек",24)

# def add(a,b):
#     return a+b
# result = add(10,30)

# print(result)

# def a(a, b):
#     return a + b

# x = a(5, 4)
# y = a(3, 6)

# print(x * y)

# def calculate_age(birth_year):
#     current_year = 2026
#     age = current_year - birth_year
#     return age

# birth_year = int(input("Введите год рождения: "))
# print("Ваш возраст:", calculate_age(birth_year))

# def calculate_price(pri,qua):
#    total =  pri * qua
#    return total

# pri = float(input("товардын баасын жаз: "))
# qua = int(input("товардын санын жаз: "))

# total = calculate_price(pri,qua)
# print("Жалпы сумма: " ,total)


# def calculate_price(pri,qua):
#     total = pri * qua
#     if total > 5000:
#         total *= 0.90
#         print("скидка 10%",total)
#     return total

# pri = int(input("товардын баасы: "))
# qua = int(input("товардын саны: "))

# total = calculate_price(pri,qua)
# print("жалпы сумма: ",total)



# def calculate_grade(a,b,c):
#     agv = (a + b + c)/3

#     if agv >= 90:
#         print("Эн жакшы")
#     elif agv >= 75:
#         print("Жакшы")
#     elif agv >= 60:
#         print("Канааттандырарлык")
#     else:
#         print("Жаман")
#     return agv 
# a = int(input("1-экзамен: "))
# b = int(input("2-экзамен: "))
# c = int(input("3-экзамен: "))

# agv = calculate_grade(a,b,c)
# print("Жыйынтык",agv)

# def ticket_price(age,tickets):
    
#     if age < 0 :
#         print("туура эмес жаш: ")
#     elif age <= 12:
#         price = 100
#     elif age <= 17:
#         price = 150
#     else:
#         price = 250
#     return price 
# age = int(input("Жашынызды жазыныз: "))
# tickets = int(input("Канча белет аласыз: "))
# belet = ticket_price(age,tickets)
# print("Жалпы баасы: ",belet)

                                                                                                                                                                                              
# def add(a,b):
#     return a+b
# result = add(25,30)

# print(result)   




# text = 'Мен 17 жаштамын,ош жашайм'
# print(text.replace('17','18'))
# print(text.find('жаштамын'))
# print(text.count('а'))
# print(text.startswith('Мен'))
# print(text.endswith('айм'))

# words = text.split()
# print(words)
# print(''.join(words))

# name = " Асема "
# print(len(name))
# print(name.upper())
# print(name.lower())
# print(name.strip())

# month = ("январь","февраль","март","апрель","май","июнь","июль","август","сентябырь","октябрь","ноябрь","декабрь")
# print(month[0])
# print(len(month))

# numbers = [1,2,4,5,67,78,2,]
# number_numbers = list(set(numbers))
# print(number_numbers)

# a = {2,4,7,3,6}
# b = {3,4,7,8}

# print(len(a),len(b))

# a = {1,2,3,4,5}
# b = {4,5,6,7,8}
# print(a,b)
# print(a & b)

# name = input("Название товара: ")
# price = float(input("Цена товара: "))
# quantity = int(input("Количество: "))

# total = price * quantity

# if total > 1000:
#     total *= 0.90
#     print("Скидка 10%")
# elif total > 500:
#     total *= 0.95
#     print("Скидка 5%")
# else:
#     print("Скидка не применяется")

# print("Общая сумма:", total)

# student = {'name':'asema','age':17,'grade':65}
# print(student)

# student = {'name':'Алина','age':16}
# student['city'] = 'Ош'
# student['age'] = 17
# print(student)

# product = {
#     'name' : 'алма',
#     'pri' : 50,
#     'qua':20,
#     'gate':'жемиш'

# }

# print(product)
# print('жалпы баа:', product['pri'] * product['qua'])


# age = int(input('жашыныды жазыныз: '))
# student = input('студентсизби же жок ')
# count = int(input('канча белет аласыз: '))
# if age <0 :
#     print('ката !')
# else:
#     if age <= 12:
#         price = 100
#     elif age <=17:
#         price = 150
#     else:
#         price = 250

#     total = price * count
#     if student =='ооба':
#         total *= 0.80
#         print('скидка 20% студенттерге')
#     if count >= 5:
#         total *= 0.90
#         print('скидка 10% ,5 белеттен жогоруу алгандарга')

#     print('жалпы сумма: ',total)



# on = 0 
# ters = 0 
# jup = 0 
# tak = 0 
# summa = 0 
# h = []
# on_list =[]
# for i in range(1,11):
#     print(i,'сан')
#     sany = int(input('сан жаз: '))
#     h.append(sany)
#     summa += sany
#     if sany >0:
#         print('- он сан')
#         on += 1
#         on_list.append(sany)
#     elif sany <0:
#         print('- терс сан')
#         ters += 1
#     if sany %2==0:
#         print('- жуп сан')
#         jup += 1
#     else:
#         print('- так сан')
#         tak += 1
# print('он сандар',on)
# print('терс сан',ters)
# print('жуп сандар',jup)
# print('так сандар',tak)
# print('суммасы',summa)
# print('чон сан',max(h))
# print('кичине чан',min(h))
# print('он сандардын тизмеси:',on_list)

# while True:
#     print('---МЕНЮ---\n')
#     print('1.добавить контакт: ')
#     print('2.прочитать файл: ')
#     print('3.искать контакт: ')
#     print('4.закончить!')
#     choice = input('выберите что-то из меню: ')

#     if choice =='1':
#         name = input('имя человека: ')
#         phone = input('номер телефона: ')
#         with open('contacts.csv','a',encoding='utf-8')as file:
#             file.write(name + ':' + phone + '\n')
            

#     elif choice == '2':
#         with open('contacts.csv','r',encoding='utf-8')as file:
#             contacts = file.readlines()
#         print(contacts)
    
#     elif choice =='3':
#         seach = input('Введите имя которще хотите найди: ')
#         with open('contacts.csv','r',encoding='utf-8')as file:
#             for line in contacts:
#                 if seach in line:
#                     print('Нашли: ',line.strip())

#     elif choice =='4':
#         print('До сведения!')
#         break
#     else:
#         print('не правильный выбор:')



# class Cat:
#     def speak(self):
#         return "Мияу!"


# class Cow:
#     def speak(self):
#         return "Мөө!"


# class Duck:
#     def speak(self):
#         return "Кряк!"


# animals = [Cat(), Cow(), Duck()]

# for animal in animals:
#     print(animal.speak())



# class student:
#     def introduce(self):
#         print('Мен окуучумун')

# student1 = student()
# student1.introduce()


# class Cat:
#     def meaw(self):
#         print('Мияу')
# cat1 = Cat()
# cat1.name = ' Томико'

# print(f'Мышыктын аты: {cat1.name}')
# cat1.meaw()


# class Phone:
#     def call(self):
#         print("Чалуу жүрүп жатат...")

# phone1 = Phone()
# phone1.brand = "Samsung"

# phone2 = Phone()
# phone2.brand = "iPhone"

# phone1.call()
# phone2.call()

# class Dog:
#     def bark(self):
#         print("Ав-ав!")

#     def sleep(self):
#         print(" ит  уктап жатат...")
# dog = Dog()
# dog.bark()
# dog.sleep()


# class Student:
#     def introduce(self):
#         print('Мен окуучумун')
#     def study(self):
#         print('Мен сабак окууп жатам ')

# student = Student()
# student.introduce()
# student.study()

# class Chicken:
#     def __init__(self):
#         self.eggs = 0

#     def sound(self):
#         print("Ку-ка-ре-ку / Кыт-кыт!")

#     def lay_egg(self):
#         self.eggs += 8
#         print(f"Жумурткалардын саны: {self.eggs}")


# chicken = Chicken()
# chicken.sound()
# chicken.lay_egg()


# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price

#     def info(self):
#         print(f'Товардын аты: {self.name}')
#         print(f'Товардын баасы: {self.price}')

# product1 = Product('Нан', 30)
# product1.info()


# class Book:
#     def __init__(self,title,author,price):
#         self.title = title
#         self.author = author
#         self.price = price

#     def info(self):
#         print(f'китептин аты: {self.title}')
#         print(f'Автору: {self.author}')
#         print(f'китептин баасы: {self.price}')

# book1 = Book('Ак-кеме', 'Чынгыз.A',500)
# book1.info()



# class phone:
#     def __init__(self,brand,model,price):
#         self.brand = brand
#         self.model = model
#         self.price = price

#     def info(self):
#         print(f'телефондун маркасы: {self.brand}')
#         print(f'модели: {self.model}')
#         print(f'баасы: {self.price}')

# pro1 = phone('iPhone', '15 pro',68000)
# pro1.info()

# class Employee:
#     def __init__(self,name,position,salary):
#         self.name = name
#         self.position = position
#         self.salary = salary
#     def show_info(self):
#         print(f'аты: {self.name} Кызматы: {self.position} Айлыгы: {self.salary}')
    

# emplo1 = Employee('Айбек','програмист',60000)
# emplo1.show_info()


# class Rectangle:
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width

#     def area(self):
#         return self.length * self.width

#     def perimeter(self):
#         return 2 * (self.length + self.width)

# r = Rectangle(5, 3)
# print('Аянты:', r.area()) 
# print('Периметри:', r.perimeter())


# class Student:
#     def __init__(self, name, age, math, python):
#         self.name = name
#         self.age = age
#         self.math = math
#         self.python = python

#     def show_info(self):
#         print(f'Аты:  {self.name}')
#         print(f'Жашы: {self.age}')
#         print(f'Математика: {self.math}')
#         print(f'Python: {self.python}')

#     def average(self):
#         return (self.math + self.python) / 2

# s = Student('Aida', 16, 5, 4)
# s.show_info()
# print('Орточо баа:', s.average())


# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount

#     def show_balance(self):
#         print("Баланс:", self.balance)

# account = BankAccount("Азамат", 1000)
# account.deposit(500)
# account.show_balance()


# class BankAccount:
#     def init(self, account, balance = 0):
#         self.account_number = account
#         self.balance = balance
#     def deposit(self, amount):
#         self.balance += amount
#         print(f"{amount} сом салынды. Жаңы баланс: {self.balance} сом")
#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print(f"{amount} сом алынды. Жаңы баланс: {self.balance} сом")
#         else:
#             print("Баланс жетишсиз!")
#             return get_owner

# bank_account1 = BankAccount("1234", 10000)
# bank_account1.deposit(500)
# bank_account1.withdraw(600)
# get_owner = input("Ээси ким: ")


# class BankAccount:
#     def init(self, account, balance = 0):
#         self.account_number = account
#         self.balance = balance
#     def deposit(self, amount):
#         self.balance += amount
#         print(f"{amount} сом салынды. Жаңы баланс: {self.balance} сом")
#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print(f"{amount} сом алынды. Жаңы баланс: {self.balance} сом")
#         else:
#             print("Баланс жетишсиз!")
#             return get_owner
# bank_account1 = BankAccount("1234", 10000)
# bank_account1.deposit(500)
# bank_account1.withdraw(600)
# get_owner = input("Ээси ким: )
# 
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age  # вызывается setter

#     @property
#     def age(self):
#         return self._age

#     @age.setter
#     def age(self, value):
#         if value < 0:
#             print("Возраст не может быть отрицательным!")
#         else:
#             self._age = value


# student = Student("Алина", 17)

# student.age = 18
# print(student.age)

# student.age = -5
# print(student.age)


# class BankCard:
#     def __init__(self, balance, pin):
#         self.__balance = balance
#         self.__pin = pin

#     def get_balance(self, entered_pin):
#         if entered_pin == self.__pin:
#             return self.__balance
#         print("PIN-код туура эмес!")
#         return None

#     def set_balance(self, new_balance):
#         if new_balance < 0:
#             print("Баланс терс сан боло албайт!")
#             return
#         self.__balance = new_balance

# card = BankCard(1000, "1234")

# print(card.get_balance("1234"))  


# class  Vehicle:
#     def move(self):
#         print('Транспорт кыймылдап жатат!')

# class Car(Vehicle):
#     def honk(self):
#         print('машина журуп баштады')

# class Motorcycle(Vehicle):
#     def wheelie(self):
#         print('машина токтоду!')

# a1 = Car()
# a2 = Motorcycle()

# a1.move
# a2.move

# a1.honk()
# a2.wheelie()

# class Animal:
#     def eat(self):
#         print('Жаныбар тамак жейт')
# class Dog(Animal):
#     def bark(self):
#         print('Ит уруп жатат!')
# class Cat(Animal):
#     def meaw(self):
#         print('Мышык мияу дейт!')

# dog = Dog()
# cat = Cat()
# cat.eat()
# dog.bark()
# cat.meaw()

# class Vehicle:
#     def move(self):
#         print('Транспорт кыймылдап жатат!')
# class Car(Vehicle):
#     def honk(self):
#         print('Бип-бип!')
# class Motorcycle(Vehicle):
#     def start_engine(self):
#         print('Машина журо баштады!')


# car = Car()
# motorcycle = Motorcycle()
# car.move()
# car.honk()
# motorcycle.move()
# motorcycle.start_engine()

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def introduce(self):
#         print(f"Менин атым {self.name}, мен {self.age} жаштамын.")

# class Student(Person):
#     def study(self):
#         print(f"{self.name} окуп жатат.")

# class Teacher(Person):
#     def teach(self):
#         print(f"{self.name} сабак отуп жатат.")

# person = Person('Наби',21)
# student = Student('Нуни',17)
# teacher = Teacher('Исхак',23)

# person.introduce()
# student.introduce()
# student.study()
# teacher.introduce()
# teacher.teach()
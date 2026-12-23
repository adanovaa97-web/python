
# price = float(input("Товардын баасын жазыныз:"))
# quantity = int(input("канча даана алдыныз: "))
# total_cost = price * quantity

# print("жалпы баасы:", total_cost)
# print(^-^ * 30)


# sep=разделить, end=закончить строку
# print("задача :" ,5, 5, 5, sep="", end="")
# print("маленкий")

# print('play \t g\n a\n m\n e\n')

# print("результат:", 5**7)
#чтобы округлить число до 2 знаков после запятой
# print("результат:", 5//3) 

# b = "hello five !"
# for i in b:
#     if i == "!":
#         print("yes")



# run = None

# for i in "hello":
#     if i == "l":
#         run = True
#         break
# else:
#     run = False

# print(run)

# ret ="hello world"
# if "4" in ret:
#     print("ye")

# a = 0
# ret = "hello word"
# for i in ret:
#     if i == "l":
#         a+=1

#         print("столько:" ,a)

# for b in range(1,7):
#     print(b)

# Создаем пустой список
# user_list = []

#  Допустим, хотим добавить 3 числа от пользователя
# for i in range(3):
#     val = (input("Введите числа: "))
#     user_list.append(val)

# print("Ваш итоговый список:", user_list)

# 1 тапшырма
# for i in range(1,10):
#     print(i)

# 1 задание 
# for a in range(1, 6):
#     print(a)

# 2 задание
# for b in range(1,11):
#     print(b)

# 3 задание
# for d in range(10,0,-1  ):
#     print(d)

# 4 задание
# for a in range(2,22,2):
#     print(a)

# 5 задание
# summa = 0 
# for i in range(1,11):
#     summa += i
# print("Сумма:", summa)

# 6 задание
# for i in range(1,11):
#     print(i*5)

# 7 задание
# summa = 0 
# for i in range(1,11):
#     summa += i
# print("Сумма:", summa)

# 8 задание
# for a in range(5):
#     print("hi👋")

# 9 задание
# names = ["Alice", "Bob", "Charlie", "David", "Eva"]
# for name in names:
#     print(name)

# 10 задание
# for i in range(1,11):
#     print(i*2)

# 11 задание
# num = 1 
# while num <= 5:
#     print(num)
#     num += 1

# 12 задание
# n = 5
# while n >=1:
#     print(n)
#     n -= 1

# 13 задание
# pas_pin = "1234"
# pin = ""
# while pin != pas_pin:
#     pin = input("PIN-кодду териниз: ")

# 14 задание
# summa = 0 
# i = 1
# while i <= 5:
#     summa += i 
#     i += 1
# print(summa)

# 15 задание
# i = 1 
# while i <=5:
#     print("hi👋")
#     i += 1

# num = [2,4,1,89,"hi","may"]
# num.append(100)
# print(num)


# class Cat:
#     def __init__(self,name,age):
#         self.name = "Томико"
#         self.age = 1
#     def info(self):
#         print(f'Имя кошки: {self.name} ему столько {self.age} лет')

# cat2 = Cat('Томико',1)
# cat2.info()

# class Phone:
#     def __init__(self,brand,price):
#         self.brand = brand
#         self.price = price
# phone1 = Phone('iPhone',80000)
# phone2 = Phone('samsung',50000)

# print(phone1.brand,phone1.price )

# class student:
#     def __init__(self,name,age,phone):
#         self.name = name
#         self.age = age
#         self.phone = phone
# student1 = student('Алина',17,'0998088820')
# student2('Айбек',18,'890005433')

# print(student1.name,student1.age,student1.phone)



# class Shape:
#     def area(seif):
#         print("")

# class Circle(Shape):
#     def __init__(self, a):
#         self.a = a
#     def area(self):
#         print(f'Тегеректин аянты {3.14 * self.a ** 2}')

# class Rectangle(Shape):
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b
#     def area(self):
#         print(f'Тик торт бурчтуктун аянты {self.a * self.b}')

# shapes = [Circle(5), Rectangle(54,2)]
# for i in shapes:
#     i.area()


secret = 7
while True:
    number = int(input('Угадай число: '))
    if number == secret:
        print('Правильно!')
        break
    print('не угадала , попробуй ещё')
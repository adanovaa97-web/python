# product_name = input("товардын аты: ")
# price = float(input("товардын баасы: "))
# quantity = int(input("канча даана алат:"))

# bag = input("пакет керекпи ?(ооба/(product_name)жок): ")

# total = price * quantity
# if bag == "ооба":
#     total = 20
#     print("товардын аты:", product_name)
#     print("жалпы баа:", price * quantity, "сом")
#     print("акыркы толонучу сумма", total, "сом")







# kilometr = float(input("Канча километр жүрдүңүз :"))
# if kilometr < 0:
#    print("Туура эмес аралык")
# else:
#    jalpy_baa = 100 + (kilometr * 25)
#    print(f"Жалпы баа: {jalpy_baa} сом")
# if jalpy_baa > 500:
#    print("Кымбат жол")
# else:
#    print("Жеткиликтүү баа)


# product_name=input("товардын аты:")
# price=float(input("товардын бир даанасынын баасын жазыныз:"))
# quantity=int(input("сатып алынган товардын санын жазыныз:"))

# total=price*quantity
# print(f"жалпы сумма : {total} сом")
# if total >= 3000:
#    discount= total * 0.20
#    final_total=total-discount
#    print(f"сизге 20% арзандатуу берилет! жалпы сумма:{final_total} coм" )
# elif total >= 2000:
#     discount= total * 0.15
#     final_total=total-discount
#     print(f"сизге 15% арзандатуу берилет! жалпы сумма:{final_total} coм")
# elif total >= 1000:
#     discount= total * 0.10
#     final_total=total-discount
#     print(f"сизге 10% арзандатуу берилет! жалпы сумма:{final_total} coм")
# else: 
#     print("сизге арзандатуу берилбейт") 



# 1 тапшырма
# number = float(input("сан киргизиниз : "))
# if number > 0:
#     print("сан он")
# elif number < 0:
#     print("сан терс")
# else: 
#   print("сан ноль")


# 2 тапшырма
# number = int(input("сан киргизиниз:"))
# if number %2 ==0:
#     print("он сан")
# else: 
#     print("терс сан")


# 3 тапшырма
# age = int(input("Введите возраст: "))
# if age < 0:
#     print("не правильный возраст")
# elif age <=12:
#     print("ребенок")
# elif age <=17:
#     print("подросток")
# else:
#     print("взрослый человек")



# 5 тапшырма 
# ball = int(input("баллынызды киргизиниз:"))
# if ball <0:
#     print("канаттандырарлык эмес")
# elif ball <=69:
#     print("канаттандырырлык")
# elif ball <=80:
#     print("жакшы")
# else:
#     print("эн жакшы ")



# 6 тапшырма
# parol = input("Сырсоз: ")
# if parol =="puthon123":
#     print("Кош келиниз")
# else:
#     print("Сыр соз туура эмес!")


# 7 тапшырма
# a = float(input("Биринчи сан: "))
# b = float(input("Экинчи сан: "))

# else:
#     print("Белгисиз амал")


# 9 тапшырма 
# jash = int(input("жашынызды жазыныз:"))
# if jash <0:
#     print("жаш туура эмес")
# elif jash <=6:
#     print("акысыз")
# elif jash <=17:
#     print("100 сом")
# elif jash <=59:
#     print("200 сом")
# else:
#     print("100 сом")


# 11 тапшырма
# login = input("Логин: ")
# parol = input("Пароль: ")
# if login =="admin":
#    if parol =="789056":
#        print("Системанызга кош келиниз😊")
#    else:
#        print("Сыр соз туура эмес !")
# else:
#     print("Колдонуучу табылган жок !")


# 14 тапшырма
# balance = 10000
# amount = int(input("канча акча аласыз ?"))
# if amount <= 0:
#     print("туура эмес сумма :")
# elif amount > balance:
#     print("акча жетишсиз")
# else:
#     balance -= amount
#     print(f"акча берилди {amount},сом")
#     print(f"эсепте калды {balance}")



# 13 тапшырма
# a = float(input("a: "))
# b = float(input("b: "))
# c = float(input("c: "))
# orto = (a+b+c) 
# if orto >80:
#     print("жогорку корсоткуч")
# elif orto >=50:
#     print("орто корсоткуч")
# else: 
#     print("томон корсоткуч")



# 10 тапшырма
# a=float(input("Биринчисин жазыныз:"))
# b=float(input("Экинчисин жазыныз:"))
# c=float(input("Учунчусун жазыныз:"))
# if a+b>c and a+c>b and b+c>a:
#     print("бул уч бурчтук тузулот.")
# else:
#     print("буд уч бурчтук тузулбойт.")


# 15 тапшырма
# let = input("Тандоо киргизиниз (Таш, Кагаз, Кайчы): ")
# let1 = input("Экинчи оюнчу тандоо киргизиниз (Таш, Кагаз, Кайчы): ")
# if let == let1:
# print("Оюн тең чыкты!")
# elif (let == "Таш" and let1 == "Кайчы") or (let == "Кагаз" and let1 == "Таш") or (let == "Кайчы" and let1 == "Кагаз"):
# print("Биринчи оюнчу утту!")
# elif (let1 == "Таш" and let == "Кайчы") or (let1 == "Кагаз" and let == "Таш") or (let1 == "Кайчы" and let == "Кагаз"):
# print("Экинчи оюнчу утту!")
# else:
# print("Ката! Тандоо туура эмес.")



# 16 тапшырма
# Жашыруун санды 7ге барабар кылып сактайбыз
# жашыруун = 7
# сан = int(input("Сан киргиз: "))
# if сан == жашыруун:
    # print() экранга жазуу чыгарат
    # print("Туура таптың!")
# elif сан > жашыруун:
    # print("Чоң сан киргиздиң!"
# else:
#     print("Кичине сан киргиздиң!")



#17 тапшырма
# input() товардын баасын сурайт
# float() текстти бөлчөк санга айландырат (мисалы 1500.50)
# баасы = float(input("Товардын баасы (сом): "))
# if баасы > 1000:
   # акыркы_баа = баасы * 0.9
# else:
   # акыркы_баа = баасы
# print("Акыркы баа:", акыркы_баа, "сом")


#18 тапшырма
# температура = float(input("Температураны киргиз: "))
# if температура < 0:
#     print("Суук")
# elif температура <= 15:
#     print("Салкын")
# elif температура <= 25:
#     print("Жылуу")
# else
#     print("Ысык")
 


# while - шарт чын болсо ушул код кайра-кайра аткарылат 
# 2 тапшырма 
# balance = 500
# while balance > 0:
#     balance -=100 
#     print("Акча чечилди. Картадa" ,balance, "сом калды ")
# print("Балансынызда акча калбады !")

# botareye = 100
# while botareye > 0:
#     botareye -=20
#     print("зарядка", botareye , "%")
# print("зарядка калбады !")


# temp = 0
# while temp <100:
#     temp +=20
#     print("градус", temp , )
# print("суу кайнaды!")


# sport = 0 
# while sport < 5:
#     sport +=1
#     print("машыгуу",sport,)
# print("машыгуу бутуу")




# san = 0 
# araket = 0
# while san != 7:
#     san = int(input("Сан жаз: "))
#     araket += 1
# print("Таптын!",araket,"аракет кылдыныз")


# n1 = 0
# a = 1
# while a != 0:
#     a = int(input("Сан жаз: "))
#     n1 = n1 + a
# print(n1)


# a = 1
# b = 3
# while b <= 10:
#     a = a * b
#     b = b+1
# print(a)



# baa = 1
# sani = 0
# while baa != 0:
#     baa = int(input("Товардын баасы: "))
#     baa = baa + sani
# print(baa)


# baa = 0
# sani = 0
# san = int(input("Товардын баасын киргиз: "))
# while san != 0:
#     baa = baa+san
#     sani += 1
#     san = int(input("дагы: "))
# print("жалпы сумма:", baa)
# print("канча товардын баасын жаздыңыз:", sani)


# a = 0
# while a <= 19:
#     a += 1
#     print(a,"-жуп саан: ")
#     print(a+1,"-так саан: ")
#     a+=2
 

# sum = 0
# count = 0


# mark = int(input("Баллды жазыныз: "))


# while mark != -1:


#     sum = sum + mark


#     count += 1


#     mark = int(input("Баллды жазыныз: "))


# print("Баллдын суммасы:", sum)


# print("Баллдын саны:", count)




# sandar = [8,10,6,45,77,34]



# max = (sandar[0])


# for s in sandar:


#     if s > max:


#         max = s


# print("Эң чоң сан:", max)





# tuura_Pin = "1234"
# pin = ""


# araket = 0


# while araket <3:


#     araket +=1


#     pin = input("PIN-кодду териниз: ")


#     собшение = ["Ваша карта заблокирована!", "Добро пожаловать в кабинет!"]


#     print(собшение[pin == tuura_Pin])



# san = int(input("Эки орунду сан жазыныз: "))


# while san != 0:


#     summa = san % 10 + san // 10


#     print(" цифраларынын суммасы:", summa)


#     san = int(input("Эки орунду сан жазыныз: "))





# new =  ["ananas", "banan", "apelsin", "mandarin", "kiwi"]


# for nevs in new:


#     print(nevs)   




# for i in range(1,21):
#     print(i)




# summa = 0 


# for i in range(1,6):


#     summa += i


# print("Сумма:", summa)



# for i in range(1,6):


#     if i ==3:
#         print(i)




# n = float(input("Умножение таблицасын жазыныз: "))


# for i in range(1,11):


#     print(n, "x", i, "=", n*i)



# name = input("Кимди куттуктоо керек: ")


# count = int(input("Канча жолу куттуктоо керек: "))


# for i in range(count):


#     print("Куттуктайм",name,)



# names = ["Айнура", "Айбек", "Бакыт", "Дастан", "Эрмек"]


# names.append("Жылдыз")


# print(names)



# names = ["Айнура", "Айбек", "Бакыт", "Дастан", "Эрмек"]


# names.append( "Жылдыз")


# for name in names:


#     print(name)


# print("Адамдын аты:", len(name))




# numbers = [5, 2, 9, 1, 7]


# numbers.sort()


# print(numbers)



# numbers = [5, 2, 9, 1, 7]


# numbers.remove(7)


# print(numbers)



# numbers = [5, 2, 9, 1, 7]


# numbers.reverse()


# print(numbers)



# fruits = ["алма", "банан", "киви", "апельсин"]


# print(len(fruits))



# numbers = [5, 2, 9, 1, 7]


# print(numbers.count(2))



# names = []


# for i in range(3):


#     name = input("Атын жазыныз: ")


#     names.append(name)


# print(names)



# numbers = [1, 2, 3, 4, 5]


# even = []


# for i in numbers:


#     if i % 2 == 0:


#         even.append(i)


# print("жуп сандар:", even)



# names = ["Айбек", "Бакыт", "Дастан", "Эрмек", "Жылдыз"]


# names.remove("Эрмек")


# names.remove("Бакыт")


# names.extend(["Айнура", "Саида", "Каныкей"])


# for name in names:


#     print("Адамдын аты:", len(name))



# baa = [87,71,61 , 45, 90, 78, 82, 55, 100, 68, 73 ]


# baa.sort()


# for a in baa:


#     if a >=80:


#         print("жогорку баа:", a)


#     elif a >=71:


#         print("жакшы баа:", a)


#     elif a >=61:


#         print("орто баа:", a)


#     else:


#         print("төмөн баа:", a)




# name = ["Аслан","Чынгыз","Урмат","Алия","Элена","Нуурзада","Ислам",]


# baa = [70,45,90,20,100,55,67]


# baa.sort()


# for a in range(len(name)):


#     j = baa[a]


#     if a >=87 and a <= 100:


#         print(name[a],"Жогорку баа:",j)


#     elif a >=70 and a <= 87:


#         print(name[a],"Жакшы баа:",j)


#     elif a >=60 and a <= 70:


#         print(name[a],"Орто баа",j)


#     else:


#         print(name[a],"Томон баа",j)



# phones = ['Ipohoe','Samsung','Redmi']


# colors = ['blue','black','white']



# for phone in phones:


#     for color in colors:


#         print(phone,'-',color)


# a = 0


# summa = 0


# for i in range(1, 21):


#     if i % 2 == 0:


#         print(i, "- 2ге бөлүнгөн сан")


#         a+=i


#     else:



#         summa += 1



# print("Жуп сандардын суммасы",a)


# print("Так сандардын суммасы:", summa)



# balance = 10000


# a = int(input("канча акча аласыз: "))



# if a > balance:


#     print("Эсепте акча жетишсиз")


# elif a <= 0:


#     print("Туура эмес сумма")


# elif a % 100 != 0:


#     print("Сумма 100гө бөлүнүшү керек")


# else:


#     balance -= a


#     print("Акча берилди: ",a, "сом")



# print("Эсепте калган акча: ",balance ,"сом")




# kilometr = float(input("Канча километр жүрдүңүз :"))



# if kilometr < 0:


#    print("Туура эмес аралык")


# else:


#    jalpy_baa = 100 + (kilometr * 30)


#    print(f"Жалпы баа: {jalpy_baa} сом")



# if jalpy_baa > 500:


#    print("Кымбат жол")


# else:


#    print("Жеткиликтүү баа")



# s = 0


# for i in range(1,6):


#     баа = int(input("Товардын баасы: "))


#     s +=баа


#     if баа > 1000:


#         print("Кымбат товар")


#     else:


#         print("Жеткиликтүү товар")
       


# print("Бардык товардын жалпы баасы:", s)





# age = int(input('жашыныды жазыныз: '))


# student = input('студентсизби же жок ')


# count = int(input('канча белет аласыз: '))


# if age <0 :


#     print('ката !')


# else:


#     if age <= 12:


#        price = 100


#     elif age <=17:


#         price = 150


#     else:


#         price = 250



#         total = price * count


#     if student =='ооба':


#         total *= 0.80


#         print('скидка 20% студенттерге')


#     if count >= 5:


#         total *= 0.90


#     print('скидка 10% ,5 белеттен жогоруу алгандарга')



    # print('жалпы сумма: ',total)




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


# print('он сандардын тизмеси:',on_list)



# name = ['a','b','c','d']


# age = [12,56,78,98]


# for name_age in name:


#     for age_name in age:


#         print(name_age,age_name)
#     print()




# balance = 35000


# pin = '4589'


# for i in range(3):


#     cod = input('pin: ')


#     if cod == pin:


#         break


#     else:


#         print('Ката!')


# else:


#     print('Карта блоктолду!')



# while True:


#     print("1. баланс")


#     print('2.акча алуу')


#     print('3.акча салуу')


#     print('4.чыгуу')



    # ch = input('Тандоо: ')


    # if ch == '1':


    #     print('баланс',balance,'сом')


    # elif ch =='2':


    #     many = int(input('Сумма: '))


    #     print('Сан ктргиз: ')



    #     if many <=0:


    #         print('Катта сумма: ')


    #     elif many >balance:


    #         print('Акча алынды!')


    # elif ch =='3':


    #     many = int(input('Сумма: '))


    #     print('Сан киргииниз: ')



    #     if many <=0:


    #         print('ката сумма!')


    #     else:


    #         balance += many


    #         print('акча салынды!')


    # elif ch =='4':


    #     print('кош бол!')


    #     break


    # else:


    #     print('туура эмес тандоо!')



# name = input('окуучунун атын жазуу: ')
# age = int(input('окуучунун жашын жазыныз: '))
# baa = int(input('окуучунун баасын жазыныз: '))
# with open('student.txt','w', encoding='utf-8') as file:
#     file.write(f'аты жону: {name}\n')
#     file.write(f'жашы: {age}\n')
#     file.write(f'алган баалы: {baa}\n')
# print('\nМалымат файлга ийгиликтуу сакталды!')

# with open('student.txt','r',encoding='utf-8')as file:

#     content = file.read()

# print('\n---окуучунун маалыматы--')
# print(content)




# def calculate_grade(a,b,c):
#     agv = (a + b + c)/3

#     if agv >= 80:
#         print("мыкты")
#     elif agv >= 60:
#         print("Жакшы")
#     elif agv >= 40:
#         print("Канааттандырарлык")
#     else:
#         print("экзаменден отподу!")
#     return agv

# name =input('атынызды жазыныз: ')
# a = int(input("1-экзамен: "))
# b = int(input("2-экзамен: "))
# c = int(input("3-экзамен: "))
# agv = calculate_grade(a,b,c)
# print(name,'орточо балл: ',agv)



# prices = [500,1200,300,2500,800,400,6700]
# count = 0
# summa = 0
# for a in prices:
#     if a > 1000:
#         print('1000 сомдон кымбат товарлар: ',a)
#     elif a < 500:
#         print('500 сомдон арзан товарлар: ',a)
#         count += 1 
#     summa += a
# if summa > 5000:
#     summa *= 0.90
#     print('арзандатуу 10% ')

# print('500 сомдон арзан товар',count)
# print('жалпы сумма: ',summa )

# MENU = {
#     'аш': 150,
#     'лагман': 180,
#     'самса': 60,
#     'чай': 30,
#     'сок': 50,
# }
# money = 2000
# zakaz = []
# total = 0
# discount = 0

# for name in MENU:
#     print(name, '-', MENU[name], 'сом')
# print('Заказды аяктоо учун : стоп')

# while True:
#     food = input('Тамак тандоо: ').lower()  # Кичине тамгага өткөрүү

#     if food == 'стоп':
#         break

#     # Менюда бар-жогун текшерүү
#     if food not in MENU:
#         print('КАТА: мындай тамак жок!')
#         continue

#     price = MENU[food]
#     count = int(input('Санын киргизиниз: '))

#     # Санды текшерүү
#     if count <= 0:
#         print("КАТА: сан 0 дон чон болушу керек!")
#         continue

#     print('Кошулду:', food)
#     zakaz.append([food, price, count])
#     total = total + price * count

# if total == 0:
#     print('Заказ жок.')
# else:
#     if total > 500:
#         discount = total * 0.05
#     final = total - discount

    # if final > money:
    #     print('Акча жетпейт! Керек:', final, 'сом, бар:', money, 'сом')
    #     print('Заказ кабыл алынган жок.')
    # else:
    #     money = money - final
    #     print('\n=== ЧЕК ====')
    #     # Бардык заказдарды тизмеден алып чыгаруу
    #     for item in zakaz:
    #         f_name, f_price, f_count = item
    #         print(f_name, f_count, 'x', f_price, '=', f_count * f_price, 'сом')
    #     print('---------')
    #     print('Жалпы сумма:', total, 'сом')
    #     print('Арзандатуу:', discount, 'сом')
    #     print('Толонуучу:', final, 'сом')
    #     print('Калган акча:', money, 'сом')
    #     print('Рахмат!')


# balance = 20000
# correct_pin = "1234"
# attempts = 3

# limit = 10000
# limit1 = 100
# mon = 0
# last_operation = 'Азырынча операция жок'

# while attempts > 0:
#     pin = input("PIN-кодду киргизиңиз: ")

#     if pin == correct_pin:
#         print("Система ачылды!")
#         break
#     else:
#         attempts -= 1
#         print("PIN-код туура эмес!")
#         print("Калган аракет:", attempts)

# if attempts == 0:
#     print("Карта бөгөттөлдү!")

# else:
#     while True:
#         print("\n--- БАНКОМАТ ---")
#         print("1. Балансты көрүү.")
#         print("2. Акча алуу")
#         print("3. Акча салуу")
#         print("4. Акыркы операцияны көрүү.")
#         print("5. Программадан чыгуу.")


#         choice = input("Тандооңуз: ")

#         if choice == "1":
#             print("Балансыңыз:", balance, "сом")

#         elif choice == "2":
#             amount = int(input("Канча акча аласыз: "))

#             if amount <= 0:
#                 print("Сумма туура эмес!")

#             elif amount % 100 != 0:
#                 print("Сумма 100гө бөлүнүшү керек!")

#             elif amount > balance:
#                 print("Эсепте акча жетишсиз!")

#             elif mon + amount > limit:
#                 left = limit - mon
#                 print("Күндүк лимит ашты! Бүгүн дагы", left, "сом ала аласыз.")

#             else:
#                 balance -= amount
#                 mon += amount
#                 last_operation = f'Акча алынды {amount} сом'
#                 print("Акча берилди!")
#                 print("Калган баланс:", balance)

#         elif choice == "3":
#             amount = int(input("Канча акча саласыз: "))

#             if amount <= 0:
#                 print("Сумма туура эмес!")
#             else:
#                 balance += amount
#                 last_operation = f'Акча алынды {amount} сом'
#                 print("Акча салынды!")
#                 print("Жаңы баланс:", balance)


#         elif choice == "4":
#             print("Акыркы операция", last_operation)

#         elif choice == '5':
#             print('Программа чыгуу')
#             break 

#         else:
#             print("Туура эмес тандоо!")

# while True:
#     name = input('Адамдын атын киргизииз (stop - токтотуу): ')

#     if name.lower() == 'stop':
#         print('Маалымат киргизуу токтотулду!')
#         break
#     phone = input('Телефон номер киргизиниз: ')

#     with open('contacts.txt','a',encoding='utf-8') as file:
#         file.write(name + '-' + phone + '\n')
#     print('Байланыш ийгиликтуу сакталды!\n')

# with open('contacts.txt','r',encoding='utf-8') as file:
#     contacts = file.readlines()

# print('\n---СТУДЕНТ ТУУРАЛУУ МААЛЫМАТ---')
# print(contacts)

# while True:
#     name = input('Адамдын атын киргизииз (stop - токтотуу): ')

#     if name.lower() == 'stop':
#         print('Маалымат киргизуу токтотулду!')
#         break
#     phone = input('Телефон номер киргизиниз: ')

#     with open('friends.txt','a',encoding='utf-8') as file:
#         file.write(name + '-' + phone + '\n')
#     print('Байланыш ийгиликтуу сакталды!\n')

# with open('friends.txt','r',encoding='utf-8') as file:
#     friends = file.readlines()

# print('\n---СТУДЕНТ ТУУРАЛУУ МААЛЫМАТ---')
# print(friends)



# for i in range(1,4):
#     print(i,"досун")
#     name = input('Досундун аты: ')
#     phone = input('телефон номери: ')

#     with open('friends.txt','a',encoding='utf-8') as file:
#         file.write(f'Аты: {name}\n')
#         file.write(f'номери: {phone}\n')

#     with open('friends.txt','r',encoding='utf-8') as file:
#         friends = file.read()

# print('\n---ДОСТОРУН  ТУУРАЛУУ МААЛЫМАТ---')
# print(friends)


# for i in range(3):
#     name = input("Чыгымдын атын киргиз: ")
#     summa = input("Суммасын киргиз: ")
#     with open("expenses.txt", "a", encoding="utf-8") as file:
#         file.write(f"{name} - {summa} сом\n")

#     with open("expenses.txt", "r", encoding="utf-8") as file:
#         expenses = file.read()
# print("\nБардык чыгымдар:")
# print(expenses)


# try:
#     number = float(input('1 сан: '))
#     num = float(input('2 сан: '))
#     print(number / num)
# except ValueError:               
#     print('Туура санды киргизиңиз!')
# except ZeroDivisionError:
#     print('Экинчи сан нөлгө барабар болбошу керек!')


# 3- тапшырма
# price = {'кофе': 120, 'чай': 50, 'самса': 70, 'лагман': 220}
# name = input('Тамак же суусундуктун атын жаз: ')
# try:
#     print(f' Баасы: {price[name]} сом')
# except KeyError:
#     print('Мындай тамак жок!')

# 2- тапшырма
# frutes = ['яблоко ','груша','банан','вишня','абрикос',]
# try:
#     index = int(input('Индекс киргиз(0-4):'))
#     print(frutes[index])
# except IndexError:
#     print('Ката: мындай индекс жок✖️')




# try:
#     birth_year = int(input("Введите год рождения: "))
#     current_year = datetime.now().year

#     if birth_year < 0 or birth_year > current_year:
#         raise ValueError

#     age = current_year - birth_year
#     print("Ваш возраст:", age)

# except ValueError:
#     print("Ошибка: введите правильный год.")


# 3- тапшырма
# try:
#     count = int(input('Канча сабактын баасын киргизесин: '))
#     total = 0
#     for a in range(count):
#         total += float(input(f'{a+1}- сабактан баасы: '))
#     print(f'орточо баа: {total / count}')
# except ValueError:               
#     print('Туура санды киргизиңиз!')
# except ZeroDivisionError:
#     print('Экинчи сан нөлгө барабар болбошу керек!')  
#       
# 6- тапшырма
# balans = 15000
# try:
#     a = int(input('картадан канча акча алас: ')) 
#     if a <= 0:
#         print('Суума: 0 дон коп болсун !')  
#     elif a > balans:
#         print(f'акча жетишсиз, учурдагы баланс: {balans} сом') 
#     else:
#         balans -= a
#         print(f'Акча алынды. Жаны баланс {balans}')
# except ValueError:
#     print('Катта: Сан киргиз: ')

# 7- тапшырма
# file_n = input('файлдын атын жаз (мисалы contacts.txt): ')
# try:
#     file = open(file_n, 'r',encoding='utf-8')
#     contacts = file.read()
#     file.close()
#     print('файлдын мазмуну:')
#     print(contacts)
# except FileNotFoundError:
#     print('файл табылган  жок!')

# 8- тапшырма
# try:
#     summa = int(input('Жалпы сумма: '))
#     san = int(input('катышыуучулардын саны: '))
#     натыйжа = summa / san
#     print('ар бирине мынча ',натыйжа,'сом тийет')
# except (ValueError,ZeroDivisionError):
#     print('Туура эмес маалымат! Сан киргизиниз жана катышуучулардын саны 0 болбосун!')

# try:
#     a = float(input('1 сан: '))
#     b = float(input('2 сан: '))
#     amal = input("amal('+'/'*'-''): ")
#     if amal =='+':
#         print(a+b)
#     elif amal =='/':
#         print(a/b)
#     elif amal =='*':
#         print(a*b)
#     else:
#         print(a-b)
#     print('жыйынтык: ',amal)
# except ValueError:               
#     print('Туура санды киргизиңиз!')
# except ZeroDivisionError:
#     print('Экинчи сан нөлгө барабар болбошу керек!')

# import random

# kokustuk_san = random.randint(1, 100)
# print(f"1ден 100гө чейинки кокустук сан: {kokustuk_san}")

# import math

# san = float(input("Сан киргизиңиз: "))

# if san >= 0:
#     tamyr = math.sqrt(san)
#     print(f"{san} санынын квадраттык тамыры: {tamyr}")
# else:
#     print("Терс сандан чыныгы квадраттык тамыр чыкпайт!")


# import random

# # Компьютер 1ден 10го чейин бир сан тандайт
# qupuia_san = random.randint(1, 10)
# boljo = int(input("1ден 10го чейин бир сан тапкыла: "))

# if boljo == qupuia_san:
#     print("Азаматсың! Туура таптың!")
# else:
#     print(f"Таба албай калдың. Мен {qupuia_san} санын ойлогом.")

# import random
# kokustuk_kubik = random.randint(1, 6)
# print(f"Түшкөн сан: {kokustuk_kubik}")


# import random
# loto = random.randint(100,999)
# print(f'сиздин лоторея номериниз:{loto}')

# import math

# san = 7.3
# print(math.ceil(san))
# print(math.floor(san))



# import math

# a = int(input("Товарлардын саны:"))
# b = int(input("Бир кутуга баткан товар: "))

# kutu = math.ceil(a / b)
# print(f"Сизге {kutu} куту керек.")


# 3
# import random
# tuura = 0
# for i in range(5):
# a = random.randint(1, 20)
# b = random.randint(1, 20)
# jyiyntyk = int(input(f"{a} + {b} ="))

# if jyiyntyk == a + b:
# print("Туура")
# tuura += 1
# else:
# print(f"Ката")
# print(f"Туура жооптор: {tuura}")


# 5
# import math
# r= float(input("R = "))
# print("L =", round(2 * math.pi * r, 2))
# print("S =", round(math.pi * r ** 2, 2))


# 1
# import random
# oyunchu = 0
# komp = 0
# for i in range(5):
# a = random.randint(1, 6)
# b = random.randint(1, 6)
# print(f"Оюнчу: {a}, Компьютер: {b}")
# if a > b:
# oyunchu += 1
# elif b > a:
# komp += 1

# print(f"Оюнчу: {oyunchu}, Компьютер: {komp}")
# if oyunchu > komp:
# print("Оюнчу жеңди")
# elif komp > oyunchu:
# print("Компьютер жеңди")
# else:
# print("Тең")



# while True:
#     name = input('атын жаз (токтотуш учун стоп): ')
#     if name.lower() == 'стоп':
#         print('маалымат жазуу токтотулду ')
#         break
#     phone = input('номер жаз: ')

#     with open('marks.csv','a',encoding='utf-8')as file:
#         file.write(name + '-' + phone + '\n')

#     print('маалымат сакталды: \n')

# with open('marks.csv','r',encoding='utf-8')as file:
#     marks = file.readlines()

# print('---МААЛЫМАТ САКТАЛДЫ---\n')
# print(marks)

   


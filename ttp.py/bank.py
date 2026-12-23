# def calculate_average(numbers):
#     if not numbers:
#         return 0
#     total = 0
#     for num in numbers:
#         total +=num
#     return total / len(numbers)


# balance = 5000
# amount=int(input("канча акча аласыз ?"))

# if amount <= 0:
#    print("туура эмес сумма :")
# elif amount > balance:
#    print("акча жетишсиз")
# elif amount %100 !=0:
#    print("100 сомдук бирдик менен алууга болот")
# else: 
#     balance -= amount
#     print(f"акча берилди {amount},сом")
#     print(f"эсепте калды {balance}")



# kwh = float(input("Бир айда канча кВт⋅саат колдондуңуз : "))

# if kwh < 0:
#     print("Ката: туура эмес көрсөткүч.")
# elif kwh <= 100:
#     cost = kwh * 1
#     print(f"Төлөнүүчү сумма: {cost} сом")
# elif kwh <= 200:
#     cost = 100 + (kwh - 100) * 2
#     print(f"Төлөнүүчү сумма: {cost} сом")
# else:
#     cost = 100 + 200 + (kwh - 200) * 3
#     print(f"Төлөнүүчү сумма: {cost} сом")


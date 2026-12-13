elma = 3
muz = 5
if elma > muz :
    print("Elma muzdan pahalidir")
else:
    print("Muz elmadan pahalidir")

i = 0
while i < 6 :
    i+=1
    if i == 3:
        continue
    print(i)


i = 0
while i < 2 :
    print(i)
    i+=2
else :
    print("While bitti")


sayi = int(input("Bir sayi giriniz : "))
if sayi > 0:
    print("Sayi pozitif")
elif sayi == 0:
    print("Sayi sifira esit")
else:
    print("Sayi negatif")

son1 = float(input("1-sonni kiriting: "))
son2 = float(input("2-sonni kiriting: "))
if son1 > son2:
    print("1-son katta:", son1)
elif son1 < son2:
    print("2-son katta:", son2)
else:
    print("Ikkala son teng.")
yosh=input("yoshingizni kititing: ")
if yosh >= 18:
    print("siz balog'at yoshiga yettingiz")
elif yosh <= 16:
    print("siz mars it schoolda o'qiy olasiz")
else yosh = 17:
    print("siz haqingizda o'ylab ko'ramiz")
ism=input("ismingizni kititing: ")
if yosh >= 18:
    print("hush kelibsiz",ism)
elif yosh <= 17:
    print("hush kelmapsiz",ism)
else :
    print("hush kelmapsiz",ism)
ortacha1=floor(input("birinchi sonni kiriting: "))
ortacha2=floor(input("ikkinchi sonni kiriting: "))
ortacha3=floor(input("uchinchi sonni kiriting: "))
print((ortacha1+ortacha2+ortacha3) / 3)
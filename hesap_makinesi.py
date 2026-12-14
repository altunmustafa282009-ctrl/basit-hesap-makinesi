print("Basit Hesap Makinesi")

sayi1 = float(input("Birinci sayiyi giriniz: "))
sayi2 = float(input("Ikinci sayiyi giriniz: "))
islem = input("Islem seciniz (+, -, *, /): ")

if islem == "+":
    print("Sonuc:", sayi1 + sayi2)
elif islem == "-":
    print("Sonuc:", sayi1 - sayi2)
elif islem == "*":
    print("Sonuc:", sayi1 * sayi2)
elif islem == "/":
    if sayi2 != 0:
        print("Sonuc:", sayi1 / sayi2)
    else:
        print("Hata: Bir sayi sifira bolunemez!")
else:
    print("Gecersiz islem!")

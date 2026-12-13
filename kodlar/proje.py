
#Istenen degerin alt ve ust sinirlara göre karsilastirmasini yapan fonksiyon

def kontrol(deger, alt, ust=float('inf'), tip="tam sayilar"):
    if deger < alt or deger > ust:
        if ust == float('inf'):
            print(f"{alt} ve uzeri {tip} icin gecerlidir")
        else:
            print(f"{alt}-{ust} arasi {tip} icin gecerlidir")
        return False
    return True

# Kullanicidan renk almayı saglayan fonksiyon

def renksec(renk):
    print(f"{renk} seciniz:\n")
    Kirmizi = sayi_al("Kirmizi (0-255)", 0, 255)    
    Yesil = sayi_al("Yesil (0-255)", 0, 255)
    Mavi = sayi_al("Mavi (0-255)", 0, 255)
    return Kirmizi, Yesil, Mavi

def sayi_al(isim, alt, ust=float('inf'), ondalik=False):
    while True:
        try:
            girdi = input(f"{isim}: ")
            deger = float(girdi) if ondalik else int(girdi)
            
            # ondalik True ise tipe "ondalikli sayilar", degilse "tam sayilar" yazar
            mesaj_tipi = "ondalikli sayilar" if ondalik else "tam sayilar"
            
            if kontrol(deger, alt, ust, tip=mesaj_tipi):
                return deger
        except ValueError:
            print("Gecersiz girdi, uygun formatta sayi giriniz.")

#Kullanicidan desen secmesini isteyen fonksiyon

def secim():
    while True: #Kullanıcı 1-5 arası tam sayı girmezse bir daha sorması için while döngüsü
        print("Hangi sekli olusturmak istersiniz?\n")
        print("1-Satranc Deseni")
        print("2-Cizgili Desen")
        print("3-Gradyan Geçiş Deseni")
        print("4-Yatay 3 Şeritli Bayrak")
        print("5-Daire Deseni\n")

        try:    #İlk dener, hata alırsa while döngüsünden dolayı tekrar dener
            desen = int(input("Karar: "))
        except ValueError:
            print("Gecersiz girdi")
            continue
        return desen

while True: 
    desen = secim()  #Kullanicidan deseni fonksiyon ile secer
    while kontrol(desen,1,5) == False:
        desen = secim()  

    yukseklik = sayi_al("Yükseklik (Pozitif Tam Sayılar): ",1)
    genislik = sayi_al("Genişlik (Pozitif Tam Sayılar)",1)


    
    with open("gorsel.ppm", "w") as dosya:  #"gorsel.ppm" adlı dosyayı oluşturur
        
        #PPM formatının kurallarını yazdırır

        dosya.write("P3\n") #Renkli (RGB) görüntünün düz metin (ASCII) olarak yazıldığını söyler.
        dosya.write(f"{genislik} {yukseklik}\n")  #Resmin Boyutları
        dosya.write("255\n")    #Her rengin alabileceği en büyük değer
        
        if(desen == 1):     # Secilen desen "1-Satranc Deseni" ise bu if blogu calisir
            Kirmizi1, Yesil1, Mavi1 = renksec("1. Renk")
            Kirmizi2, Yesil2, Mavi2 = renksec("2. Renk")
        

            # Satir + Sütün kontrol edilmesinin nedeni ilk döngüde sadece satırların gezilmesi, böylece ardaşık bir örüntü elde ederiz

            for satir in range(yukseklik): 
                for sutun in range(genislik):
                    if((satir + sutun)%2==0):   #Satır ve sütün toplamı çiftse ilk rengi işaretler
                        dosya.write(f"{Kirmizi1} {Yesil1} {Mavi1} ")
                    else:   #Tek ise ikinci renk ile işaretler
                        dosya.write(f"{Kirmizi2} {Yesil2} {Mavi2} ")

                dosya.write("\n")
        
        elif(desen == 2):   # Secilen desen "2-Cizgili Desen" ise bu if blogu calisir
            Kirmizi1, Yesil1, Mavi1 = renksec("1. Renk")
            Kirmizi2, Yesil2, Mavi2 = renksec("2. Renk")
        
            for satir in range(yukseklik):
                for sutun in range(genislik):
                    if(satir%2==0):     #Satır çiftse ilk renk ile yatay çizgiler oluşturur
                        dosya.write(f"{Kirmizi1} {Yesil1} {Mavi1} ")
                    else:   #Çift değilse, yani tekse ikinci renk ile yatay çizgiler oluşturur
                        dosya.write(f"{Kirmizi2} {Yesil2} {Mavi2} ")

                dosya.write("\n")   # İlk ifin
        elif(desen == 3):   # Secilen desen "3-Gradyan Geçiş Deseni" ise bu if blogu calisir
            Kirmizi1, Yesil1, Mavi1 = renksec("1. Renk")
            Kirmizi2, Yesil2, Mavi2 = renksec("2. Renk")
        
            for satir in range(yukseklik):
                for sutun in range(genislik):
                    
                    oran = sutun/(genislik-1)   # Her döngüde oran artacak
                    
                    Kirmizi = int(Kirmizi1+(Kirmizi2-Kirmizi1)*oran)    
                    Yesil = int(Yesil1 + (Yesil2-Yesil1)*oran)  # Her renk için ilk renkten farkın oranı kadar ekleme yapacak ve en sonda 2. renge ulaşılacak oran 1 olacak
                    Mavi = int(Mavi1 + (Mavi2-Mavi1)*oran)
                    
                    dosya.write(f"{Kirmizi} {Yesil} {Mavi} ")

                dosya.write("\n")
        elif(desen == 4):   # Secilen desen "4-Yatay 3 Şeritli Bayrak" ise bu if blogu calisir
            Kirmizi1, Yesil1, Mavi1 = renksec("1.Renk")
            Kirmizi2, Yesil2, Mavi2 = renksec("2.Renk")
            Kirmizi3, Yesil3, Mavi3 = renksec("3.Renk")

            for satir in range(yukseklik):
                for sutun in range(genislik):
                    if satir<yukseklik // 3 : # Döngünün bulunduğu satır, tüm yüksekliğin üçte birinden küçükse ilk renk,
                        dosya.write(f"{Kirmizi1} {Yesil1} {Mavi1} ")
                    elif satir< 2 * yukseklik // 3: #   Üçte ikisinden küçükse ikinci renk,
                        dosya.write(f"{Kirmizi2} {Yesil2} {Mavi2} ")
                    else:   #   Geri kalan kısıma da 3. renk
                        dosya.write(f"{Kirmizi3} {Yesil3} {Mavi3} ")
                dosya.write("\n ")
        elif(desen == 5):   # Secilen desen "5-Daire Deseni\n" ise bu if blogu calisir

            oran = sayi_al("Oran (0-1)", 0, 1, ondalik=True)   # Dairenin boyutunun orani

            kucukKenar = min(yukseklik,genislik)    # Eger kullanici yukseklik ile genislik degerleri arasi farki cok girerse dairenin disari tasmasini onlemek icin en kucuk ile hesap yapariz. Aynı zamanda bize sigabilecek en buyuk capi verir

            # Her iki degerden 1 cikarmamizin nedeni yukseklik ve genislik degerlerinin 0'dan baslamasidir
            merkezYukseklik = (yukseklik-1)/2   
            merkezGenislik = (genislik-1)/2
            
            Kirmizi1, Yesil1, Mavi1 = renksec("1.Renk")
            Kirmizi2, Yesil2, Mavi2 = renksec("2.Renk")

                
            for satir in range(yukseklik):
                for sutun in range(genislik):
                        
                    uzaklik = ((satir-merkezYukseklik)**2+(sutun-merkezGenislik)**2)**0.5   #Pisagor hesabi ile bulunan sutun ve satirin cemberin merkezine olan uzakligi
                        
                    if(uzaklik < kucukKenar/2*oran):     # 0-1 arasindaki oran if blogunun calisabilecegi alani kisitlar. Oran buyuk ise cember de buyuk olur. 1 degeri girilirse daire kenarlara deger
                        dosya.write(f"{Kirmizi1} {Yesil1} {Mavi1} ")
                    else:
                        dosya.write(f"{Kirmizi2} {Yesil2} {Mavi2} ")
                
                dosya.write("\n")
        
        print("Gorsel olusturuldu")

    while True: #   While döngüsünde görsel tekrar oluşturulsun mu soruluyor
        devam = input("Yeni görsel oluşturmaya devam etmek istiyor musunuz? (e/h): ").lower().strip()
        if devam in ["e", "h"]:
            break
        print("Lütfen sadece 'e' veya 'h' giriniz.")

    if devam == "h":          # iç while ile aynı hizada (girinti)
        print("Program sonlandırıldı")
        break                 # dıştaki ana döngüyü kırar

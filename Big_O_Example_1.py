#Fonksiyonu tanımlıyoruz
def toplam_ve_carpim_hesapla(dizi):
    """
    Bu fonksiyon, verilen bir listenin (dizi) elemanlarinin 
    toplamini ve carpimini hesaplar ve ekrana yazdirir.

    Zaman Karmaşıklığı: O(n)
    ----------------------
    Analiz:
    Fonksiyon, 'dizi' adlı girdinin her bir elemanını tek tek gezmek için
    bir adet for döngüsü kullanır. Dizideki eleman sayısı 'n' ise, döngü
    'n' defa çalışır. Döngü içindeki toplama ve çarpma işlemleri sabit
    zamanlıdır (O(1)). Bu nedenle, algoritmanın toplam çalışma süresi
    doğrudan girdi dizisinin boyutuyla orantılıdır. Sonuç olarak, zaman
    karmaşıklığı O(n)'dir.

    """
    toplam = 0
    carpim = 1

    #Dizideki her bir eleman için döngü başlatıyoruz 
    for eleman in dizi:
        toplam += eleman #Toplamı güncelliyoruz
        carpim *= eleman #Carpimi güncelliyoruz

    #Sonuclari ekrana yazdiriyoruz
    print(f"Dizinin elemanlari toplami: {toplam}")
    print(f"Dizinin elemanlari carpimi: {carpim}")

#Fonksiyonu test etmek için bir örnek liste oluşturalım
ornek_dizi = [1, 2, 3, 4, 5]

#Fonksiyonu cagıralım
toplam_ve_carpim_hesapla(ornek_dizi)
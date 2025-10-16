def ciftleri_yazdir(dizi):
    """
    Bu fonksiyon, verilen bir listenin elemanlarından oluşabilecek
    tüm olası çiftleri ekrana yazdırır.

    Zaman Karmaşıklığı: O(n²)
    -----------------------
    Analiz:
    Fonksiyon, 'dizi' adlı girdinin her bir elemanını, yine aynı dizinin
    tüm elemanlarıyla eşleştirmek için iç içe geçmiş iki adet for döngüsü
    kullanır. Dış döngü, dizinin 'n' elemanı için 'n' defa çalışır. İç
    döngü de dış döngünün her bir adımı için tekrar 'n' defa çalışır.
    Bu nedenle, toplam işlem sayısı yaklaşık olarak n * n = n² olur.
    Girdi boyutu 'n' arttıkça, işlem sayısı karesiyle orantılı olarak
    artar. Sonuç olarak, zaman karmaşıklığı O(n²)'dir (Kuadratik Zaman).
    """
    print("Dizideki tüm olası çiftler:")
    for ilk_eleman in dizi: # Bu döngü n defa çalışır
        for ikinci_eleman in dizi: # Bu döngü de n defa çalışır
            # print işlemi dış döngünün her adımı için n defa yapılır.
            print(f"({ilk_eleman}, {ikinci_eleman})")

#Test
ornek_dizi = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
ciftleri_yazdir(ornek_dizi)
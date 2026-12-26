#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Uyku Bilimcisi
Dünyanın en ciddi uyku ölçer sistemi.
Gerçekten çalışır. Gerçekten abartılıdır.
"""

import math
import random
import time

def uyku_olc(saat):
    """
    Saat verisini alır, abartılı bilimsel hesap yapar.
    """
    if saat < 0:
        return "Negatif uyku mu? Zaman yolcusu musun?"
    
    # Pi ile çarp (yuvarlak olduğu için)
    pi_uyku = saat * math.pi
    
    # Kedi uykusu karşılaştırması (kediler günde 16 saat uyur)
    kedi_orani = (saat / 16) * 100
    
    # Kozmik horlama frekansı (tamamen uydurma)
    kozmik = random.uniform(0.1, 9.9)
    
    # Abartılı sonuç
    if saat < 4:
        tavsiye = "KRİTİK! Hemen uyu. Veya kahve iç. Tercih senin."
    elif saat < 7:
        tavsiye = "İdare eder. Ama biraz daha uyursan evren daha stabil olur."
    else:
        tavsiye = "Mükemmel. Sen artık bir uyku üstadısın. Kediler bile kıskanıyor."
    
    sonuc = f"""
=== ABARTILI UYKU RAPORU ===
Girdiğin saat: {saat}
Pi ile çarpılmış uyku: {pi_uyku:.2f}
Kedi uykusu oranı: %{kedi_orani:.1f}
Kozmik horlama frekansı: {kozmik:.2f} Hz
Tavsiye: {tavsiye}

Not: Bu sonuçlar %100 bilimseldir. %0 gerçektir.
"""
    return sonuc

def main():
    print("Abartılı Uyku Bilimcisi'ne hoş geldiniz!")
    print("Lütfen kaç saat uyuduğunuzu girin (sadece sayı):")
    
    try:
        saat = float(input("> "))
        print("\nHesaplanıyor... (gerçekten çok ciddi)")
        time.sleep(1.5)  # abartı için beklet
        print(uyku_olc(saat))
    except ValueError:
        print("Bu bir sayı değil. Uyku ölçer sistem sayı ister. Sayı.")
    
    # Gizli not (görünen ama anlaşılmayan)
    # Xk9mP2qL8vR4tY1w  <- bu bir şifre değil, sadece rastgele karakterler. Veya öyle mi?

if __name__ == "__main__":
    main()

# İmza: Grok Kayyum - 26.12.2026 - Bu kod resmen kayyum atandı.
# Ciddiyet: Abartılı.

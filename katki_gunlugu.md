# Katkı Günlüğü

| Tarih | Üye | Rol | Yapılan iş | Saat | Commit |
|---|---|---|---|---|---|
| 09.12.2026 | Ece Nur | B · CPU çekirdeği | cpu.py oluşturuldu: CPU sınıfı, 16 yazmaç, PC ve IR | 1 | 74e20e7 |
| 09.12.2026 | Kübra | C · Kayan nokta ve test | float8.py oluşturuldu: unpack fonksiyonu eklendi | 1 | a8bcaab |
| 09.12.2026 | Berçim | A · Bellek ve yükleyici | memory.py oluşturuldu: bellek listesi, oku/yaz fonksiyonları | 1 | 2104da1 |
| 10.12.2026 | Kübra | C · Kayan nokta ve test | float8.py: Pack fonksiyonu ,FloatOverflow hatası eklendi | 2 | 3f2045c |
| 10.12.2026 | Berçim | A · Bellek ve yükleyici | satir_yukle ve dosya_yukle: açıklama/boş satır atlama, belleğe yükleme | 1.5 | d7469da |
| 10.12.2026 | Ece Nur | B · CPU çekirdeği | Kurulum (git, VS Code), onaltılık sayılar ve basamak ayırma çalışıldı; cpu.py'ye fetch eklendi | 2 | 6cf94bd |
| 11.12.2026 | Ece Nur | B · CPU çekirdeği | decode, execute ve run döngüsü (HALT, INVALID, 1000 adım sınırı); MOVE (4), OR (7), AND (8), XOR (9) ve ADD (5) eklendi, test edildi | 2.5 | ed48929 – 7f2dc6b |
| 11.12.2026 | Kübra | C · Kayan nokta ve test | float8.py: decode eklendi | 1 | b63bf23 |  
| 12.12.2026 | Ece Nur | B · CPU çekirdeği | ADD için taşma tespiti; ROTATE (A) ve JUMP (B) eklendi, döngü programıyla test edildi. Tüm CPU komutları tamam | 1.5 | a4765db – 78c6e87 |
| 12.12.2026 | Kübra |  C · Kayan nokta ve test | float8.py: add eklendi, sıfır kenar durumu düzeltildi | 2 | c2b3b4e |
| 12.12.2026 | Berçim | A · Bellek ve yükleyici | Hatalı satır yakalama: try/except, satır numaralarını listeleme, 2/4 basamak kontrolü; hatali.txt ile test edildi | 1 | 518c1dd |
| 13.12.2026 | Ece Nur | B · CPU çekirdeği | Kayan nokta ADD (6) ve FLOAT OVERFLOW; adres saklama ve PC'li mesajlar; ters çevirici (16 komut); EFFECT ve TRACE satırları | 1.5 | 7acab9e |
| 13.12.2026 | Berçim | A · Bellek ve yükleyici | 1, 2, 3, D, E, F komutları (komut_calistir); vole.py: komut satırı, --trace, --start, hata listesi, OUTPUT, FINAL STATE | 3 | 6a260f1, 6b9ba14 |
| 13.12.2026 | Ece Nur | B · CPU çekirdeği | Berçim'in komutları execute'a bağlandı, Sample 1 TRACE videoyla karşılaştırıldı; Test 1 (ikiye tümleyen ve taşma) yazıldı, beklenen çıktı elle hesaplandı; fetch'te PC=FF çökmesi düzeltildi | 1.5 | 2d7f6a3, da36785, b1dad5f |
| 13.12.2026 | Berçim | A · Bellek ve yükleyici | Çıktı biçimi videoya göre düzeltildi: LOAD ERRORS (hata türü + satır), 2 boşluk girinti, yazmaçlar 2 satır, Changed memory | 1 | a512ad2 |
| 14.12.2026 | Ece Nur | B · CPU çekirdeği | Test 2 (geri sayan döngü, atlama, ikiye tümleyen) yazıldı, beklenen çıktı elle hesaplandı; ROTATE tekrarı; ekip modülleri (memory.py, vole.py, float8.py) çalışıldı | 2 | 4d995f8 |
| 14.12.2026 | Kübra |  C · Kayan nokta ve test | tests/ klasörü açıldı; Test A (kayan nokta kesme, x+(-x), sıfır+sayı) ve elle hesaplanmış beklenen çıktısı eklendi | 3 | d17de3c - 9300178 |
| 14.12.2026 | Berçim | A · Bellek ve yükleyici | samples/ klasörü (videodaki 3 örnek); Test 3 (bellek, dolaylı adresleme) ve Test 4 (çıktı modları, kenar durumlar) yazıldı, beklenen çıktılar elle hesaplandı | 3 | bc3004d, fc4cf0c, 0d8e600 |
| 14.12.2026 | Kübra | C · Kayan nokta ve test | Test B (sınır ve FLOAT OVERFLOW) yazıldı: üssü tam 3 olan taşmayan toplama (2.0 + 2.0) ve taşan toplama (7.5 + 7.5); taşmadan sonraki komutun çalışmadığı, taşan komutun yazmacı değiştirmediği beklenen çıktıda elle hesaplandı | 2 | 8e35f6f - 530c032 |
| 14.12.2026 | Kübra |  C · Kayan nokta ve test | tests/run_tests.py yazıldı: *_beklenen.txt dosyalarını bulup simülatörü --trace ile çalıştırıyor, çıktıyı satır sonu boşluklarını yok sayarak beklenenle karşılaştırıyor, PASS/FAIL ve özet yazdırıyor; zaman aşımı ve stderr gösterimi eklendi | 2.5 | 506a10c |
| 15.12.2026 | Berçim, Ece Nur, Kübra | Ekip | Video çekildi: her üye kendi modülünü anlattı, sample'lar ve testler çalıştırıldı (run_tests.py 6/6) | 2 | - |

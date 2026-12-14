# Calistirma (depo kokunden):
# python tests/run_tests.py

import glob
import os
import subprocess
import sys


def satirlari_temizle(metin):
    satirlar = [satir.rstrip() for satir in metin.splitlines()]
    while satirlar and satirlar[-1] == "":
        satirlar.pop()
    return satirlar


def main():
    tests_klasoru = os.path.dirname(os.path.abspath(__file__))
    depo_koku = os.path.dirname(tests_klasoru)
    vole_yolu = os.path.join(depo_koku, "vole.py")

    desen = os.path.join(tests_klasoru, "*_beklenen.txt")
    beklenen_dosyalar = sorted(glob.glob(desen))

    if not beklenen_dosyalar:
        print("Hic *_beklenen.txt dosyasi bulunamadi.")
        sys.exit(1)

    gecen = 0
    toplam = len(beklenen_dosyalar)

    for beklenen_yol in beklenen_dosyalar:
        program_yol = beklenen_yol.replace("_beklenen.txt", ".txt")
        program_goreli = os.path.relpath(program_yol, depo_koku)

        if not os.path.exists(program_yol):
            print(f"FAIL: {program_goreli} -> HATA: Program dosyasi bulunamadi!")
            continue

        try:
            sonuc = subprocess.run(
                [sys.executable, vole_yolu, program_yol, "--trace"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=10,
                cwd=depo_koku,
            )
        except subprocess.TimeoutExpired:
            print(f"FAIL: {program_goreli} -> ZAMAN ASIMI (10 saniyeyi asti, sonsuz dongu olabilir)")
            continue

        gercek_satirlar = satirlari_temizle(sonuc.stdout)

        with open(beklenen_yol, "r", encoding="utf-8") as f:
            beklenen_satirlar = satirlari_temizle(f.read())

        if gercek_satirlar == beklenen_satirlar and sonuc.returncode == 0:
            print(f"PASS: {program_goreli}")
            gecen += 1
        else:
            print(f"FAIL: {program_goreli}")
            if sonuc.stderr.strip():
                print("  Hata Ciktisi (stderr):")
                for hata_satiri in sonuc.stderr.strip().splitlines():
                    print(f"    {hata_satiri}")

            max_uzunluk = max(len(beklenen_satirlar), len(gercek_satirlar))
            for i in range(max_uzunluk):
                beklenen_s = beklenen_satirlar[i] if i < len(beklenen_satirlar) else "<SATIR YOK>"
                gercek_s = gercek_satirlar[i] if i < len(gercek_satirlar) else "<SATIR YOK>"
                if beklenen_s != gercek_s:
                    print(f"  Ilk fark {i + 1}. satirda:")
                    print(f"    Beklenen: {repr(beklenen_s)}")
                    print(f"    Gelen   : {repr(gercek_s)}")
                    break

    print(f"\n{gecen}/{toplam} gecti")

    if gecen == toplam:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()

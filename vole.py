import sys
import memory
from cpu import CPU

argumanlar = sys.argv[1:]
if len(argumanlar)== 0:
    print("Kullanim:python vole.py program.txt [--trace] [--start XY]")
    sys.exit()

dosya_adi= argumanlar[0]
izleme_acik= "--trace"in argumanlar

baslangic= 0
if "--start" in argumanlar:
    try:
        sira= argumanlar.index("--start")
        baslangic= int (argumanlar[sira+1],16 )
        if baslangic <0 or baslangic > 0xFF:
            raise ValueError
    except:
        print("HATA: --start icin gecerli bir adres verin(00-FF)")
        sys.exit()

try:
    hatalar= memory.dosya_yukle(dosya_adi)
except:
    print("HATA: dosya acilamadi:", dosya_adi)
    sys.exit()

if len(hatalar) >0:
    for satir_no in hatalar:
        print(f"ERROR: invalid line {satir_no}")
    sys.exit()

ilk_bellek= memory.bellek.copy()

cpu= CPU(memory.bellek)
cpu.pc= baslangic
cpu.run()

print("OUTPUT:")
for cikti in cpu.output:
    print(cikti)

if izleme_acik:
    print("TRACE:")
    print("  STEP PC IR    INSTRUCTION           EFFECT")
    for satir in cpu.trace:
        print(satir)

print("FINAL STATE:")
print(f"{cpu.message} after {cpu.steps} steps")

yazmaclar= ""
for i in range(16):
    yazmaclar = yazmaclar + f"R{i:X}={cpu.registers[i]:02X} "
print(yazmaclar)

for adres in range(256):
    if memory.bellek[adres] != ilk_bellek[adres]:
        print(f"[{adres:02X}]={memory.bellek[adres]:02X}")

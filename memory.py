bellek= [0]*256

def oku(adres):
    return bellek[adres]

def yaz(adres, deger):
    bellek[adres]= deger

def satir_yukle(satir):
    temiz= satir.split(";")[0]
    parcalar= temiz.split(":")
    adres= int(parcalar[0].strip(), 16)
    deger= parcalar[1].strip()
    if len(deger)== 4:
        yaz(adres, int(deger[0:2], 16))
        yaz(adres+ 1, int(deger[2:4], 16))
    else:
        yaz(adres, int(deger, 16))

def dosya_yukle(dosya_adi):
    dosya= open(dosya_adi)
    for satir in dosya:
        temiz= satir.split(";")[0].strip()
        if temiz== "":
            continue
        satir_yukle(satir)
    dosya.close()
    

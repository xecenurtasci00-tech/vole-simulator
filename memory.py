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
    elif len(deger)==2:
        yaz(adres, int(deger,16))
    else:
        raise ValueError("gecersiz deger")

def dosya_yukle(dosya_adi):
    hatalar= []
    satir_no= 0
    dosya= open(dosya_adi)
    for satir in dosya:
        satir_no= satir_no+ 1
        temiz= satir.split(";")[0].strip()
        if temiz== "":
            continue
        try:
            satir_yukle(satir)
        except:
            hatalar.append(satir_no)
    dosya.close()
    return hatalar

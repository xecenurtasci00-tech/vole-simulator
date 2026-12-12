class FloatOverflow(Exception):
    pass
def unpack(sayi):
    isaret=(sayi>>7)&1
    us=(sayi>>4)&7
    mantis=sayi&15
    return isaret, us, mantis
def pack(isaret, us, mantis):
    
    return((isaret&1)<<7)| ((us&7)<<4)| (mantis&15)
def decode(sayi):
    isaret, us, mantis= unpack(sayi)
    if mantis==0:
        return 0.0
    gercek_us= us-4
    kesir_degeri= mantis/16.0
    sonuc=kesir_degeri*(2**gercek_us)
    if isaret==1:
        sonuc= -sonuc
    return sonuc
    
def add(sayi1, sayi2):
    isaret1, us1, mantis1 =unpack(sayi1)
    isaret2, us2, mantis2 =unpack(sayi2)
    
    if mantis1==0 and mantis2==0:
        return 0
    if mantis1 == 0:
        us1 = us2
    if mantis2 == 0:
        us2 = us1
        
    while us1<us2:
        mantis1>>=1
        us1= us1+1
    while us1>us2:
        mantis2>>=1
        us2= us2+1
        
    us=us1
    
    if isaret1==1:
        mantis1 = -mantis1
    if isaret2==1:
        mantis2 = -mantis2
    
    toplam_mantis= mantis1+mantis2
    
    if toplam_mantis==0:
        return 0
    if toplam_mantis<0:
        isaret_sonuc= 1
        toplam_mantis=-toplam_mantis
    else:
        isaret_sonuc=0
        
    while toplam_mantis>=16:
        toplam_mantis>>=1
        us= us+1
        
    while toplam_mantis<8:
        toplam_mantis<<=1
        us=us-1
        
    if us<0:
        return 0
    if us>7:
        raise FloatOverflow("FLOAT OVERFLOW")
        
    return pack(isaret_sonuc, us, toplam_mantis)
    
if __name__=="__main__":
    i, u, m= unpack(88)
    print(i, u, m)
    print(pack(i, u, m))
    print (decode(88))
    toplam= add(88, 88)
    print(toplam, decode(toplam))

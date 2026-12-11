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
if __name__=="__main__":
    i, u, m= unpack(88)
    print(i, u, m)
    print(pack(i, u, m))
    print (decode(88))

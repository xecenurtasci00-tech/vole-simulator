class FloatOverflow(Exception):
    pass
def unpack(sayi):
    isaret=(sayi>>7)&1
    us=(sayi>>4)&7
    mantis=sayi&15
    return isaret, us, mantis
def pack(isaret, us, mantis):
    if mantis==0:
        return 0
    if us<0:
        return 0
    if us>7:
        raise FloatOverflow("Float Overflow")
    return((isaret&1)<<7)| ((us&7)<<4)| (mantis&15)
if __name__=="__main__":
    i, u, m= unpack(88)
    print(i, u, m)
    print(pack(i, u, m))
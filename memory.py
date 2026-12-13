import float8
bellek= [0]*256



def oku(adres):
    return bellek[adres]

def yaz(adres, deger):
    bellek[adres]= deger

def hex_mi(yazi):
    if yazi == "":
        return False
    for harf in yazi:
        if harf not in "0123456789ABCDEFabcdef":
            return False
    return True

def satir_yukle(satir):
    temiz = satir.split(";")[0].strip()
    if ":" not in temiz:
        raise ValueError(f"missing ':' in '{temiz}'")
    parcalar = temiz.split(":")
    adres_yazi = parcalar[0].strip()
    deger = parcalar[1].strip()
    if not hex_mi(adres_yazi) or not hex_mi(deger):
        raise ValueError(f"invalid hex value '{temiz}'")
    if len(adres_yazi) != 2:
        raise ValueError(f"invalid address '{temiz}'")
    adres = int(adres_yazi, 16)
    if len(deger) == 4:
        if adres == 0xFF:
            raise ValueError(f"address out of range '{temiz}'")
        yaz(adres, int(deger[0:2], 16))
        yaz(adres + 1, int(deger[2:4], 16))
    elif len(deger) == 2:
        yaz(adres, int(deger, 16))
    else:
        raise ValueError(f"invalid value length '{temiz}'")    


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
        except Exception as hata:
            hatalar.append(f"Line {satir_no}: {hata}")
            
    dosya.close()
    return hatalar

def komut_calistir(cpu):
    if cpu.opcode== 0x2:
        cpu.registers[cpu.r]= cpu.xy
    elif cpu.opcode== 0x1:
        cpu.registers[cpu.r]= oku(cpu.xy)
    elif cpu.opcode== 0x3:
        yaz(cpu.xy, cpu.registers[cpu.r])
    elif cpu.opcode== 0xD:
        cpu.registers[cpu.r] = oku(cpu.registers[cpu.t])
    elif cpu.opcode == 0xE:
        yaz(cpu.registers[cpu.t], cpu.registers[cpu.r])
    elif cpu.opcode == 0xF:
        deger = cpu.registers[cpu.r]
        if cpu.t ==0:
            cpu.output.append(f"{deger:02X}")
        elif cpu.t ==1:
            if deger >=128:
                deger= deger - 256
            cpu.output.append(str(deger))
        elif cpu.t == 2:
            cpu.output.append(chr(deger))
        elif cpu.t == 3:
            cpu.output.append(str(float8.decode(deger)))
            
        

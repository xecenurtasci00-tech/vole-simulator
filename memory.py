import float8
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
        

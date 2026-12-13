
import float8
import memory
class CPU:
    def __init__(self,memory):
        self.registers = [0]* 16
        self.pc =0
        self.ir =0
        self.memory =memory
        self.halted= False
        self.message =""
        self.overflow = False
        self.adres = 0
        self.trace = []
        self.output = []



    def fetch(self):
        self.ir= self.memory[self.pc] * 0x100 + self.memory[(self.pc +1) % 0x100 ]
        self.pc = (self.pc + 2) % 0x100
    def decode(self):
        self.opcode= self.ir//0x1000
        self.r= (self.ir // 0x100) % 0x10
        self.s= (self.ir // 0x10) % 0x10
        self.t= self.ir % 0x10
        self.xy= self.ir % 0x100
    def execute(self):
        self.overflow = False
        if self.opcode == 0xC:
            self.halted = True
            self.message = f"HALT at PC={self.adres:02X}"
        elif self.opcode == 0:
            self.halted = True
            self.message = f"INVALID INSTRUCTION at PC={self.adres:02X}"
        elif self.opcode == 0x4:
            self.registers[self.t] = self.registers[self.s]
        elif self.opcode == 0x7:
            self.registers[self.r] = self.registers[self.s] | self.registers[self.t]
        elif self.opcode == 0x8:
            self.registers[self.r] = self.registers[self.s] & self.registers[self.t]
        elif self.opcode == 0x9:
            self.registers[self.r] = self.registers[self.s] ^ self.registers[self.t]
        elif self.opcode == 0x5:
            a = self.registers[self.s]
            b = self.registers[self.t]
            sonuc = (a + b) % 0x100
            self.registers[self.r] = sonuc
            if a < 0x80 and b < 0x80 and sonuc >= 0x80:
                self.overflow = True
            if a >= 0x80 and b >= 0x80 and sonuc < 0x80:
                self.overflow = True
        elif self.opcode == 0xA:
            sayi = self.registers[self.r]
            sayac = 0
            while sayac < self.t:
                dusen = sayi % 2
                sayi = sayi // 2
                sayi = sayi + dusen * 0x80
                sayac += 1
            self.registers[self.r] = sayi
        elif self.opcode == 0xB:
            if self.registers[self.r] == self.registers[0]:
                self.pc = self.xy
        elif self.opcode in (0x1,0x2,0x3,0xD,0xE,0XF):
            memory.komut_calistir(self)
        elif self.opcode == 0x6:
            try:
                self.registers[self.r]= float8.add(self.registers[self.s],self.registers[self.t])
            except float8.FloatOverflow:
                self.halted = True
                self.message = f"FLOAT OVERFLOW at PC={self.adres:02X}"
    def disassemble(self):
        if self.opcode == 0x5:
            return f"ADD R{self.r:X} <- R{self.s:X} + R{self.t:X}"
        elif self.opcode == 0xC:
            return "HALT"
        elif self.opcode == 0x7:
            return f"OR R{self.r:X} <- R{self.s:X} OR R{self.t:X}"
        elif self.opcode == 0x8:
            return f"AND R{self.r:X} <- R{self.s:X} AND R{self.t:X}"
        elif self.opcode == 0x9:
            return f"XOR R{self.r:X} <- R{self.s:X} XOR R{self.t:X}"
        elif self.opcode == 0x4:
            return f"MOVE R{self.t:X} <- R{self.s:X}"
        elif self.opcode == 0xB:
            if self.r == 0:
                return f"JUMP {self.xy:02X}"
            else:
                return f"JUMP {self.xy:02X} IF R{self.r:X} = R0"
        elif self.opcode == 0xA:
            return f"ROTATE R{self.r:X} {self.t:X}"
        elif self.opcode == 0x2:
            return f"LOAD R{self.r:X} <- {self.xy:02X}"
        elif self.opcode == 0x1:
            return f"LOAD R{self.r:X} <- [{self.xy:02X}]"
        elif self.opcode == 0x3:
            return f"STORE [{self.xy:02X}] <- R{self.r:X}"
        elif self.opcode == 0x6:
            return f"ADDF R{self.r:X} <- R{self.s:X} + R{self.t:X}"
        elif self.opcode == 0xD:
            return f"LOAD R{self.r:X} <- [R{self.t:X}]"
        elif self.opcode == 0xE:
            return f"STORE [R{self.t:X}] <- R{self.r:X}"
        elif self.opcode == 0x0:
            return f"INVALID"
        elif self.opcode == 0xF:
            if self.t == 0:
                return f"OUT R{self.r:X} as hex"
            elif self.t == 1:
                return f"OUT R{self.r:X} as signed"
            elif self.t ==2:
                return f"OUT R{self.r:X} as char"
            else:
                return f"OUT R{self.r:X} as float"
    def effect(self,eski_yazmaclar,eski_bellek,eski_cikti):
        degisenler = []

        for i in range(16):
            if self.registers[i] != eski_yazmaclar[i]:
                degisenler.append(f"R{i:X}={self.registers[i]:02X}")
        for adres in range(256):
            if self.memory[adres] != eski_bellek[adres]:
                degisenler.append(f"[{adres:02X}]={self.memory[adres]:02X}")
        if len(self.output) > eski_cikti:
            degisenler.append(f"output: {self.output[-1]}")
        if self.overflow:
            degisenler.append("overflow")

        return ", ".join(degisenler)


    def run(self):
        self.steps=0
        while self.halted == False:
            if self.steps== 1000:
                self.halted = True
                self.message = f"STEP LIMIT REACHED at PC={self.pc:02X}"
            else:
                self.adres = self.pc
                self.fetch()
                self.decode()
                eski_yazmaclar = list(self.registers)
                eski_bellek = list(self.memory)
                eski_cikti = len(self.output)
                self.execute()
                self.steps += 1
                etki = self.effect(eski_yazmaclar,eski_bellek,eski_cikti)
                adim = f"{self.steps:6}"
                pc = f"{self.adres:02X}"
                komut_kodu = f"{self.ir:04X}"
                komut_yazisi = f"{self.disassemble():<22}"
                self.trace.append(adim+ " " + pc + " " + komut_kodu + "  " + komut_yazisi + etki)






        

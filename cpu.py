
import float8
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


    def fetch(self):
        self.ir= self.memory[self.pc] * 0x100 + self.memory[self.pc +1 ]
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
        elif self.opcode == 0x6:
            try:
                self.registers[self.r]= float8.add(self.registers[self.s],self.registers[self.t])
            except float8.FloatOverflow:
                self.halted = True
                self.message = "FLOAT OVERFLOW"


    def run(self):
        self.steps=0
        while self.halted == False:
            if self.steps== 1000:
                self.halted = True
                self.message = "STEP LIMIT REACHED"
            else:
                self.adres = self.pc
                self.fetch()
                self.decode()
                self.execute()
                self.steps += 1






        

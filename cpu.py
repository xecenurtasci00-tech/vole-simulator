class CPU:
    def __init__(self,memory):
        self.registers = [0]* 16
        self.pc =0
        self.ir =0
        self.memory =memory

    def fetch(self):
        self.ir= self.memory[self.pc] * 0x100 + self.memory[self.pc +1 ]
        self.pc = (self.pc + 2) % 0x100




        

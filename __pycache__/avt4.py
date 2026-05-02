class computershop:
    def __init__(self,r,h):
        self.ram=r
        self.hdd=h
    def poweron(self):
        print("computer switched on...")

    def config(self):
        print(f"{self.ram} of ram and {self.hdd} of HOD")        

com1=computershop("8 gb","500 gb")
com1.config()  

com2=computershop("32 gb","500 gb")
com2.config() 
com1=computershop("8 gb","500 gb")
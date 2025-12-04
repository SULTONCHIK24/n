#     1."Kompyuter" klassini yaratish va undan "Noutbuk" va "Planshet" klasslarini voris qilish.
# # class computer:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model

#     def info(self):
#         return f"Brand: {self.brand}, Model: {self.model}"
# com1=computer("Dell","Inspiron")


# class noutbookl(computer):
#     def __init__(self, brand, model,year):
#         super().__init__(brand, model,)
#         self.year=year
#     def planshet_info(self):
#         return f"noutbook - {self.brend} {self.model}"
# noutbook1=noutbookl("HP","Pavilion",2020)
# print(noutbook1.info())


# class planshet(computer):
#     def __init__(self, brand, model):
#         super().__init__(brand, model)
#     def planshet_info(self):
#         return f"Planshet - {self.brend} {self.model}"
# # plan=planshet("Apple","iPad")
# # print(plan.info())
    
# 2."Xodim" klassini yaratib, undan "Menejer" va "Dasturchi" klasslarini hosil qilish.

# class Xodim:
#     def __init__(self,name,position):
#         self.name=name
#         self.position=position
#     def xodim_malumoti(self):
#         return f"xodim ismi {self.name},lavozimi {self.position} "
# hamshira=Xodim("gulchapchap","dori tarqatuvchi")
# print(hamshira.xodim_malumoti())

# class Dasturchi(Xodim):
#     def __init__(self, name, position,kodlash_tili):
#         super().__init__(name, position)
#         self.kodlash_tili=kodlash_tili
#     def xodim_malumoti(self):
#         return f"{super().xodim_malumoti()} {self.kodlash_tili}mi"
# dastur=Dasturchi("azizi","daturlash","pyton")
# print(dastur.xodim_malumoti())

# class Meniger(Xodim):
#     def __init__(self, name, position,oyligi):
#         super().__init__(name, position)
#         self.oyligi=oyligi
#     def xodim_malumoti(self):
#         return f"{super().xodim_malumoti()} oyigi {self.oyligi}"
# boshqar=Meniger("shaxzot",3,"1000$")
# print(boshqar.xodim_malumoti())

# 3."Transport" klassini yaratib, undan "Avtobus" va "Samolyot" klasslarini meros olish.
# class Transpor:
#     def __init__(self,xarakati,tezligi):
#         self.xarakati=xarakati
#         self.tezligi=tezligi
#     def malumot(self):
#         return f"xarakati {self.xarakati} tezligi {self.tezligi}"
# machine=Transpor("yuradi","100km³")
# print(machine.malumot())
    

# class Aftobus(Transpor):
#     def __init__(self, xarakati, tezligi,turi):
#         super().__init__(xarakati, tezligi)
#         self.turi=turi
#     def malumot(self):
#         return f"{super().malumot()} turi {self.turi} bu aftobus"
# aftobus=Aftobus("yuradi",100,"yerda")
# print(aftobus.malumot())

# class Samalyot(Transpor):
#     def __init__(self, xarakati, tezligi,):
#         super().__init__(xarakati, tezligi)
#     def malumot(self):
#         return f"{super().malumot()} bu samalyot"
# samal=Samalyot("uchadi",1000)
# print(samal.malumot())


 # 4.Vorislikda super() funksiyasidan foydalanish.
# class Bobom:
#     def __init__(self,ism ,yosh):
#         self.ism=ism
#         self.yosh=yosh
#     def meros(self):
#         return f"men {self.ism} yoshim {self.yosh}"

# class Men(Bobom):
#     def __init__(self, ism, yosh):
#         super().__init__(ism, yosh)
#     def meros(self):
#         return f"{super().meros()} merosi manda"



# 5.Voris klassga yangi metod qo‘shib, uni sinash.
class Qosh:
    def __init__(self,son1,son2):
        self.son1=son1
        self.son2=son2
    def qoshish(self):
        return f"{self.son1+self.son2} qoshildi"

class Kopay(Qosh):
    def __init__(self, son1, son2, son3):
        super().__init__(son1, son2)
        self.son3=son3
    def qoshish(self):
        return f"{super().qoshish()} kopaytirish {self.son3*self.son2}"
kopay=Kopay(3,4,5)
print(kopay.qoshish())

#Inheritance-->Vorislik

# class Animal:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     def tovush(self):
#         return f'{self.age} yoshli hayvon {self.name}ning ovozi ......'

# hayvon1=Animal("Chupakabra",1999)
# print(hayvon1.tovush())

# class Dog(Animal):
#     def __init__(self, name, age,rangi):
#         super().__init__(name, age)
#         self.rangi=rangi
    
#     def tovush(self):
#         return f'{self.name} nomli koppakninmg ovozi wooof woof {self.rangi}'
# kuchuk1=Dog("Bobik",4,"pishak rang")
# print(kuchuk1.tovush())

# class Cat(Animal):
#     def __init__(self, name, age, panja):
#         super().__init__(name, age)
#         self.panja=panja
    
#     def tovush(self):
#         return f" {super().tovush()} miaw miaw {self.panja}"

# mushuk1=Cat("Mooosh",3,4)
# print(mushuk1.tovush())







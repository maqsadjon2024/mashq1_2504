#29 - misol
class Camera:
    def __init__(self, mode):
        self.mode = mode
    def capture(self):
        print(f"{self.mode} Rasm olindi")
    def switch_mode(self):
        print(f"{self.mode} Rejim o‘zgardi")

a1 = Camera("Ko'cha")
a1.capture()
a1.switch_mode()


#30 - misol
class Email:
    def __init__(self, adress):
        self.adress = adress

    def send(self):
        print(f"{self.adress} Emaili yuborildi.")
    def receive(self):
        print(f"{self.adress} Emaili qabul qilindi.")

p = Email("birbalo@gmail.com")
p.send()
p.receive()

#31
class Robot:
    def __init__(self, name, energy):
        self.name = name
        self.energy = energy

    def work(self):
        if self.energy > 0:
            print(f"{self.name} ishlayapti (energy: {self.energy})")
            self.energy -= 1
        else:
            print(f"{self.name}: Energiya yo‘q")


r1 = Robot("RobLoX", 3)

r1.work()
r1.work()
r1.work()
r1.work()

#32
class Pet:
    def __init__(self, name, hunger):
        self.name = name
        self.hunger = hunger

    def feed(self):
        self.hunger = 0
        return f"{self.name} to‘yindi"


pet = Pet("Tom", 5)
print(pet.feed())

#33
class Delivery:
    def __init__(self, status):
        self.status = status

    def check(self):
        return "Yetkazildi" if self.status else "Yo‘lda"


b1 = Delivery(True)
b2 = Delivery(False)

print(b1.check())
print(b2.check())

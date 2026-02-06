# 1.0
from abc import ABC, abstractmethod


class Order(ABC):
    def __init__(self, order_id, price):
        self.__order_id = order_id
        self.__price = price

    @property
    def order_id(self):
        return self.__order_id

    @property
    def price(self):
        return self.__price

    @abstractmethod
    def calculate_total(self):
        pass

    def get_order_info(self):
        return f"Order #{self.order_id} - Total: {self.calculate_total()}"

# 1
class FoodOrder(Order):
    servis_fee = 15_000

    def calculate_total(self):
        return self.price + self.servis_fee

# 2
class ElectronicsOrder(Order):
    tax_rate = 0.2

    def calculate_total(self):
        return self.price + (self.price * self.tax_rate)


f1 = FoodOrder(101, 120_000)
e1 = ElectronicsOrder(102, 1_885_000)

orders = [f1, e1]

for order in orders:
    print(order.get_order_info())




# 2.0
class Character(ABC):
    def __init__(self, name, health):
        self.__name = name
        self.__health = health

    @property
    def name(self):
        return self.__name
    
    @property
    def health(self):
        return self.__health
    
    @abstractmethod
    def attack(self):
        pass



    def get_status(self):
        return f"{self.__class__.__name__} {self.name} {self.attack()} Health:{self.health}"

# 1
class Warrior(Character):

    def attack(self):
        return f"attacks with a sword!"
    
# 2
class Mage(Character):

    def attack(self):
        return f"casts a spell!"

# 3
class Archer(Character):

    def attack(self):
        return f"shoots an arrow!"
    

w1 = Warrior("Ali", 300)
m1 = Mage("Vali", 90)
a1 = Archer("Hasan", 120)

ch = [w1, m1, a1]

for c in ch:
    print(c.get_status())
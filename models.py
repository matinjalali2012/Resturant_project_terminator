class User:
    def __init__(self, username:str, name:str, password:str, money:int=0, role:str='user'):
        self.role = role
        self.username:str = username
        self.name:str = name
        self.password:str = password
        self.money:int = money

    def _charge_(self, money:int):
        self.money += money

    def _buy_(self, price:int):
        self.money -= price
    
    def __eq__(self, new_user):
        if self.username == new_user.username and self.password == new_user.password:
            return True
        else:
            return False
        
class Food:
    def __init__(self, name, price):
        self.name:str = name 
        self.price:int = price
    

class Cart:
    def __init__(self, food_list:list[Food]):
        self.foodlist:list[Food] = food_list
        self.cart:dict = {}
        for food in self.foodlist:
            self.cart[food] = 0 

    def add_food(self, food:Food):
        id = -1
        for i in range(len(self.foodlist)):
            if food.name == self.foodlist[i].name:
                id = i
        

        self.cart[self.foodlist[id]] += 1

    def remove_food(self, food:Food):
        id = -1
        for i in range(len(self.foodlist)):
            if food.name == self.foodlist[i].name:
                id = i

        if self.cart[self.foodlist[id]] > 0:
            self.cart[self.foodlist[id]] -= 1

    def buy(self):
        price = 0
        for key in self.cart:
            if self.cart[key] != 0:
                price += self.cart[key] * key.price

        return price

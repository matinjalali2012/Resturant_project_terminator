from models import User
from models import Food

class UserController:
    def __init__(self):
        self.file_name:str = './DataBase/Users.txt'
        self.users:list[User] = []

    def _append_file(self, user:User):
        file = open(self.file_name, 'a+')
        line = f'{user.role}|{user.username}|{user.name}|{user.password}|{user.money}\n'
        file.write(line)
        file.close()

    
    def _read_line(self, line:str):
        temp = line.split('|')
        role = temp[0].strip()
        username = temp[1].strip()
        name = temp[2].strip()
        password = temp[3].strip()
        money = int(temp[4].strip())

        user_object = User(username = username, name = name, password = password, money = money, role = role)
        return user_object
    
    def _update_(self):
        file = open(self.file_name, 'r')
        lines = file.readlines()
        file.close()

        self.users = []
        for line in lines:
            new_user = self._read_line(line)
            self.users.append(new_user)
    
    def _remove_user(self, login_user:User):
        self._update_()

        id = self.find_user_id(login_user)
        self.users.remove(self.users[id])
        self.write_file()

    def write_file(self):
        file = open(self.file_name, 'w+')
        for user in self.users:
            line =  f'{user.role}|{user.username}|{user.name}|{user.password}|{user.money}\n'
            file.write(line)
        file.close()
        self._update_()

    def edit_user(self, login_user:User, new_user:User):
        self._update_()

        id = self.find_user_id(login_user)
        self.users[id] = new_user
        self.write_file()

    def find_user_id(self, login_user)->int:
        id = -1
        for i in range(len(self.users)):
            if login_user == self.users[i]:
                id = i
                return id
    
    def _charge_(self, login_user:User, money:int):
        self._update_()
        id = self.find_user_id(login_user)
        self.users[id]._charge_(money)
        self.write_file()

    def _buy_(self, login_user:User, price:int):
        self._update_()
        id = self.find_user_id(login_user)
        self.users[id]._buy_(price)
        self.write_file()

    def _login_user(self, login_user:User):
        self._update_()

        for user in self.users:
            if user == login_user:
                return user

        return None

class FoodController:
    def __init__(self):
        self.file_name:str = './DataBase/Foods.txt'
        self.foods:list[Food] = []
    
    def add_food(self, new_food:Food):
        file = open(self.file_name, 'a+')
        file.write(f'{new_food.name}|{new_food.price}\n')
        file.close()

    def remove_food(self, food:Food):
        id = -1
        for i in range(len(self.foods)):
            if self.foods[i].name == food.name and self.foods[i].price == food.price:
                id = i
                break

        self.foods.remove(self.foods[i])
        self._write_file()

    def update(self):
        file = open(self.file_name, 'r')
        lines = file.readlines()
        file.close()

        self.foods = []
        for line in lines:
            self.foods.append(self._read_line(line))

    def _read_line(self, line):
        temp = line.split('|')
        name = temp[0].strip()
        price = int(temp[1].strip())
    
        food_obj = Food(name = name, price = price)
        return food_obj

    def _write_file(self):
        file = open(self.file_name, 'w+')
        for food in self.foods:
            file.write(f'{food.name}|{food.price}\n')
        file.close()
        self.update()
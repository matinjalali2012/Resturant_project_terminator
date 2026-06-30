import os
from controllers import UserController
from controllers import FoodController

from models import User
from models import Food
from models import Cart

class ResturantUI:
    def __init__(self):
        self.userController = UserController()
        self.foodController = FoodController()
        self.foodController.update()
        self.myCart = Cart(self.foodController.foods)

    def _menu_(self, login_user:User):
        os.system('cls')
        self.userController._update_()

        user_id = self.userController.find_user_id(login_user)
        login_user = self.userController.users[user_id]

        print(f'Foods List\tyour money: {login_user.money}$')
        print('--------------------------------')
        self.foodController.update()

        for i in range(len(self.foodController.foods)):
            print(f'{i}. {self.foodController.foods[i].name}\t{self.foodController.foods[i].price}$')

        print('--------------------------------')

        food_id = int(input('Choose your favorit food or if you want go back write -1: '))
        if food_id == -1:
            self.main_form(login_user)
        else:
            self.myCart.add_food(self.foodController.foods[food_id])
            self._menu_(login_user)

    def _first_page(self):
        os.system('cls')
        print('Hello User!')
        print('-----------------------------')
        print('Choose one uption.')
        print()
        print('1. Sing up')
        print('2. Login')
        print('3. Exit')
        action = int(input())
        if action == 1:
            self.Add_user_form()
        elif action == 2:
            self.Login_user_form()
        else:
            pass

    def Add_user_form(self):
        os.system('cls')

        print('Add User form.')
        print('-----------------------------')
        username = input('please enter your username: ')
        name = input('please enter your name: ')
        password = input('please enter your password: ')
        new_user = User(username, name , password)
        self.userController._append_file(new_user)
        self._first_page()

    def Login_user_form(self):
        os.system('cls')

        print('Login User form.')
        print('-----------------------------')
        username = input('please enter your username: ')
        password = input('please enter your password: ')
        new_user:User = User(username, '', password)
        user = self.userController._login_user(new_user)

        if type(user) == User:
            self.myCart = Cart(self.foodController.foods)

            if user.role == 'admin':
                self.admin_form(user)
            elif user.role == 'user': 
                self.main_form(user)
        else:
            self._first_page()

    def main_form(self, login_user:User):
        os.system('cls')

        print(f'Hello {login_user.name}')
        print('-----------------------------')
        print('please choose one aption.')
        print('1. Remove')
        print('2. Edit')
        print('3. Charge')
        print('4. Menu')
        print('5. Cart')
        print('6. Exit')
        action = int(input())
        if action == 1:
            self._remove_user_form(login_user)
        elif action == 2:
            self._edit_user_form(login_user)
        elif action == 3:
            self._charge_user_form(login_user)
        elif action == 4:
            self._menu_(login_user)
        elif action == 5:
            self.cart_form(login_user)
        else:
            self._first_page()

    def cart_form(self, login_user):
        os.system('cls')
        self.userController._update_()
        user_id = self.userController.find_user_id(login_user)
        login_user = self.userController.users[user_id]
        price = self.myCart.buy()
        print(f'Your Cart\tYour money: {login_user.money}$\tFoods price: {price}$')
        print('-----------------------------')
        foods_in_cart = []
        i = 0
        for food in self.myCart.cart.keys():
            if self.myCart.cart[food] != 0:
                print(f'{i}. {food.name}\t{self.myCart.cart[food]}')
                foods_in_cart.append(food)
                i += 1
            
        print('-----------------------------')
        id = int(input('please enter id of a food to decrease or -1 to buy or -2 to back: '))
        if id == -1:
            self._buy_cart(login_user)
        elif id == -2:
            self.main_form(login_user)
        else:
            self.myCart.remove_food(foods_in_cart[id])
            self.cart_form(login_user)

    def _buy_cart(self, login_user):
        self.userController._update_()
        user_id = self.userController.find_user_id(login_user)
        login_user = self.userController.users[user_id]
        
        os.system('cls')
        print(f'Buy form\tYour money: {login_user.money}')
        price = self.myCart.buy()
        if login_user.money >= price:
            self.userController._buy_(login_user, price)
            self.myCart = Cart(self.foodController.foods)
            self.main_form(login_user)
        else:
            print('Please charge your money')
            print('1. Charge')
            print('2. Back')
            action = int(input())
            if action == 1:
                self._charge_user_form(login_user)
            else:
                self.main_form(login_user)
 
    def _remove_user_form(self, login_user):
        os.system('cls')
        print('Remove User form')
        print('-----------------------------')
        print('Are you sure?')
        print('1. Yes')
        print('2. No')
        action = int(input())
        if action == 1:
            self.userController._remove_user(login_user)
            self._first_page()
        else:
            self.main_form(login_user)

    def _edit_user_form(self, login_user):
        os.system('cls')
        username = input('please enter your username: ')
        name = input('please enter your name: ')
        password = input('please enter your password: ')

        if login_user.role == 'admin':
            new_user = User(username, name, password, role='admin')
        else:
            new_user = User(username, name, password)

        self.userController.edit_user(login_user,new_user)
        if login_user.role == 'admin':
            self.admin_form(login_user)
        else:
            self.main_form(login_user)

    def _charge_user_form(self, login_user):
        os.system('cls')
        number = int(input('please enter your money: '))
        self.userController._charge_(login_user, number)
        self.main_form(login_user)

    def admin_form(self, login_user:User):
        os.system('cls')

        print(f'Hello Admin {login_user.name}')
        print('-----------------------------')
        print('please choose one aption.')
        print('1. Edit Profile')
        print('2. Edit Menu')
        print('3. Edit Users')
        print('4. Users List')
        print('5. Show Menu')
        print('6. Exit')
        action = int(input())
        if action == 1:
            self._edit_user_form(login_user)
        elif action == 2:
            self.edit_menu_form(login_user)
        elif action == 3:
            self._edit_user_admin_form(login_user)
        elif action == 4:
            self._show_users(login_user)
        elif action == 5:
            self._show_menu(login_user)
        else:
            self._first_page()

    def _show_menu(self, login_user):
        os.system('cls')

        print('Foods List')
        print('--------------------------------')
        self.foodController.update()

        for i in range(len(self.foodController.foods)):
            print(f'{i}. {self.foodController.foods[i].name}\t{self.foodController.foods[i].price}$')
        
        print('--------------------------------')
        id = int(input('please enter -1 to back: '))

        if id == -1:
            self.admin_form(login_user)
        else:
            self._show_menu(login_user)

    def edit_menu_form(self, login_user):
        os.system('cls')

        print('please select an option')
        print('1. Add Food')
        print('2. Delete Food')
        print('3. Back')
        action = int(input())
        if action == 1:
            self.add_food_form(login_user)
        elif action == 2:
            self.delete_food_form(login_user)
        else:
            self.admin_form(login_user)

    def add_food_form(self, login_user):
        os.system('cls')
        name = input('please enter food name: ')
        price = int(input('please enter food price: '))
        new_food = Food(name, price)
        self.foodController.add_food(new_food)

        self.admin_form(login_user)

    def delete_food_form(self, login_user):
        os.system('cls')

        print('Foods List')
        print('--------------------------------')
        self.foodController.update()

        for i in range(len(self.foodController.foods)):
            print(f'{i}. {self.foodController.foods[i].name}\t{self.foodController.foods[i].price}$')
        
        print('--------------------------------')
        id = int(input('please select number of a food or -1 to back: '))

        if id == -1:
            self.admin_form(login_user)
        else:
            self.food_handller(login_user, id)

    def food_handller(self,login_user:User, id:int):
        self.foodController.remove_food(self.foodController.foods[id])
        self.admin_form(login_user)

    def _show_users(self, login_user):
        os.system('cls')
        i = 0
        print('   username   name   password   money   role')
        print()
        for user in self.userController.users:
            line = (f'{i}: {user.username}   {user.name}   {user.password}   {user.money}   {user.role}')
            i = i + 1
            print(line)
        action = int(input('please enter id of user or -1 to back: '))
        if action == -1:
            self.admin_form(login_user)
        else:
            select_user = self.userController.users[action]
            return select_user

    def _edit_user_admin_form(self, login_user):
        os.system('cls')
        print('Users List:')
        select_user = self._show_users(login_user)
        print('-----------------------------')
        os.system('cls')
        username = input('please enter your username: ')
        name = input('please enter your name: ')
        password = input('please enter your password: ')
        if select_user.role == 'admin':
            new_user = User(username, name, password, role = 'admin')
        else:
            new_user = User(username, name, password)
        self.userController.edit_user(select_user,new_user)
        self.admin_form(login_user)
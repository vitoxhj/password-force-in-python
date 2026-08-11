import json
import secrets
import string


with open('commons_passwords.json', 'r', encoding='utf-8') as arquive:
	dados = json.load(arquive)

line = '-'*50

def interface():
    while True:
        print(line)
        print('This program tests the strength if your password')
        print(line)
        print('1-Test a password')
        print('2-Generate a password')
        print('3-exit')
        print(line)
        try:
            a = int(input('->'))
            print(line)
        except ValueError:
            print(line)
            print('Type only numbers')
            print(line)
            continue
        return a
def password():
    while True:
        print('Test your password here')
        print(line)
        password = input('Type (type stop for stop):').strip()
        print(line)
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_number = any(c.isdigit() for c in password)
        has_simbol = any(not c.isalnum() for c in password)
        if password == 'stop':
            print('exiting...')
            return
        if password in dados['senhas']:
             print('This password is a commom password!')
             print(line)
             continue
        for i in range(len(password) - 2):
            if password[i] == password[i + 1] == password[i + 2]:
                print("Your password contains repetead characters!")
                print(line)
                break
        
        if len(password) >= 8 and has_upper and has_lower and has_number and has_simbol:
            print('Your password is very stronger!')
            print(line)
        elif len(password) >= 8 and has_upper and has_lower and has_number:
            print('Your password is stronger')
            print(line)
        elif len(password) >= 8 and has_upper and has_lower:
            print('Your password is medium')
            print(line)
        elif len(password) >= 8 and has_lower:
            print('Your password is weak')
            print(line)
        elif len(password) < 8:
            print('Your password is very weak')
            print(line)

def generate_password():
    characters = string.ascii_letters + string.digits + string.punctuation

    generate = ''.join(
        secrets.choice(characters)
        for _ in range(10)
    )
    print(f'The password generated is {generate}')        
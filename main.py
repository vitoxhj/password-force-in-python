import functions

line = '-' * 50
def main():
    while True:
        option = functions.interface()
        if option == 1:
            functions.password()
        elif option == 2:
            functions.generate_password()
        elif option == 3:
            print('Exiting a program...')
            print(line)
            return
        else:
            print('Choose a valid option!')



if __name__ == '__main__':
    main()
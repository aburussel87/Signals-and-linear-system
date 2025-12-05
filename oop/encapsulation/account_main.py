from account import *

def main():
    accountDict = {}
    nextAccountNumber = 1

    while True:
        print()
        print('press d to make a deposit')
        print('press o to open a new account')
        print('press w to make a withdrawal')
        print('press s to show all accounts')
        print('press q to quit')
        print()
        action = input('What do you want to do? ').lower()

        if len(action) == 0:
            print("Invalid input!")
            continue

        action = action[0]
        print()
        if action == 'd':
            print('** Deposit **')
            userAccountNumber = int(input('Please input the account number: '))

            if userAccountNumber not in accountDict:
                print("Account number not found!\n")
                continue

            depositAmount = int(input('Please input deposit amount: '))
            userPassword = input('Please enter your password: ')

            oAccount = accountDict[userAccountNumber]
            print(oAccount.deposit(depositAmount, userPassword)[1])
        elif action == 'o':
            print('** Opening a new account **')
            userName = input('Enter the username: ')
            userPassword = input('Enter your password: ')
            userStartingAmount = int(input('User starting amount: '))

            oAccount = Account(userName, userPassword, userStartingAmount)
            accountDict[nextAccountNumber] = oAccount

            print(f"Account created! Your account number is: {nextAccountNumber}\n")
            nextAccountNumber += 1
        elif action == 'q':
            break
        elif action == 's':
            print('** Show **')
            for accNo, oAccount in accountDict.items():
                print(f"Account Number: {accNo}")
                oAccount.show()
        elif action == 'w':
            print("** Withdraw **")
            userAccountNumber = int(input('Please input the account number: '))

            if userAccountNumber not in accountDict:
                print("Account number not found!\n")
                continue

            withdrawAmount = int(input('Please input withdrawal amount: '))
            userPassword = input('Please enter your password: ')

            oAccount = accountDict[userAccountNumber]
            print(oAccount.withdraw(withdrawAmount, userPassword)[1])

        else:
            print('Invalid command!')
            

if __name__ == "__main__":
    main()

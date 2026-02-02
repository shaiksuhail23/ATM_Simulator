###Class Project###
'''
load_data             loads old balance & PIN
save_data             saves current data
check_balance         shows balance
deposit_money         add money
withdraw_money        removes money
change_pin            update pin
main                  controls program
'''






file_name="atm_data.txt"
balance = 1000
#balance is a globalvariable that stores money
pin = "1234"
#pin is global variable that stores atm pin

#LOAD DATA
def load_data():
    global balance,pin
    #global keyword allows us to modify outside variables
    try:
        file = open(file_name,"r")
        #open the file in read mode
        lines = file.readlines()
        #read all the linesfrom the file into a list
        file.close()
        #close the file after reading
        pin = lines[0].strip()
        #first line contains pin, strip removes
        balance = int(lines[1].strip())
    except:
        pass
        #if file doesn't exist or error occurs
        #pass means do nothing
        #program will use default balance and pin

#SAVE DATA
def save_data():
    file = open(file_name,"w")
    #opening a file in write mode
    file.write(pin+"\n")
    #write a pin in file and go to next line
    file.write(str(balance))
    #write balance as string
    file.close()
    #close the file

#DEPOSIT MONEY
def deposit_money():
    global balance
    try:
        amount = int(input("enter amount to deposit: "))
        balance = balance+amount
        save_data()
        print("money deposited sucessfully")


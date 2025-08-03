
import datetime

def lands():
    try:
        file = open("lands.txt","r")
        list_of_land=[]

        for line in file:
            line=line.replace("\n","")
            line=line.split(",")
            list_of_land.append(line)
        return list_of_land  
    except FileNotFoundError:
        print("Error: The file 'lands.txt' was not found.")
        
def dict_land():
    try:
        list_of_land = lands()
        dictt = {}
        for i in range(1,len(list_of_land)+1):
                dictt[i] = list_of_land[i-1]
    except Exception as e:
        print("An error occurred while reading land data:", e)
    return dictt

dict_land()
all_lands = dict_land()


def rentland():
    try:
        total = 0
        while True:
                available_land = {}
                print("You are now renting the land\n\n")
                name = input("\n\nEnter the name of the person who is borrowing the land: ")
                y = 0
                while y == 0:
                    available_land = {}
                    for key, value in all_lands.items():
                        if value[-1] == " Available":
                            available_land[key] = all_lands[key]

                    print("S.n.\tKitta\tLocation \tDirection\tAnna\tRate\tStatus")
                    for (key, value) in available_land.items():
                        print(key,"\t",value[0],"\t",value[1],"\t",value[2],"\t\t",value[3],"\t",value[4],"\t",value[5])
                    print("\n-------------------------------------------------------------------------------------\n")
                
                    
                    sn = int(input("\n\nEnter the sn of the land you want to rent"))
                    if sn in available_land.keys():
                        month = int(input("\n\nEnter the number of month for which the land is rented: "))
                        print(available_land[sn])
                        print("This land has been selected for",month,"months\n")
                        rate = int(all_lands[sn][4])
                        amount = month*rate
                        total = total + amount
                        all_lands[sn][-1] = "Not Available"
                        availability(all_lands)
                        
                        file1 = open("rentedland.txt","a")
                        
                        rentedland = all_lands[sn]
                        rentedland.append(name)
                        rentedland.append(sn)
                        rentedland.append(month)
                        file1.write(str(rentedland))
                        file1.write("\n")
                        file1.close
                        rent_inv = rent_invoice(name,sn,month,amount)
                        file2 = open(rent_inv+".txt","r")
                        for line in file2:
                            print(line)
                        file2.close()
                        
            
                    else:
                        print("INVALID!! Enter a valid serial number\n")
                    x = input("Do you want to rent other lands?\nEnter R to rent other lands \nEnter C to checkout")
                    if x.upper() == "C":
                        print("\nHi",name,"!\nYour grand total is:", total)
                        break
                break
    except Exception as e:
        print("An error occurred during land renting:", e)

def return_land():
    try:
        x = 0
        fine = 0
        while x == 0:
            print("You are now returning the land\n")
            return_sn = int(input("Enter the serial number of the land you want to return: "))
            return_name = input("Enter your name: ")

            file = open("rentedland.txt", "r")
            list_of_rentedland = []
            for line in file:
                    line=line.replace("\n","")
                    line=line.replace("'","")
                    line=line.replace("[","")
                    line=line.replace("]","")
                    line=line.replace(" ","")
                    line=line.split(",")
                    list_of_rentedland.append(line)
            file.close()

            for rented_land in list_of_rentedland:
                if int(rented_land[-2]) == return_sn and rented_land[-3].upper() == return_name.upper():
                    return_month = int(input("Enter the number of months you have borrowed the land for: "))
                    if return_month > int(rented_land[-1]):
                        amount =  int(rented_land[-1])*int(rented_land[4])
                        fine =int(rented_land[4]) * 1.1 * (return_month - int(rented_land[-1]))
                        return_inv = return_invoice(return_name,return_sn,return_month,amount,fine)
                        file1 = open(return_inv+".txt","r")
                        for line in file1:
                            print (line)
                        file1.close()
                        all_lands[return_sn][-1] = " Available"
                        availability(all_lands)
                        
                        file = open("rentedland.txt", 'r')
                        lines = file.readlines()

                        file =  open("rentedland.txt", 'w')
                        for line in lines:
                                data = eval(line)
                                if data[-2] == int(return_sn):
                                    continue
                                file.write(line)

                        file1 = open("rentland.txt","w")
                        for each in list_of_rentedland:
                            file1.write(str(each))
                            file1.write("\n")
                        file1.close()
                    else:
                        amount =  int(rented_land[-1])*int(rented_land[4])
                        return_inv = return_invoice(return_name,return_sn,return_month,amount,fine)
                        file1 = open(return_inv+".txt","r")
                        for line in file1:
                            print (line)
                        file1.close()
                        all_lands[return_sn][-1] = " Available"
                        availability(all_lands)
        
                    break
            else:
                print("\nINVALID!!\nYour name and serial number of land doesn't match or land not found!\nPlease enter correct details!!")
            y = input("Do you want to return other lands?\nEnter R to return other lands")
            if y.upper() == "R":
                pass
            else:
                break
    except Exception as e:
        print("An error occurred during land returning:", e)
try:
    all_lands = dict_land()
except Exception as e:
    print("An error occurred while fetching land data:", e)
    all_lands = {}

def availability(unavailable):
    try:
        file = open("lands.txt","w")
        for line in unavailable.values():
            file.write(str(line[0])+","+str(line[1])+","+str(line[2])+","+str(line[3])+","+str(line[4])+","+str(line[5]))
            file.write("\n")
        file.close()
    except Exception as e:
        print("An error occurred while updating land availability:", e)

def rent_invoice(name,sn,month,amount):
    try:
        minute = str(datetime.datetime.now().minute)
        second = str(datetime.datetime.now().second)
        hour = str(datetime.datetime.now().hour)
        random = hour + minute + second
        rent_inv = ("Rent_"+name+"("+random+")")
        file = open(rent_inv+".txt","w")
        file.write("Hi there!\n")
        file.write("You have rented the following land for")
        file.write(str(month))
        file.write("months\n\n")
        file.write("Kitta | Address | Face | Anna | Rate\n")
        file.write(str(all_lands[sn][0]))
        file.write(str(all_lands[sn][1]))
        file.write(str(all_lands[sn][2]))
        file.write(" ")
        file.write(str(all_lands[sn][3]))
        file.write(" ")
        file.write(str(all_lands[sn][4]))
        file.write("\nYour total is:")
        file.write(str(amount))
        file.close()
        return rent_inv
    except Exception as e:
        print("An error occurred while generating rent invoice:", e)

def return_invoice(name,sn,month,amount,fine):
    try:
        minute = str(datetime.datetime.now().minute)
        second = str(datetime.datetime.now().second)
        hour = str(datetime.datetime.now().hour)
        random = hour + minute + second
        return_inv = ("Return_"+name+"("+random+")")
        file = open(return_inv+".txt","w")
        if int(fine) == 0:
            file.write("Hi there!\n")
            file.write("You have returned the following land after")
            file.write(str(month))
            file.write("months\n\n")
            file.write("Kitta | Address | Face | Anna | Rate\n")
            file.write(str(all_lands[sn][0]))
            file.write(str(all_lands[sn][1]))
            file.write(str(all_lands[sn][2]))
            file.write(" ")
            file.write(str(all_lands[sn][3]))
            file.write(" ")
            file.write(str(all_lands[sn][4]))
            file.write("\nYour total is: ")
            file.write(str(amount))
            file.close()
        else:
            file.write("Hi there!\n")
            file.write("You have returned the following land after")
            file.write(str(month))
            file.write("months\n\n")
            file.write("Kitta | Address | Face | Anna | Rate\n")
            file.write(str(all_lands[sn][0]))
            file.write(str(all_lands[sn][1]))
            file.write(str(all_lands[sn][2]))
            file.write(" ")
            file.write(str(all_lands[sn][3]))
            file.write(" ")
            file.write(str(all_lands[sn][4]))
            file.write("\nYour total is:")
            file.write(str(fine))
            file.write(" (10% fine added on months you went beyond the contract)")
            file.close()
        return return_inv
    except Exception as e:
        print("An error occurred while generating return invoice:", e)

x = True
while x:
    try:
        print("Welcome to Land Management System!")
        a = int(input("Enter 1 to see all lands\nEnter 2 to rent land \nEnter 3 to return land \nEnter 4 to exit\n\n"))
        all_lands = dict_land()
        if a == 1:
            print("\nList of lands:\n")
            print("S.n.\tKitta\tLocation \tDirection\tAnna\tRate\tStatus")
            for (key, value) in all_lands.items():
                print(key,"\t",value[0],"\t",value[1],"\t",value[2],"\t\t",value[3],"\t",value[4],"\t",value[5])
            print("\n-------------------------------------------------------------------------------------\n")
            
        elif a == 2:
            rentland()
            
        elif a == 3:
            return_land()
        elif a == 4:
            print("You have now exited the system\n")
            break
        else:
            print("INVALID!! Enter a valid number\n")
    except ValueError:
        print("Invalid input! Please enter a valid number.\n")







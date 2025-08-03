import datetime
import operations


try:
    all_lands = operations.dict_land()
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

import read
import operations

def main():
    x = True
    while x:
        try:    
            a = int(input("Enter 1 to see all lands\nEnter 2 to rent land \nEnter 3 to return land \nEnter 4 to exit\n\n"))
            all_lands = operations.dict_land()
            if a == 1:
                print("\nList of lands:\n")
                print("S.n.\tKitta\tLocation \tDirection\tAnna\tRate\tStatus")
                for (key, value) in all_lands.items():
                    print(key,"\t",value[0],"\t",value[1],"\t",value[2],"\t\t",value[3],"\t",value[4],"\t",value[5])
                print("\n-------------------------------------------------------------------------------------\n")
                
            elif a == 2:
                operations.rentland()
                
            elif a == 3:
                operations.return_land()
            elif a == 4:
                print("You have now exited the system\n")
                break
            else:
                print("INVALID!! Enter a valid number\n")
        except ValueError:
            print("Invalid input! Please enter a valid number.\n")



if __name__ == "__main__":
    main()

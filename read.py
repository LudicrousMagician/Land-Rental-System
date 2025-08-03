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
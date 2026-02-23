def duplicateAccountDetection(UserData):

    userList = set(UserData)

    if len(userList) != len(UserData):
        print("Duplicate Accounts Found: Yes")
    else:
        print("Duplicate Accounts Found: No")

        







UserData = ["Zoro123","Sagar","Sagar","Luffy07","MSD"]
duplicateAccountDetection(UserData)
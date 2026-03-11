from pathlib import Path
import os

def readfielandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, item in enumerate(items):
        print(f"{i+1}: {items}")

def createfile():
    try:
        readfielandfolder()
        name = input("please tell your file name:- ")
        p = Path(name)
        if not p.exists():
            with open(p, 'w') as fs:
                data = input("what you want to write in the file:- ")
                fs.write(data)

            print(F"FILE CREATED SUCCESSFULLY")
        else:
            print("this file already exists")

    except Exception as err:
        print(f"an error occurred: {err}")

def readfile():
    try:
        readfielandfolder()
        name = input("which file you want to read:- ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p, 'r') as fs:
                data = fs.read()
                print(f"the content of the file is:- {data}")  

            print("readed file successfully")
        else:
            print("this file does not exist")   
    except Exception as err:
        print(f"an error occurred: {err}")


def updatefile():
    try:
        readfielandfolder()
        name = input("which file you want to update:- ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("press 1 for changing the name of your file")
            print("press 2 for overwriting the data of your file")
            print("press 3 for appending data to your file")

            res = int(input("tell your response:- "))

            if res == 1:
                name2 = input("tell the new name of your file:- ")
                p2 = Path(name2)
                p.rename(p2)

            if res == 2:
                with open(p, 'w') as fs:
                    data = input("what you want to write in the file:- ")
                    fs.write(data)

            if res == 3:
                with open(p, 'a') as fs:
                    data = input("what you want to append in the file:- ")
                    fs.write(data)

    except Exception as err:
        print(f"an error occurred: {err}") 


def deletefile():
    try:
        readfielandfolder()
        name = input("which file you want to delete:- ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(name)
            print("file deleted successfully")
        else:
            print("no such file exists")   
    except Exception as err:
        print(f"an error occurred: {err}")    



print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

check = int(input("tell your response:- ")) 

if check == 1:
    createfile()

if check == 2:
    readfile()

if check == 3:
    updatefile()

if check == 4:
    deletefile()
from pathlib import Path

# Function to read and display all files and folders in the current directory
def readfileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f"{i+1}: {items}")

# Function to create a file
def createfile():
    try:
        readfileandfolder()
        filename = input("Enter the name of the file you want to create: ") 
        p = Path(filename)    
        if p.exists() and p.is_file():
            print("File already exists.")
        else:
            with open(p, 'w') as f:
                data = input("Enter the data you want to write to the file: ")
                f.write(data)
            print("File created successfully.")       
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to read a file
def readfile():
    try:
        readfileandfolder()
        filename = input("Enter the name of the file you want to read: ")
        p = Path(filename)
        if p.exists() and p.is_file():
            with open(p, 'r') as f:
                data = f.read()
                print(f"Contents of the file:\n{data}")
                print("File read successfully.")
        else:
            print("File does not exist.")    
    except Exception as e:
        print(f"An error occurred: {e}")   

# Function to update a file (change name, overwrite content, or append content)
def updatefile():
    try:
        readfileandfolder()
        filename = input("Enter the name of the file you want to update: ")
        p = Path(filename)
        if p.exists() and p.is_file():
            print("Enter 1 if you want to change the file name: ")
            print("Enter 2 if you want to overwrite the file content: ")     
            print("Enter 3 if you want to append to the file content: ") 
            response = int(input("Enter your choice: ")) 
            if response == 1:
                newfilename = input("Enter the new name of the file: ")
                newp = Path(newfilename)
                p.rename(newp)
                print("File name updated successfully.")  

            if response == 2:
                with open(p, 'w') as f:
                    data = input("Enter the new data you want to overwrite to the file: ")
                    f.write(data)
                print("File content overwritten successfully.")       

            if response == 3:
                with open(p, 'a') as f:
                    data = input("Enter the data you want to append to the file: ")
                    f.write(" " + data)
                print("Data appended to the file successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Function to delete a file
def deletefile():
    try:
        readfileandfolder()
        filename = input("Enter the name of the file you want to delete: ")
        p = Path(filename)
        if p.exists() and p.is_file():
            p.unlink()
            print("File deleted successfully.")
        else:
            print("File does not exist.")    
    except Exception as e:
        print(f"An error occurred: {e}")

# Main program
print("Press 1 to create a file")
print("Press 2 to read a file")
print("Press 3 to update a file")
print("Press 4 to delete a file")
check = int(input("Enter your choice: "))

# Check the user's choice and call the corresponding function
if check == 1:
    createfile()
if check == 2:
    readfile()
if check == 3:
    updatefile()
if check == 4:
    deletefile()
import json
print("Personal Contact Manager")
print("------------------------")
print("1.Add Contact")
print("2.Show All Contacts")
print("3.Search Contact")
print("4.Update Contact")
print("5.Delete Contact")
print("6.Save File")
print("7.Load File")
print("8.Exit")
contact=[]
def add_contact(name,phone_no,email):
    details={"Name":name,"Phone No":phone_no,"Email":email}
    contact.append(details)
    print("Contact Added!")
def view_contacts():
    if contact!=[]:
       for items in contact:
          print(items)
    else:      
        print("There are no contact information")
def search_contact(name):
    for item in contact:
        if item["Name"]==name:
            for key,value in item.items():
                print(f"{key}:{value}")
            return
    print("Contact Not Found!")
def update_contact(name):
    print("1.Update Name")
    print("2.Update Phone No")
    print("3.Email")
    try:
        ch=int(input("Enter your choice:"))
        if ch==1:
            for item in contact:
                if item["Name"]==name:
                    corrected_name=input("Enter the corrected name:")
                    item["Name"]=corrected_name
                    print("Name Updated successfully!")
                    return
            print("Name Not Found")
        elif ch==2:
            for item in contact:
                if item["Name"]==name:
                    corrected_phno=input("Enter the corrected phone no:")
                    item["Phone No"]=corrected_phno
                    print("Phone Number updated Successfully")
                    return
            print("Name not Found")       
        elif ch==3:
            for item in contact:
                if item["Name"]==name:
                    corrected_email=input("Enter the corrected Email:")
                    item["Email"]=corrected_email
                    print("Email updated Successfully")
                    return
            print("Name not Found")
    except ValueError:
         print("Enter only numbers:")
def delete_contact(name):
    for item in contact:
        if item["Name"]==name:
            contact.remove(item)
            print("Contact details deleted successfully")
            return
    print("Name Not Found")
def save_file():
    with open("contact.json","w") as f:
        json.dump(contact,f)
    print("Data Saved!")
def load_file():
    global contact
    contact.clear()
    with open("contact.json","r") as f:
        data=json.load(f)
        contact=data
    print("Data Loaded")    
    
            
while True:
    try:
        ch=int(input("Enter your choice:"))
        if ch==1:
            name=input("Enter the name:")
            phone_no=int(input("Enter the phone number:"))
            email=input("Enter the email:")
            add_contact(name,phone_no,email)
        elif ch==2:
            view_contacts()
        elif ch==3:
            name=input("Enter the name:")
            search_contact(name)
        elif ch==4:
            name=input("Enter the name whose details are to be updated:")
            update_contact(name)
        elif ch==5:
            name=input("Enter the name whose contact details are to be deleted:")
            delete_contact(name)
        elif ch==6:
            save_file()
        elif ch==7:
            load_file()
        elif ch==8:
            print("Thank You")
            break
    except ValueError:
            print("Please enter only numbers!")
            
                         
    

    
    

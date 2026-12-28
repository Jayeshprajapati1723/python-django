contact=[]
def contactfnc():
    nm = input("enter name ")
    mob= int(input("enter mob "))
    email  = input("enter email ")
    addr = input("enter address ")

    dict1={
        "name":nm,
        "mob":mob,
        "email":email,
        "address":addr
    }
    contact.append(dict1)

def display():
    if(len(contact)!=0):
        for i in contact:
            print("name",i['name'])
            print("mobile",i['mob'])
            print("email",i['email'])
            print("address",i['address'])
    else:
        print("no records found")        

def search():
    name = input("enter name to search")
    for i in contact:
        if name.lower() == i["name"].lower():
            print("user found")
            display()
        else:
            print("not founded ")    
    

while True :
    print("1 for add student")
    print("2 for display")
    print("3 for search")
    print("4 for exit")

    
    ch = int(input("enter choice"))
    if(ch==1):
        contactfnc()
    if(ch==2):
        display()
    if(ch==3):
        search()    
    if(ch==4):
        break   

           

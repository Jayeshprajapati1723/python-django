fp = open("myfile.txt","w")

print(type(fp))
data = input("enter your text here")

fp.write(data)
print("file created sucessffully")
fp.close()



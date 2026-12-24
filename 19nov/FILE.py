#******  file handling *******
'''
1 open() : file is exist or not 
           if than show else create the file 
           fileoption = open("path",mode)
           mode = w , r , a +(append)

2 write ( : for writing content in a file )
3 read() : for read content form file 
4 close () for close an opern file     

# close fnc vs closed propety
# close fnc close the open file

# closed ek propety which tell about files is closed or not

import
# os.path.exist("filename"):for check file exist or not for specific path 

2 os.remove() : for remove a fie os.remove("filename")

3 os.rmdir() - for remove folder os.rmdir(:foldername )
'''

 
fp= open("myfile.txt","r")

s =fp.read()#isse single + mutliple lines read ho jayegi
singleline= fp.readline()
mutllines = fp.readlines() 
wp = open("mayfile.txt","w")
data = input("enter content...")
wp.writelines(data)

x = open("mayfile.txt","r")
xa = x.read()
xb = x.readline()
xc = x.readlines()
if(x):
  print(xa)
  print("________")

  print(xb)
  print("________")

  print(xc)
else:
  print("no content")  


if(s):
  print(s)
  print("________")
  print(singleline)
  print("________")
  print(mutllines)
  print("________")
else:
  print("file is empty ..")  


#   read line single line of top most of the content 
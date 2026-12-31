# student 
student=[]
while True:
    print("1 for add student")
    print("2 for display")
    print("3 for exit")
    ch = int(input("enter choice"))
    if(ch==1):
        name = input("enter name ")
        marks =[]
        for i in range(3):
            mark = int(input("entrer marks"))
            marks.append(mark)
        
        per = (sum(marks)/3)
        if(per<=100 and per>=90):
            div = "A+"
        elif(per<=89 and per>=75):
            div= "A" 
        elif(per<=74 and per>=50):
            div= "C"
        elif(per<=49 and per>=33):
            div ="D"
        else:
            div="F"    
                   


        data={
            "name":name,
            "marks of 1":marks[0],
            "marks of 2":marks[1],
            "marks of 3":marks[2],
            "percentage":per,
            "division":div
        }    
        student.append(data)
    if(ch==2):
        if(len(student)!=0):
            for i in student:
                print(i)
                print()
        else:
            print("NO RECORD FOUND") 
    if(ch==3):
        break            

'''
1 for add student
2 for display
3 for exit
enter choice 1
enter name jayesh
entrer marks 100
entrer marks 100
entrer marks  100
1 for add student
2 for display
3 for exit
enter choice 2
{'name': 'jayesh', 'marks of 1': 100, 'marks of 2': 100, 'marks of 3': 100, 'percentage': 100.0, 'division': 'A+'}

1 for add student
2 for display
3 for exit
enter choice 1
enter name  dev
entrer marks 100
entrer marks 99
entrer marks 98
1 for add student
2 for display
3 for exit
enter choice 2
{'name': 'jayesh', 'marks of 1': 100, 'marks of 2': 100, 'marks of 3': 100, 'percentage': 100.0, 'division': 'A+'}

{'name': ' dev', 'marks of 1': 100, 'marks of 2': 99, 'marks of 3': 98, 'percentage': 99.0, 'division': 'A+'}

1 for add student
2 for display
3 for exit
enter choice 1
enter name  gagan
entrer marks 0
entrer marks 0
entrer marks 13
1 for add student
2 for display
3 for exit
enter choice 2
{'name': 'jayesh', 'marks of 1': 100, 'marks of 2': 100, 'marks of 3': 100, 'percentage': 100.0, 'division': 'A+'}

{'name': ' dev', 'marks of 1': 100, 'marks of 2': 99, 'marks of 3': 98, 'percentage': 99.0, 'division': 'A+'}

{'name': ' gagan', 'marks of 1': 0, 'marks of 2': 0, 'marks of 3': 13, 'percentage': 4.333333333333333, 'division': 'F'}

1 for add student
2 for display
3 for exit
enter choice 3

'''


         




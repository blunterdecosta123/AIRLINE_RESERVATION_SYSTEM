import mysql.connector as ms
pwd=input('enter mysql password')

def crdata():
    con=ms.connect(host="localhost",user="root",passwd=pwd)
    cur=con.cursor()
    cmd="create database if not exists Airline_Reservation_System"
    cur.execute(cmd)
    con.close()

def crtable():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    cmd="create table if not exists flight(Flno int,Flnm varchar(20),Dtofdept date,Dtofarrival date,Initiation varchar(20),Destination varchar(20),TypeofFl varchar(20))"
    cur.execute(cmd)
    con.close()

def addflight():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    n=int(input("enter number of flights to add"))
    for i in range(1,n+1):
        a=int(input("enter Flight Number->"))
        b=input("enter Flight Name->")
        c=input("enter Date of Departure in YYYY-MM-DD->")
        d=input("enter Date of Arrival in YYYY-MM-DD->")
        e=input("enter Initial location->")
        f=input("enter Final Destination->")
        g=input("Enter type of flight->")
        cmd="insert into flight values({},'{}','{}','{}','{}','{}','{}')".format(a,b,c,d,e,f,g)
        cur.execute(cmd)
    con.commit()
    con.close()

def modifyflnm():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=input("enter flight name to modify->")
    b=input("enter the new flight name->")
    cmd="update flight set Flnm='{}' where Flnm='{}'".format(b,a)
    cur.execute(cmd)
    n=cur.rowcount
    if n==0:
        print("no such flight found!!")
    else:
        print("flight updated")
    con.commit()
    con.close()

def modifydtofdept():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=input("enter date of departure to modify->")
    b=input("enter the new date of departure->")
    cmd="update flight set Dtofdept='{}' where Dtofdept='{}'".format(b,a)
    cur.execute(cmd)
    n=cur.rowcount
    if n==0:
        print("no such flight found!!")
    else:
        print("flight updated")
    con.commit()
    con.close()

def modifydtofarvl():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=input("enter date of arrival to modify->")
    b=input("enter the new date of arrival->")
    cmd="update flight set Dtofarrival='{}' where Dtofarrival='{}'".format(b,a)
    cur.execute(cmd)
    n=cur.rowcount
    if n==0:
        print("no such flight found!!")
    else:
        print("flight updated")
    con.commit()
    con.close()

def modifyintloc():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=input("enter initial location to modify->")
    b=input("enter the new initial location->")
    cmd="update flight set Initiation='{}' where Initiation='{}'".format(b,a)
    cur.execute(cmd)
    n=cur.rowcount
    if n==0:
        print("no such flight found!!")
    else:
        print("flight updated")
    con.commit()
    con.close()

def modifyfinloc():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=input("enter destination to modify->")
    b=input("enter the new destination->")
    cmd="update flight set Destination='{}' where Destination='{}'".format(b,a)
    cur.execute(cmd)
    n=cur.rowcount
    if n==0:
        print("no such flight found!!")
    else:
        print("flight updated")
    con.commit()
    con.close()

def modifytypoffl():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=input("enter Type of flight to modify->")
    b=input("enter the new Type of flight->")
    cmd="update flight set TypeofFl='{}' where TypeofFl='{}'".format(b,a)
    cur.execute(cmd)
    n=cur.rowcount
    if n==0:
        print("no such flight found!!")
    else:
        print("flight updated")
    con.commit()
    con.close()

def srchflnm():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=input("enter Flight name to search->")
    cmd="select * from flight where Flnm='{}'".format(a)
    cur.execute(cmd)
    t=cur.fetchall()
    for i in t:
        print("Flight number=",i[0])
        print("Flight name=",i[1])
        print("Date of Departure=",i[2])
        print("Date of Arrival=",i[3])
        print("Initial location=",i[4])
        print("Final Destination=",i[5])
        print("Type of Flight=",i[6])
    n=len(t)
    if n==0:
        print("no such Flight found")
    else:
        print("flight found")
    con.close()

def srchdestn():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=input("enter Flight destination to search->")
    cmd="select * from flight where Destination='{}'".format(a)
    cur.execute(cmd)
    t=cur.fetchall()
    for i in t:
        print("Flight number=",i[0])
        print("Flight name=",i[1])
        print("Date of Departure=",i[2])
        print("Date of Arrival=",i[3])
        print("Initial location=",i[4])
        print("Final Destination=",i[5])
        print("Type of Flight=",i[6])
    n=len(t)
    if n==0:
        print("no such Flight found")
    else:
        print("flight found")
    con.close()

def srchtypeoffl():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=input("enter Type of Flight to search->")
    cmd="select * from flight where TypeofFl='{}'".format(a)
    cur.execute(cmd)
    t=cur.fetchall()
    for i in t:
        print("Flight number=",i[0])
        print("Flight name=",i[1])
        print("Date of Departure=",i[2])
        print("Date of Arrival=",i[3])
        print("Initial location=",i[4])
        print("Final Destination=",i[5])
        print("Type of Flight=",i[6])
    n=len(t)
    if n==0:
        print("no such Flight found")
    else:
        print("flight found")
    con.close()

def deleterec():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=int(input("enter Flight number of record to be deleted->"))
    cmd="delete from flight where Flno={}".format(a)
    cur.execute(cmd)
    n=cur.rowcount
    if n==0:
        print("no such Flight record found")
    else:
        print("flight record found")
    con.commit()
    con.close()

crdata()
crtable()

def crtable1():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    cmd="create table if not exists passenger(Flnum int,Psgnm varchar(20),age varchar(20),gender varchar(20))"
    cur.execute(cmd)
    con.close()

crtable1()

def addpassenger():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    n=int(input("enter number of passengers to add"))
    for i in range(1,n+1):
        a=int(input("enter Flight Number->"))
        b=input("enter Passenger Name->")
        c=input("enter Passenger Age->")
        d=input("enter Passenger Gender->")
        cmd="insert into passenger values({},'{}','{}','{}')".format(a,b,c,d)
        cur.execute(cmd)
    con.commit()
    con.close()

def srchpsgnm():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    a=input("enter passenger name name to search->")
    cmd="select * from flight A,passenger B where A.Flno=B.Flnum and B.Psgnm='{}'".format(a)
    cur.execute(cmd)
    t=cur.fetchall()
    for i in t:
        print("Flight number=",i[0])
        print("Flight name=",i[1])
        print("Date of Departure=",i[2])
        print("Date of Arrival=",i[3])
        print("Initial location=",i[4])
        print("Final Destination=",i[5])
        print("Type of Flight=",i[6])
        print("passenger name=",i[8])
        print("passenger age=",i[9])
        print("passenger gender=",i[10])
    n=len(t)
    if n==0:
        print("no such Flight found")
    else:
        print("flight found")
    con.close()

def dispallbooking():
    con=ms.connect(host="localhost",user="root",passwd=pwd,database="Airline_Reservation_System")
    cur=con.cursor()
    cmd="select * from flight A,passenger B where A.Flno=B.Flnum"
    cur.execute(cmd)
    t=cur.fetchall()
    for i in t:
        print("Flight number=",i[0])
        print("Flight name=",i[1])
        print("Date of Departure=",i[2])
        print("Date of Arrival=",i[3])
        print("Initial location=",i[4])
        print("Final Destination=",i[5])
        print("Type of Flight=",i[6])
        print("passenger name=",i[8])
        print("passenger age=",i[9])
        print("passenger gender=",i[10])
    n=len(t)
    if n==0:
        print("empty record")
    else:
        print("record found")
    con.close()

ch=1
while ch!=15:
    print("\n\n\t AIRLINE RESERVATION SYSTEM PROJECT")
    print("\t____________________________________")
    print("\n1. Add a new Flight")
    print("2. Modify Flight Name")
    print("3. Modify Date of Departure ")
    print("4. Modify Date of Arrival")
    print("5. Modify Initial Location")
    print("6. Modify Final Destination")
    print("7. Modify Type of Flight")
    print("8. Search by Flight Name")
    print("9. Search by Final Destination")
    print("10. Search by Type of Flight")
    print("11. Delete record by Flight number")
    print("12. Add a new passenger")
    print("13. Search by passenger name")
    print("14. Display all bookings")
    print("15. Exit")
    ch=int(input("enter a Choice from 1 to 15"))
    if ch==1:
        addflight()
    elif ch==2:
        modifyflnm()
    elif ch==3:
        modifydtofdept()
    elif ch==4:
        modifydtofarvl()
    elif ch==5:
        modifyintloc()
    elif ch==6:
        modifyfinloc()
    elif ch==7:
        modifytypoffl()
    elif ch==8:
        srchflnm()
    elif ch==9:
        srchdestn()
    elif ch==10:
        srchtypeoffl()
    elif ch==11:
        deleterec()
    elif ch==12:
        addpassenger()
    elif ch==13:
        srchpsgnm()
    elif ch==14:
        dispallbooking()
    elif ch==15:
        print("Bye-Bye")
    else:
        print("Invalid Syntax")

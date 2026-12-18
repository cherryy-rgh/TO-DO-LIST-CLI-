import mysql.connector
import sql_side
from tabulate import tabulate

mydb = mysql.connector.connect(user="root", host="localhost", password="9966", database="cherry")
mc = mydb.cursor()

sql_side.ensure_table()

def see_list():
    res=sql_side.Check_list()
    print(res)

    c=sql_side.Count_completed()
    if c>0:
        print(f"YOU HAVE COMPLETED {c} tasks")
        c = input("WANNA A FLUSH y/[n]: ")
        if c in ('y','Y'):
            transfer=sql_side.Transfer_completed()
            if transfer:
                print("FLUSHED!... ")
            print()

def serial(sno):
    sno-=1
    querry="""select task from tasks limit 1 offset %s"""
    mc.execute(querry,(sno,))
    result=mc.fetchall()
    if len(result)==0:
        print("Task not found")
        return ''
    return result[0][0]

def edit():
    sno=input("ID TO EDIT : ")
    if sno=="":
        print("ID CAN'T BE EMPTY!...")
        return
    task=serial(int(sno))
    print(task)
    res=sql_side.Serial_number(sno)
    print(res)
    if not task:
        return
    print("EDIT OPTIONS")
    print("1. TASK")
    print("2. DATE")
    print("3. STATUS")
    c=int(input("CHOICE : "))
    if c==1:
        new_task=input("NEW TASK: ")
        if new_task=="":
            print("TASK EMPTY!...")
            return
        querry="update tasks set task=%s where task=%s"
        mc.execute(querry,(new_task,task))
        mydb.commit()
        print("TASK UPDATED!")
        print()
    elif c==2:
        new_task=input("NEW DATE: ")
        if new_task=="":
            print("DATE EMPTY!...")
            return
        querry="update tasks set deadline=%s where task=%s"
        mc.execute(querry,(new_task,task))
        mydb.commit()
        print("DATE UPDATED!...")
        print() 
    elif c==3:
        new_task=input("Enter the new status: ")
        if new_task=="":
            print("Status cannot be empty")
            return
        querry="update tasks set status=%s where task=%s"
        mc.execute(querry,(new_task,task))
        mydb.commit()
        print("Status updated successfully")
        print()
    else:
        print("Invalid choice")
        return
    see_list()

def add_task():
    task=input("Enter your task: ")
    if task=="":
        print("Task cannot be empty")
        return
    date=input("Enter the date of task: ")
    if date=="":
        querry="insert into tasks(task) values(%s)"
        mc.execute(querry,(task,))
        mydb.commit()
    else:   
        querry="insert into tasks(task,deadline) values(%s,%s)"
        mc.execute(querry,(task,date))
        mydb.commit()
    print()
    print("Task added successfully")
    print()
    see_list()

def delete_task():
    sno=input("Enter the sno you want to delete: ")
    if sno=="":
        print("Sno cannot be empty")
        return
    task=serial(int(sno))
    if not task:
        return
    querry2='''insert into task_history(task,deadline) select task,deadline from tasks where task=%s limit 1;'''
    mc.execute(querry2,(task,))
    mydb.commit()
    querry="delete from tasks where task=%s;"
    mc.execute(querry,(task,))
    mydb.commit()
    print("Task deleted successfully") 
    print('\n')
    see_list()

def history():
    querry="select * from task_history;"
    mc.execute(querry)
    result=mc.fetchall()
    print("****TASK HISTORY****")
    if len(result)==0:
        print("No task history found")
        return 
    print()
    count=1
    print("sno. Task - Date ")
    for i in result:
        print(f"{count}. {i[0]} - {i[1]}")
        count += 1
    print("\n")

    print("TO CLEAR HISTORY ENTER <!>: ")
    print("TO UNDO DELETE ENTER <u>: ")
    c=input("Enter your choice: ")
    if c=="!":
        querry="truncate table task_history;"
        mc.execute(querry)
        mydb.commit()
    elif c=="u":
        x=input("Enter the sno you want to undo: ")
        if x=="":
            print("Sno cannot be empty")
            return
        sno=int(x)-1
        querry="""select task from task_history limit 1 offset %s"""
        mc.execute(querry,(sno,))
        result=mc.fetchall()
        if len(result)==0:
            print("Task not found")
            return
        task= result[0][0]
        querry='''insert into tasks(task,deadline) select task,deadline from task_history where task=%s limit 1;'''
        mc.execute(querry,(task,))
        mydb.commit()
        print("Task undone successfully")

while True:
    print("***************************")
    print("Enter your choice: ")
    print("0. EXIT")
    print("1. See your tasks")
    print("2. Add a task")
    print("3. Del a task")
    print("4. See task history")
    print("5. Edit a task")
    choice=input("")
    if choice=="1":
        see_list()
    elif choice=="2":
        add_task()
    elif choice=="0":
        break
    elif choice=="3":
        delete_task()
    elif choice=="4":
        history()
    elif choice=="5":
        edit()
    else:
        print("Invalid choice")
import mysql.connector

mydb=mysql.connector.connect(user="root",host="localhost",password="9966",database="cherry")
mc=mydb.cursor()

def see_list():
    querry="select * from tasks"
    mc.execute(querry)
    result=mc.fetchall()
    if len(result)==0:
        print("No tasks found")
        print()
        return 
    print("Your tasks are: ")
    print()
    count=1
    print("sno. Task - Date")
    for i in result:
        print(f"{count}. {i[0]} - {i[1]}")
        count += 1
    print("\n")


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
        querry="insert into tasks values(%s,%s)"
        mc.execute(querry,(task,date))
        mydb.commit()
    print()
    print("Task added successfully")
    print()
    see_list()


def delete_task():
    task=input("Enter the task you want to delete: ")
    if task=="":
        print("Task cannot be empty")
        return
    v="select deadline from tasks where task=%s"
    mc.execute(v,(task,))
    date=mc.fetchall()
    if len(date)==0:
        print("Task not found")
        return
    querry2='''insert into task_history(task,deadline) values(%s,%s)'''
    mc.execute(querry2,(task,date[0][0]))
    mydb.commit()
    querry="delete from tasks where task=%s"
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
    print("sno. Task - Date")
    for i in result:
        print(f"{count}. {i[0]} - {i[1]}")
        count += 1
    print("\n")

    print("TO CLEAR HISTORY")
    c=input("ENTER <!>: ")
    if c=="!":
        querry="truncate table task_history;"
        mc.execute(querry)
        mydb.commit()


while True:
    print('abcd')
    print("***************************")
    print("Enter your choice: ")
    print("0. EXIT")
    print("1. See your tasks")
    print("2. Add a task")
    print("3. Del a task")
    print("4. See task history")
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
    else:
        print("Invalid choice")
import mysql.connector

mydb = mysql.connector.connect(user="root", host="localhost", password="9966", database="cherry")
mc = mydb.cursor()

def see_list():
    querry="select * from tasks"
    mc.execute(querry)
    result=mc.fetchall()
    if len(result)==0:
        print("No tasks found")
        print()
        return 
    print("**Your tasks are: ")
    count=1
    print("sno. Task - Date - Status")
    for i in result:
        print(f"{count}. {i[0]} - {i[1]} - {i[2]}")
        count += 1
    print()
    query="select count(status) from tasks where status='completed' "
    mc.execute(query)
    c=mc.fetchall()
    if c[0][0]>0:
        c = input("**Enter <!> to flush the completed tasks: ")
        if c == "!":
            querry = """insert into task_history(task, deadline) \
                        select task, deadline \
                        from tasks \
                        where status = 'completed'"""
            mc.execute(querry)
            mydb.commit()
            querry = "delete from tasks where status='completed'"
            mc.execute(querry)
            mydb.commit()
            print("Completed tasks flushed successfully")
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
    sno=input("Enter the sno you want to edit: ")
    if sno=="":
        print("Sno cannot be empty")
        return
    task=serial(int(sno))
    if not task:
        return
    print("What do you want to edit?")
    print("1. Task")
    print("2. Date")
    print("3. Status")
    c=int(input("Enter your choice: "))
    if c==1:
        new_task=input("Enter the new task: ")
        if new_task=="":
            print("Task cannot be empty")
            return
        querry="update tasks set task=%s where task=%s"
        mc.execute(querry,(new_task,task))
        mydb.commit()
        print("Task updated successfully")
        print()
    elif c==2:
        new_task=input("Enter the new date: ")
        if new_task=="":
            print("Date cannot be empty")
            return
        querry="update tasks set deadline=%s where task=%s"
        mc.execute(querry,(new_task,task))
        mydb.commit()
        print("Date updated successfully")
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
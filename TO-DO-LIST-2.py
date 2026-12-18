import sql_side
sql_side.ensure_table()

def see_list():
    res=sql_side.Check_task_list()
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

def edit():
    sno=input("ID TO EDIT : ")
    if sno=="":
        print("ID CAN'T BE EMPTY!...")
        return
    res=sql_side.Serial_number(sno,'tasks')
    if not res:
        return
    print("EDIT OPTIONS")
    print("1. TASK")
    print("2. DATE")
    print("3. STATUS")
    c=input("CHOICE : ")
    if c=='1':
        change=input("NEW TASK: ")
        if change=="":
            print("TASK EMPTY!...")
            return
        sql_side.Edit_task_id(res, "task", change)
        print("TASK UPDATED!")
        print()
    elif c=='2':
        change=input("NEW DATE: ")
        if change=="":
            print("DATE EMPTY!...")
            return
        sql_side.Edit_task_id(res, "deadline", change)
        print("DATE UPDATED!...")
        print() 
    elif c=='3':
        change=input("NEW STATUS: ")
        if change=="":
            print("STATUS EMPTY!...")
            return
        sql_side.Edit_task_id(res, "status", change)
        print("STATUS UPDATED!...")
        print()
    else:
        print("CHOICE INVALID!...")
        return
    see_list()

def add_task():
    task=input("TASK : ")
    if task=="":
        print("TASK EMPTY!...")
        return
    date=input("DEADLINE : ")
    if date=="":
        sql_side.add_task_without_deadline(task)
    else:   
        sql_side.add_task_with_deadline(task, date)

    print()
    print("TASK APPENDED!...")
    see_list()

def delete_task():
    sno=input("TASK ID TO DELETE: ")
    if sno=="":
        print("ID EMPTY!...")
        return
    t_id=sql_side.Serial_number(sno,'tasks')
    if not t_id:
        return
    sql_side.Delete_task_id(t_id)
    print("TASK POP!...")
    print('\n')
    see_list()

def history():
    res=sql_side.Check_task_history()
    print(res)
    print()

    print("c -> CLEAR TASK HISTORY ")
    print("u -> UNDO TASK ")
    c=input("CHOICE c/u/[n]: ")

    if c in ('c','C'):
        sql_side.Truncate_task_history()
        print("HISTORY TRUNCATED!...")

    elif c=="u" or c=='U':
        x=input("UNDO TASK ID: ")
        if x=="":
            print("ID EMPTY!...")
            return
        sno=sql_side.Serial_number(x,'task_history')
        sql_side.Task_undo(sno)
        print("TASK UNDONE!...")

while True:
    print()
    print("***************************")
    print("CHOICE: ")
    print("0. EXIT...")
    print("1. CHECK THE LIST")
    print("2. ADD TASK")
    print("3. DELETE TASK")
    print("4. TASK HISTORY")
    print("5. EDIT TASK")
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
        print("CHOICE INVALID....")
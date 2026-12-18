import mysql.connector
import os
from dotenv import load_dotenv
from tabulate import tabulate

load_dotenv()

host=os.getenv("DB_HOST", "localhost")
user=os.getenv("DB_USER", "root")
password=os.getenv("DB_PASSWORD")
database=os.getenv("DB_NAME", "cherry")


db_config= {"host": host,
            "user": user,
            "password": password,
            "database": database}

def connect():
    return mysql.connector.connect(**db_config)

def ensure_table():
    conn = connect()
    sql="""create table if not exists tasks (
            id INT AUTO_INCREMENT PRIMARY KEY,
            task varchar(100) not null ,
            deadline date default null,
            status varchar(10) default 'pending'
            );"""
    sql2="""create table if not exists task_history (
            id INT PRIMARY KEY,
            task varchar(100) not null ,
            deadline date default null
            );"""

    with conn.cursor() as cursor:
        cursor.execute(sql)
        conn.commit()
        cursor.execute(sql2)
        conn.commit()
ensure_table()

def Check_task_list():
    conn = connect()
    sql="""select row_number() over() as t_id, task, deadline, status from tasks;"""
    with conn.cursor() as cursor:
        cursor.execute(sql)
        res=cursor.fetchall()
        headers=[x[0] for x in cursor.description]
        result=tabulate(res, headers=headers, tablefmt="psql")
        return result if result else None

def Check_task_history():
    conn = connect()
    sql="""select row_number() over() as t_id, task, deadline from task_history;"""
    with conn.cursor() as cursor:
        cursor.execute(sql)
        res=cursor.fetchall()
        headers=[x[0] for x in cursor.description]
        result=tabulate(res, headers=headers, tablefmt="psql")
        return result if result else None

def Count_completed():
    conn = connect()
    sql="""select count(*) from tasks where status!='pending';"""

    with conn.cursor() as cursor:
        cursor.execute(sql)
        res=cursor.fetchone()
        return res[0] if res else None

def Transfer_completed():
    conn = connect()
    sql="""insert into task_history (id, task, deadline) 
            select id, task, deadline from tasks where status='completed';"""
    sql2="""delete from tasks where status='completed';"""
    with conn.cursor() as cursor:
        cursor.execute(sql)
        conn.commit()
        cursor.execute(sql2)
        conn.commit()
    return True

def Serial_number(T_id,table):
    conn = connect()
    sql = f"""with res as (select row_number() over() as row_id, id,  task, deadline 
                    from {table}) 
             select id 
             from res 
             where row_id = %s"""
    with conn.cursor() as cur:
        cur.execute(sql, (T_id,))
        res = cur.fetchone()
        return res[0] if res else None

def Edit_task_id(T_id: int, col: str, val):
    conn = connect()
    sql = f"""update tasks set {col} = %s where id = %s;"""
    with conn.cursor() as cur:
        cur.execute(sql, (val, T_id))
        conn.commit()
        return True

def add_task_with_deadline(a_task, a_deadline):
    conn = connect()
    sql = """insert into tasks ( task, deadline) 
              values (%s, %s); """
    with conn.cursor() as cur:
        cur.execute(sql, (a_task, a_deadline))
        conn.commit()

def add_task_without_deadline(a_task):
    conn = connect()
    sql = """insert into tasks ( task) 
              values (%s); """
    with conn.cursor() as cur:
        cur.execute(sql, (a_task,))
        conn.commit()

def Delete_task_id(T_id):
    conn = connect()
    sql = f"""delete from tasks where id = {T_id};"""
    sql2= f"""insert into task_history (id, task, deadline) 
            select id, task, deadline from tasks where id = {T_id};"""
    with conn.cursor() as cur:
        cur.execute(sql2)
        conn.commit()
        cur.execute(sql)
        conn.commit()

def Truncate_task_history():
    conn = connect()
    sql="""truncate table task_history;"""
    with conn.cursor() as cursor:
        cursor.execute(sql)
        conn.commit()

def Task_undo(T_id):
    conn = connect()
    sql=f"""delete from task_history where id = {T_id};"""
    sql2=f"""insert into tasks ( id, task, deadline) 
             select id, task, deadline from task_history where id = {T_id};"""
    with conn.cursor() as cur:
        cur.execute(sql2)
        conn.commit()
        cur.execute(sql)
        conn.commit()
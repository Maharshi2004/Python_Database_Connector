import mysql.connector

conn=mysql.connector.connect(
    user='root',
    password='Mahi@2004',
    host='127.0.0.1',
    port=3306,
    database="code"
    )
print("Connected")

cur = conn.cursor()
cur.execute("show databases")
for data in cur:
    print(data[0])
# print(list(cur))  #we get an empty list here because cursor behaves 
                    #like an iterator once the data is read, it is consumed. So after the loop nothing is left.
a=conn.cursor()
#a.execute("use code")
a.execute("""create table if not exists tution1(
          v_id int primary key,
          v_name varchar(100) not null,
          v_views int,
          watchtime float)""")
a.execute("desc tution")
for i in a:
    print(i[0])
b=conn.cursor()
s="update tution set v_name='my tutorial' where v_id=103"
s1="delete from tution where v_id=106"
b.execute(s)
conn.commit()
print("Updated")
b.execute(s1)
conn.commit()
print("delete")
C=conn.cursor()
abc="select * from tution"
C.execute(abc)
d=C.fetchall()
for j in d:
    print(j)
print(f"{len(d)} rows got fetched")
V=conn.cursor()
abc="select * from tution"
V.execute(abc)
d1=V.fetchmany(9)
print(d1)
cur.close()
conn.close()
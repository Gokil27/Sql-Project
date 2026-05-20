import psycopg2
conn=psycopg2.connect(
    dbname="Database1",
    user="postgres",
    password="3161",
    host="localhost",
    port="5432"
)
cur=conn.cursor()
cur.execute("insert into employee1 values(10,'priyanka','male',8)")
cur.execute("select * from  employee1")
results=cur.fetchone()
print(results)
# for row in results:
#     print(row)
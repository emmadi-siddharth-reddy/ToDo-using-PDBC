import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Siddu@8642",
    database="testdb"
)

myCursor = mydb.cursor()
# sqlFormula = "INSERT INTO students VALUES (%s,%s)"
# student=[("Lohit",21), ("Ramesh",20), ("Vicky",23),("Bobby",22),("Gopi",24)]
# myCursor.executemany(sqlFormula,student)


# myCursor.execute("SELECT age FROM students")
# myresult = myCursor.fetchall()
# print(len(myresult))
# for row in myresult:
#     print(row)


sql = "SELECT * FROM students"
myCursor.execute(sql)
myresult = myCursor.fetchall()
for row in myresult:
    print(row[0]," | ", row[1])

# sql = "UPDATE STUDENTS SET age=20 WHERE NAME='LOHIT'"
# myCursor.execute(sql)
# mydb.commit()



#mydb.commit()

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import sqlite3


app = FastAPI()
class Student(BaseModel):
    name:str
    age:int
    course:str



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)



@app.get("/students")
def get_students():

    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()

    cursor.execute("SELECT*FROM students")

    students=cursor.fetchall()

    conn.close()

    return students

@app.post("/students")
def add_student(student:Student):

    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()

    cursor.execute(
        "INSERT INTO students(name,age,course)VALUES(?,?,?)",
        (student.name,student.age,student.course))
    
    conn.commit()
    conn.close()

    return{"message":"Student Added"}

@app.delete("students/{id}")
def  delete_student(id:int):

    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return{"message":"Deleted"}

@app.put("/students/{id}")
def update_student(id:int, student:Student):

    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()

    cursor.execute("""
                   UPDATE students
                   SET name=?,age=?,course=?
                   WHERE id=?
                   """,
                   (student.name, student.age, student.course,id)
                   )
    conn.commit()
    conn.close()
    return{"message":"Updated"}
    

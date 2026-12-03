from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def Hello():
    return {"this is a sample fast api application without authentication and authorization."}

db = [
    {"id": 1, "name": "prasanna kumar", "class": "diploma", "group": "student", "subject": "maths"},
    {"id": 2, "name": "rahul sharma", "class": "degree", "group": "student", "subject": "physics"},
    {"id": 3, "name": "anil kumar", "class": "intermediate", "group": "student", "subject": "chemistry"},
    {"id": 4, "name": "sneha reddy", "class": "diploma", "group": "student", "subject": "computer science"},
    {"id": 5, "name": "kiran kumar", "class": "degree", "group": "student", "subject": "mathematics"},
    {"id": 6, "name": "divya sharma", "class": "intermediate", "group": "student", "subject": "biology"},
    {"id": 7, "name": "arjun reddy", "class": "diploma", "group": "teacher", "subject": "maths"},
    {"id": 8, "name": "meena devi", "class": "degree", "group": "teacher", "subject": "physics"},
    {"id": 9, "name": "suresh babu", "class": "diploma", "group": "student", "subject": "electronics"},
    {"id": 10, "name": "kavya rao", "class": "intermediate", "group": "student", "subject": "english"}
]

@app.get("/get_students")
async def read_db():
    return db

@app.get("/get_student")
async def read_student(studId:int):
    return [i for i in db if i.get("id")==studId]

@app.get("/del_student")
async def delete_student(studId:int):
    global db
    # for i,j in enumerate(db):
    #     print(db[i])
    get_index = [index for index,value in enumerate(db) if value.get("id")==studId]
    db.pop(get_index[0])
    return db

@app.post("/upd_student")
async def update_student(studata:dict):
    global db
    get_index = [index for index,value in enumerate(db) if value.get("id")==studata.get("id")]
    db[get_index[0]] = studata
    return db

@app.post("/add_student")
async def adding_student(studata:dict):
    global db
    # get_index = [index for index,value in enumerate(db) if value.get("id")==studata.get("id")]
    db.append(studata)
    return db  
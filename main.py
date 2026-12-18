from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def get_students():
    return {"students":["Nupur", "Shyam","abc"]}

@app.post("/students")
def post_student():
    return {"message":"Student added successfully"} 

@app.put("/students")
def put_student():
    return{"message":"student information is updated"}

@app.delete("/students")
def delete_student():
    return{"message":"student information is deleted"}
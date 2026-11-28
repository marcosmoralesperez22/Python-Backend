from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# python -m uvicorn users:app --reload


class User(BaseModel):
    id:int
    name: str
    surname: str
    age: int

users_list = [User(id=1,name= "Marcos", surname= "Morales",age= 35 ),
           User(id=2,name="Moure", surname="eas",age=  23 ),
           User(id=3,name="Rubius", surname="Mangel",age= 45 )]



@app.get("/users")
async def usersjson():
    return [{"name":"Marcos","Surname": "Morales", "age" : "35" },
            {"name":"Morcos","Surname": "Morales","age" : "30" },
            {"name":"Mircos","Surname": "Morales" ,"age" : "25"}]


@app.get("/users")
async def users():
    return users_list



@app.get("/user/{id}")
async def user(id: int):
    return search_user(id)




@app.get("/userquery/")
async def user(id: int):
   return search_user(id)
   
   
 
def search_user(id:int):
    users= filter(lambda user : user.id ==id,users_list)
    try:
        return list(users)[0]
    except:
        return {"error" : "No se ha encontrado el error"}
    

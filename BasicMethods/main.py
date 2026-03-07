from fastapi import FastAPI
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional

class PostMusic(BaseModel):
    title: str
    url: str
    singer: str
    rating: int = 5
    description: Optional[str] = None

app = FastAPI()

# Get Method
@app.get('/')
async def get_music():
    return {"msg": "All music is here"}

@app.get('/user/{id}')  #id is string
async def get_user(id:int):   # id is converted to int
    return {"msg": f"User with id {id}"}



# Post Method without Pydantic
@app.post('/new-music')
async def new_music(payload: dict = Body(...)):
    print(payload)
    return {"msg": "New Music Posted."}

# Post Method with Pydantic
@app.post('/upload-music')
async def upload_music(data: PostMusic):
    print(data)
    print(data.title)
    print(data.url)
    print(data.singer)
    print(data.rating)
    print(data.description)
    return {"msg": "New Music Posted."}

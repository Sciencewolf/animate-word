from fastapi import FastAPI

api = FastAPI()

@api.get("/word")
def get_word(word):
    pass


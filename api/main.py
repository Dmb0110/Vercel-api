from fastapi import FastAPI

app = FastAPI()

@app.get('/')
async def receber():
    return 'Parabens dev,vc conseguiu fazer deploy da sua api'
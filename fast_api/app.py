from http import HTTPStatus

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from fast_api.schemas import Message

app = FastAPI()


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Hello world!'}
    # return {'message': 'Hello world!'}


@app.get('/msg', response_class=HTMLResponse)
def msg():
    return """

    <!DOCTYPE html>
    <html>
    <body>

    <h1> Olá mundo </h1>

    </body>
    </html>
"""

from flask import Flask
from calculadora import sumar, restar, multiplicar

app = Flask(__name__)


@app.route('/')
def index():
    return f"""
    <h1>Pipeline CI/CD Local</h1>
    <p>Esta aplicacion fue desplegada automaticamente por el pipeline.</p>
    <ul>
      <li>2 + 3 = {sumar(2, 3)}</li>
      <li>10 - 4 = {restar(10, 4)}</li>
      <li>6 x 7 = {multiplicar(6, 7)}</li>
    </ul>
    """


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

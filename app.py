from flask import Flask

app = Flask(__name__)

#1
@app.route("/")
def home():
    return "Добро пожаловать! Это мой Flask-сервер."

@app.route("/about")
def about():
    return "Автор: Ваше имя. Изучаю Python и Flask."

@app.route("/skills")
def skills():
    return "Навыки: Python, Flask, HTML, CSS."

@app.route("/contact")
def contact():
    return "Email: example@gmail.com"

#2
@app.route("/temperature/<int:t>")
def temperature(t):
    if t < 0:
        return "Мороз"
    elif t <= 20:
        return "Прохладно"
    elif t <= 30:
        return "Тепло"
    else:
        return "Жара"

#3
@app.route("/math/<operation>/<int:a>/<int:b>")
def math(operation, a, b):
    if operation == "add":
        return f"Результат: {a + b}"
    elif operation == "sub":
        return f"Результат: {a - b}"
    elif operation == "mul":
        return f"Результат: {a * b}"
    elif operation == "div":
        if b == 0:
            return "Ошибка: деление на ноль!"
        return f"Результат: {a / b}"
    else:
        return "Неизвестная операция."

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    profile = {
        "name": "Андрей Косовский",
        "role": "Начинающий Python-разработчик",
        "about": "Создаю веб-приложения и автоматизирую рутинные задачи. Увлекаюсь изучением новых технологий.",
        "skills": ["Python", "Flask", "HTML5", "CSS3", "SQL", "Git"],
        "projects": [
            {
                "title": "Веб-сервер с базой данных",
                "desc": "Python • Flask • SQL",
                "url": "https://github.com"
            },
            {
                "title": "Сайт-визитка портфолио",
                "desc": "Python • Flask • HTML / CSS",
                "url": "https://github.com"
            }
        ],
        "telegram": "https://t.me",
        "github": "https://github.com",
        "email": "example@mail.com"
    }
    return render_template("index.html", profile=profile)

if __name__ == "__main__":
    app.run(debug=True)

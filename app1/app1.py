from flask import Flask, render_template

# П. 5. Берём шаблон из /storage, куда его монтирует Compose.
app = Flask(__name__, template_folder='/storage')


# П. 5. Добавил /, чтобы открывался https://localhost.
@app.route('/')
@app.route('/hello')
def hello_world():
    return render_template('index.html', source_app='app1')


if __name__ == '__main__':
    # П. 4. Убрал debug=True, чтобы не показывать отладчик при ошибке.
    app.run(host='0.0.0.0', port=8080)

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

# 이 부분이 반드시 있어야 두 번째 페이지가 작동합니다!
@app.route('/flowers')
def flower_list():
    return render_template('flowers.html')

if __name__ == '__main__':
    app.run(debug=True)


from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def login():
    username = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        # You can add logic here to verify credentials
    return render_template('index.html', username=username)

if __name__ == '__main__':
    app.run(debug=True)

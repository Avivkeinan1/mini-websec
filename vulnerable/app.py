from flask import Flask, request, session, render_template

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Insecure secret key

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    # Insecure: No validation or hashing of passwords
    session['user'] = username
    return 'Logged in as ' + username

@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return 'Welcome to your dashboard, ' + session['user']
    return 'You are not logged in'

if __name__ == '__main__':
    app.run(debug=True)
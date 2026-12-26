from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1 style='color:green;text-align:center'>TEEM LIBRARY</h1>
    <p style='text-align:center'>Welcome Maxwell Fred</p>
    <p style='text-align:center'>TEEM Development Center College, Zomba</p>
    <p style='text-align:center'>📚 Materials | ✉️ Inbox | 👤 Profile</p>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)

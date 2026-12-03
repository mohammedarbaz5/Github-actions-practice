#this code is from two tier flask app:latest
#Flask App
from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def hello_world():
  return render_template('index.html')

#Server Health Check
@app.route('/health')
def health():
  return 'Server is up and running'

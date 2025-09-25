from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "🚀 Welcome to My Campus API - Built by Utkarsh"

@app.route('/health')
def health():
    return jsonify(
        status="UP",
        message="Server running strong!",
        student="CST Final Year"
    )

@app.route('/about')
def about():
    return jsonify(
        developer="Utkarsh",           
        college="SSPU",          
        purpose="Campus Notice Board API",
        built_with="Python + Flask + Grit"
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
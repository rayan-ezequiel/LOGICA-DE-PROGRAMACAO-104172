from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')
@app.route('/Sobre')
def sobre():
    return render_template('sobre.html')
@app.route('/Serviços')
def servicos():
    return render_template('servico.html')
if __name__ == '__main__':
    app.run(debug=True)
    
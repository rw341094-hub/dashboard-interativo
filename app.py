from flask import Flask,request,jsonify
from flask_cors import CORS 

app = Flask(__name__)
CORS(app)

base_dados = []

@app.route("/leitura", methods=["POST"])
def recebe_leituras():
        dados= request.json 
        base_dados.append(dados)
        print("Dados recebidos!",dados)
        return jsonify(
                {
                   "mensagem":"Dados recebidos"     
                }
        ) 
        
@app.route("/listar",methods=["GET"])
def vizualizacao():
    return jsonify(base_dados)

app.run(host="0.0.0.0",port=8000)





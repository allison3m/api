# Importa as bibliotecas necessárias do Flask
# Flask -> cria o servidor da API
# jsonify -> transforma dados Python (listas, dicionários) em formato JSON
# request -> serve para ler os dados que chegam na requisição (POST, PUT etc.)
from flask import Flask, jsonify, request

# Cria uma instância da aplicação Flask.
# Isso é o "coração" do servidor.
app = Flask(__name__)

# ---------- ROTA DE TESTE / MONITORAMENTO ----------
# Esta rota serve para testar se o servidor está funcionando corretamente.
# Ela responde na URL: http://127.0.0.1:5000/health
@app.route ("/health")
def health():
        # jsonify converte o dicionário em JSON para o navegador entender
    return jsonify({"status":"ok",
                     "mensagem":"API de chamada no ar!"})

# ---------- "BANCO DE DADOS" SIMPLES ----------
# Aqui estamos criando uma lista vazia para armazenar as chamadas.
# Em um projeto real, esses dados iriam para um banco (MySQL, MongoDB etc.)
chamadas = [] 
# ---------- ROTA GET /chamada ----------
# Essa rota devolve TODAS as chamadas que já foram registradas.
# Se ninguém tiver registrado nada, retorna uma lista vazia: []
@app.route("/chamada", methods=["GET"])
def listar_chamadas():
    return jsonify(chamadas)
    # jsonify converte a lista Python em JSON
    # Exemplo de resposta: [{"nome": "Allison", "presente": true}]



    # ---------- ROTA POST /chamada ----------
# Essa rota serve para RECEBER novos registros de presença.
# Ela espera que alguém envie um JSON com os dados de uma chamada.
@app.route("/chamada", methods=["POST"])
def registrar_chamada():
# Lê os dados enviados pelo cliente (ex: Excel, Postman, outro app)
    dados = request.get_json()
    # Adiciona esses dados à lista "chamadas
    chamadas.append(dados)
    # Retorna uma mensagem confirmando o sucesso
    return jsonfy({"mensagem":"Chamada registrada com sucesso!","dados":dados}), 201

    # O número 201 é um "código HTTP" padrão para "Created" (criado com sucesso)


# ---------- EXECUÇÃO DO SERVIDOR ----------
# Essa parte garante que o servidor só será iniciado se este arquivo
# for executado diretamente (e não importado por outro).
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
    # app.run inicia o servidor Flask
    # debug=True -> reinicia automaticamente quando o código é alterado
    # host="0.0.0.0" -> permite acesso local e pela rede
    # port=5000 -> define a porta do servidor
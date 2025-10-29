import socket
import json
from bd import init_bd, insert_bd, search_bd, delete_bd, insert_automatic
import time
import hashlib
import csv

HOST = '72.30.0.126'
PORT = 80

def gera_hash(texto):
    return hashlib.sha1(texto.encode("utf-8")).hexdigest()

def head_HTTP(stats, mensagem):
    return (
        f"HTTP/1.1 {stats}\r\n"
        f"Content-Length: {len(mensagem.encode())}\r\n\r\n"
        f"{mensagem}"
    )

def register(hash):
    result = insert_bd(hash)
    if result:
        return head_HTTP("200 OK",'')
    else:
        return head_HTTP("404 Not Found",'')

def pagina(id):
    result = search_bd(id)
    if result:
         return head_HTTP("200 OK","<html>\n<body><h1>Acesso Valido</h1></body>\n</html>\n")
    else:
        return head_HTTP("404 Not Found", '')

def deleta(id):
    result = delete_bd(id)
    if result:
        return head_HTTP("200 OK","")
    else:
        return head_HTTP("404 Not Found","")

def server():
    num_reqs = 0
    inicio_total = 0
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen(10)
        print(f"Servidor HTTP rodando em http://{HOST}:{PORT}")

        while True:
            client_socket, addr = server_socket.accept()
            # print(f"\nConexao de {addr}")

            with client_socket:
                inicio_req = time.time()
                request = client_socket.recv(1024).decode()
                if not request:
                    # print("Cliente fechou a conexao")
                    continue

                # print("Requisicao recebida:")
                # print(request)

                header, mensagem = request.split("\r\n\r\n", 1)
                linha_caminho = header.splitlines()[0]      
                primitiva, caminho, _ = linha_caminho.split()  
                

                if primitiva == "POST" and caminho == "/cadastra":
                    try:
                        mensagem_dict = json.loads(mensagem)
                        if "nome" in mensagem_dict and "matricola" in mensagem_dict:
                            hash = gera_hash(mensagem_dict["nome"] + " " + mensagem_dict["matricola"])
                            response = register(hash)
                        else:
                            response = head_HTTP("400 Bad Request", "")
                    except:
                        response = head_HTTP("400 Bad Request",'')

                elif primitiva == "GET" and caminho == "/index":
                    linha_id = header.splitlines()[2]       
                    _, id = linha_id.split()
                    response = pagina(id)
                elif primitiva == "DELETE" and caminho == "/excluir":
                    linha_id = header.splitlines()[2]       
                    _, id = linha_id.split()
                    response = deleta(id)
                else:
                    response = head_HTTP("404 Not Found","")  

                client_socket.sendall(response.encode())

                if inicio_total == 0:
                    inicio_total = inicio_req

                fim_req = time.time()
                latencia = fim_req - inicio_req
                num_reqs += 1
                tempo_total = fim_req - inicio_total
                throughput = num_reqs / tempo_total if tempo_total > 0 else 0
                # print(f"{num_reqs} | {tempo_total:.3f} | {latencia:.3f} | {throughput:.2f}")

                with open('res_seq.csv', 'a', newline='') as arquivo_csv:
                    escritor = csv.writer(arquivo_csv)
                    escritor.writerow([num_reqs, fim_req - inicio_total, f"{latencia}", f"{throughput}"])

                # print("Conexao encerrada")

if __name__ == '__main__':
    init_bd()
    insert_automatic()
    with open("res_seq.csv", 'w', newline='') as arquivo_csv:
        escritor = csv.writer(arquivo_csv)
        escritor.writerow(["Num_Requisicao", "Tempo_Total", "Latencia", "Throughput"])
    server()

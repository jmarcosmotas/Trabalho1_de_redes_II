import socket
import hashlib
import json
import time

HOST = '72.30.0.254'
PORT = 80

def gera_hash(texto):
    return hashlib.sha1(texto.encode("utf-8")).hexdigest()

def headerHTTP(primitiva, caminho, hash, mensagem):

    return (
        f"{primitiva} /{caminho} HTTP/1.1\r\n"
        f"Host: {HOST}:{PORT}\r\n"
        f"X-Custom-ID: {hash}\r\n\r\n"
        f"{mensagem}"
    )

def claent_teste():
    cont = 1
    for i in range(1,1000):  
        hash = gera_hash(f"aluno{i} {723000 + i}")    
        requisicao = headerHTTP("GET", "index", hash, "") 

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:      
            s.connect((HOST, PORT))
            s.sendall(requisicao.encode())
            response = s.recv(4096)
            print(response.decode())
        cont += 1
        if cont > 1000:  
            cont = 1


# def claent():
#     while True:
#         op = input("\nDIGITE:\n[1] - Cadastrar\n[2] - Busca Pagina\n[3] - Deletar\n[0] - Sair\n")

#         if op == "0":
#             print("cliente Encerrando")
#             break

#         nome = input("Name: ")
#         matricula = input("Matricula: ")
#         hash = gera_hash(nome + " " + matricula)

#         if op == "1": 
#             mensagem = json.dumps({
#             "nome": nome,
#             "matricola": matricula
#             })
#             requisicao = headerHTTP("POST", "cadastra","", mensagem)

#         elif op == "2":
#             requisicao = headerHTTP("GET", "index",hash, "")

#         elif op == "3":
#             requisicao = headerHTTP("DELETE", "excluir", hash, "")

#         else:
#             print("Opcao invalida!")
#             continue
#         print(requisicao)   
#         with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:      
#             s.connect((HOST, PORT))
#             s.sendall(requisicao.encode())

#             response = s.recv(4096)

#             print(response.decode())

if __name__ == '__main__':
    time.sleep(30)
    claent_teste()
    # claent()


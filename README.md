# Execução dos Servidores Web

## 1 Criar a imagem do Ubuntu com Dockerfile

```bash
docker build -t ubuntu_python .
````
## 2 Configura Modo de execução
#### 1 Modo Manual

Atenção: Para executar no modo manual:

Descomente a função client() no arquivo cliente dos clientes antes de iniciar os contêineres.

Comente a função test() e a fucunção time.sleep(30).

Comente a linha do docker-compose.yml que executa o cliente automaticamente.

Após iniciar os contêineres, você pode acessar um cliente usando o **nome do host** definido no `docker-compose.yml`.

Exemplo:

```bash
docker exec -it nome_do_container_cliente bash
````

#### 2️ Modo Automático

No **modo automático**, os clientes realizam todas as requisições automaticamente.  
Após a execução, você pode visualizar os resultados de desempenho nos arquivos .csv localizados na pasta /app de cada servidor, incluindo:

Número de requisições processadas

Tempo total para todas as requisições

Latência média por requisição

Throughput (requisições por segundo)


## 3️ Iniciar os contêineres

```bash
docker compose up -d
````
## 4️ Após Iniciar o Contêiner no Modo Manual

Depois de iniciar o contêiner do cliente no **modo manual**  na pasta /app deve executar o cliente:

```bash
python3 nome_do_cliente.py
````

Ao executar, será exibido um menu interativo, permitindo que você:

[1] - Cadastrar usuários (informando nome e matrícula)

[2] - Solicitar páginas HTML

[3] - Remover usuários



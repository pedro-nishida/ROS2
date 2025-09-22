# Projeto Chatter ROS 2

Este projeto demonstra um sistema de comunicação básico de publicador/assinante (publisher/subscriber) em ROS 2. Ele contém um pacote chamado `chatter_app` com dois nós:

-   `talker`: Publica uma mensagem "Olá, mundo!" com um contador incremental a cada segundo em um tópico chamado `chatter`.
-   `listener`: Assina o tópico `chatter` e imprime as mensagens recebidas no console.

## Estrutura do Projeto

O workspace está estruturado da seguinte forma:

```
ros2_ws/
├── src/
│   └── chatter_app/
│       ├── chatter_app/
│       │   ├── __init__.py
│       │   ├── talker.py
│       │   └── listener.py
│       ├── package.xml
│       ├── setup.py
│       └── ...
├── build/
├── install/
└── log/
```

## Processo de Criação

1.  **Criação do Workspace:**
    Um workspace ROS 2 foi criado para organizar os pacotes.
    ```bash
    mkdir -p ros2_ws/src
    cd ros2_ws/src
    ```

2.  **Criação do Pacote:**
    O pacote `chatter_app` foi criado usando o tipo de compilação `ament_python`.
    ```bash
    ros2 pkg create --build-type ament_python chatter_app
    ```

3.  **Criação dos Nós:**
    -   `talker.py`: Um nó publicador que envia mensagens.
    -   `listener.py`: Um nó assinante que recebe mensagens.
    Ambos os arquivos foram criados dentro do diretório `chatter_app/chatter_app`.

4.  **Configuração dos Entry Points:**
    O arquivo `setup.py` foi modificado para registrar os scripts `talker` and `listener` como executáveis (entry points), permitindo que sejam executados com `ros2 run`.

5.  **Compilação (Build):**
    O pacote foi compilado a partir da raiz do workspace (`ros2_ws`) usando `colcon`.
    ```bash
    cd /home/user/Programacao/ros2_ws
    colcon build
    ```

## Como Executar

Para executar os nós, você precisará de dois terminais.

### Terminal 1: Executando o Talker (Publicador)

1.  **Navegue até o Workspace:**
    ```bash
    cd /home/user/Programacao/ros2_ws
    ```

2.  **Fonte o Setup do Workspace:**
    Isso torna os pacotes do seu workspace visíveis para o ROS 2.
    ```bash
    source install/setup.bash
    ```

3.  **Execute o Nó `talker`:**
    ```bash
    ros2 run chatter_app talker
    ```
    O terminal começará a exibir as mensagens que estão sendo publicadas.

### Terminal 2: Executando o Listener (Assinante)

1.  **Abra um novo terminal.**

2.  **Navegue até o Workspace:**
    ```bash
    cd /home/user/Programacao/ros2_ws
    ```

3.  **Fonte o Setup do Workspace:**
    ```bash
    source install/setup.bash
    ```

4.  **Execute o Nó `listener`:**
    ```bash
    ros2 run chatter_app listener
    ```
    Este terminal começará a imprimir as mensagens recebidas do `talker`.

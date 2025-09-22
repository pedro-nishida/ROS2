# Projeto Calculadora ROS 2 (Cliente/Servidor)

Este projeto demonstra um sistema de comunicação síncrona (requisição/resposta) em ROS 2 usando serviços. Ele contém um pacote chamado `calculator_app` com dois nós:

-   `calculator_server`: Um nó que fornece um serviço chamado `/add_two_ints`. Ele aguarda uma requisição com dois números inteiros, os soma e retorna o resultado.
-   `calculator_client`: Um nó que chama o serviço `/add_two_ints` com dois números fornecidos como argumentos de linha de comando, aguarda a resposta e imprime o resultado.

## Estrutura do Projeto

O pacote está localizado dentro do workspace `ros2_ws`:

```
ros2_ws/
└── src/
    └── calculator_app/
        ├── calculator_app/
        │   ├── __init__.py
        │   ├── calculator_server.py
        │   └── calculator_client.py
        ├── package.xml
        ├── setup.py
        └── ...
```

## Processo de Criação

1.  **Criação do Pacote:**
    O pacote `calculator_app` foi criado com o tipo de compilação `ament_python` e as dependências necessárias (`rclpy` para a biblioteca de cliente ROS 2 e `example_interfaces` para o tipo de serviço `AddTwoInts`).
    ```bash
    cd /home/user/Programacao/ros2_ws/src
    ros2 pkg create --build-type ament_python calculator_app --dependencies rclpy example_interfaces
    ```

2.  **Criação dos Nós:**
    -   `calculator_server.py`: Implementa o servidor que oferece o serviço de soma.
    -   `calculator_client.py`: Implementa o cliente que envia a requisição e aguarda a resposta.

3.  **Configuração dos Entry Points:**
    O arquivo `setup.py` foi atualizado para que os scripts `calculator_server` e `calculator_client` pudessem ser executados usando `ros2 run`.

4.  **Compilação (Build):**
    O pacote foi compilado a partir da raiz do workspace.
    ```bash
    cd /home/user/Programacao/ros2_ws
    colcon build --packages-select calculator_app
    ```

## Como Executar

Para executar o sistema, você precisará de dois terminais.

### Terminal 1: Executando o Servidor

1.  **Navegue até o Workspace:**
    ```bash
    cd /home/user/Programacao/ros2_ws
    ```

2.  **Fonte o Setup do Workspace:**
    Isso garante que o ROS 2 possa encontrar e executar os nós do seu pacote.
    ```bash
    source install/setup.bash
    ```

3.  **Execute o Nó `calculator_server`:**
    ```bash
    ros2 run calculator_app calculator_server
    ```
    O servidor será iniciado e ficará aguardando por requisições no serviço `/add_two_ints`.

### Terminal 2: Executando o Cliente

1.  **Abra um novo terminal.**

2.  **Navegue até o Workspace:**
    ```bash
    cd /home/user/Programacao/ros2_ws
    ```

3.  **Fonte o Setup do Workspace:**
    ```bash
    source install/setup.bash
    ```

4.  **Execute o Nó `calculator_client`:**
    Execute o cliente passando dois números inteiros como argumentos.
    Por exemplo, para somar 7 e 8:
    ```bash
    ros2 run calculator_app calculator_client 7 8
    ```
    O cliente enviará os números para o servidor, receberá a resposta e imprimirá o resultado no console. Você pode executar este comando várias vezes com números diferentes.

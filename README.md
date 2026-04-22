### Python IDE ###

Desenvolvedor: Guilherme H. Vieira N.

1 - Como executar o projeto
    
    Basta executar o server.py em :server/server.py
    
    Com o comando:
    -> python3 server.py

    Em seguida acessar no navegador http://localhost:6543

2 - Estrutura da aplicação

    solução Remote IDE/
    ├── IDE/
    │   └── index.html      # Interface (Frontend)
    ├── server/
    │   └── server.py       # API e Engine de Execução (Backend)
    └── README.md

3 - Principais decisões

    Frontend (index.html): Optei pela biblioteca CodeMirror para a interface. Diferente de um textarea comum, ela oferece realce de sintaxe e numeração de linhas, elevando a UX (Experiência do Usuário). No envio, implementei uma normalização de caracteres (TAB para espaços) para evitar erros de sintaxe no Python.

    Backend (server.py): Utilizei a biblioteca nativa http.server para requisições HTTP. Para a engine de execução utilizei a biblioteca subprocess em vez de exec(). Isso garante:

    Isolamento: O código do usuário roda em um processo separado.

    Segurança (Timeout): O servidor encerra execuções que ultrapassem 5 segundos, prevenindo ataques de negação de serviço (DoS) por loops infinitos (While true).

    Também foi implementado o tratamento para requisições OPTIONS (CORS), para GET o uso da translate_path que direciona para o index.html e por fim a reutilização de porta no socket para garantir que o servidor reinicie sem conflitos "Address already in use"

4 - Limitações da Solução

    Persistência: A solução não salva arquivos. Minha implementação foi focada na execução e integração da IDE
    
    Execução Linear: Não é possível executar o código linha por linha como no jupyter, apenas o script completo.

5 - O que você optou por não implementar

    Optei por não implementar uma gestão de arquivos em banco de dados (Como SQL ou MySQL) e mantive o foco na função principal proposta no projeto.

    Não implementei execução linear pois seria necessário gerenciar sessões de usuarios e manter um processo ativo podendo afetar o desempenho do sistema.

    Autentificação / login de usuário, não implementei pois o foco principal para esse entrega, um sistema que executa um script em um servidor, mas por meio de protocolos de autentificação essa implementação não seria muito complexa.

    Terminal interativo, o sistema não suporta interação no terminal ou seja um input durante a execução como ler um valor, o objetivo principal é uma solução simples e com essa interação seria necessário a implementação de WebSockets que tornaria a comunicação bidirecional e não estática como está implementado.

6 - Lista de melhoria 

    Segurança:
        Docker: executar o código dentro de containers impede acesso indevido ao sistema de arquivos do servidor. (Mesmo que eu tenha optado pelo uso de subprocess)

        Bibliotecas indevidas: Bloquear o uso de bibliotecas indevidas como 'os' através da análise prévia do código antes da execução.

    Perfomance:
        Processamento Assíncro: Utilização de filas para multiplas requisições de código simultâneas.
        
        Paralelização: Uma opção que pode ser interessante é a paralelização das threads por meio da conexão TCP multi-threading.
    
    Experiência do Usuário:
        Gestão de Arquivos: Com dashboard interativo para salvar, editar e excluir scripts do usuário vinculados ao banco de dados.

        Implementação de WebSockets: Permite interação do usuário com output em tempo real até o fim da execução

    Gestão:
        Logs e monitoramentos para gestão dos servidores.

- Uso de IA

    Conforme às intruções do processo de desenvolvimento, estou informando que realizei o uso de Inteligência artificial como ferramenta de auxilio para descoberta da biblioteca CodeMirror evitando o uso de frameworks pesados como react e vue. Além disso busquei uma orientação técnica sobre a segurança de execução que me resultou na alteração de metodos exec() no servidor pela biblioteca subprocess que utilizei no desenvolvimento.

OBS: Durante o desenvolvimento realizei alguns testes e registrei em testes.txt
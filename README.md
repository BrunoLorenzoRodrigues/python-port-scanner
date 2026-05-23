# python-port-scanner
Trabalho de Enumeração de Rede - Port Scanner em Python
Breve Relato: Desenvolvimento do Port Scanner em Python


Objetivo: O projeto consistiu no desenvolvimento de uma ferramenta de Enumeração de Rede (Port Scanner) construída do zero em Python, utilizando a biblioteca socket para interagir com a rede e testar a conectividade TCP.

O que foi desenvolvido e implementado:

Scanner Básico (Fase 1): Desenvolvemos o script basico.py, que recebe o IP e uma porta específica diretamente via linha de comando (sys.argv). A ferramenta verifica o status da porta usando conexão TCP, conta com tratamento de exceções para evitar travamentos e obedece ao requisito de timeout máximo de 2 segundos.

Scanner Avançado (Fase 3): Criamos o script scanner.py, desenhado para escanear intervalos completos de portas (ex: 1 a 1024). Para solucionar a lentidão das varreduras sequenciais, implementamos Multithreading, o que reduziu o tempo total de scan das 1024 portas para cerca de 10 segundos.

Funcionalidades Extras: O script avançado não apenas diz se a porta está aberta, mas também identifica o serviço rodando nela e realiza Banner Grabbing (conseguindo capturar, por exemplo, a mensagem oculta "Where are you?" na porta 512 da VM de testes). Ao final da execução, o programa gera automaticamente um relatório em .txt com todos os resultados.

Conclusão dos Testes:
A ferramenta foi testada com sucesso tanto contra alvos externos na internet (ex: DNS do Google na porta 443) quanto localmente contra a Máquina Virtual de laboratório (192.168.56.102), atendendo a todos os requisitos solicitados. Os vídeos anexados na entrega demonstram as execuções na prática.

Prontinho! Esse texto resume to
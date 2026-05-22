import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor

# Função para tentar capturar o banner do serviço
def capturar_banner(ip, porta):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.0)
        s.connect((ip, porta))
        # Envia um dado genérico para provocar uma resposta do servidor
        s.send(b"Hello\r\n") 
        # Lê a resposta (banner)
        banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
        s.close()
        return banner[:50] # Retorna apenas os primeiros 50 caracteres
    except:
        return "Nenhum banner retornado"

# Função que testa uma única porta (agora preparada para rodar em paralelo)
def escanear_porta(ip, porta, lista_abertas):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    
    try:
        resultado = s.connect_ex((ip, porta))
        if resultado == 0:
            # Tenta descobrir o nome do serviço pelo número da porta
            try:
                nome_servico = socket.getservbyport(porta)
            except:
                nome_servico = "Desconhecido"
            
            # Chama a função de banner grabbing
            banner = capturar_banner(ip, porta)
            
            # Monta a mensagem completa
            info = f"[+] Porta {porta} ABERTA | Serviço: {nome_servico} | Banner: {banner}"
            print(info)
            lista_abertas.append(info)
            return True
        return False
    except:
        return False
    finally:
        s.close()

def scanner_avancado(ip, porta_inicio, porta_fim):
    print(f"\nIniciando varredura AVANÇADA em {ip}...")
    print(f"Range: {porta_inicio}-{porta_fim} (Com Multithreading)\n")
    
    tempo_inicio = time.time()
    portas_abertas_encontradas = []
    portas_fechadas = 0
    
    # Inicia o Multithreading (testando até 50 portas simultaneamente)
    with ThreadPoolExecutor(max_workers=50) as executor:
        futuros = []
        for porta in range(porta_inicio, porta_fim + 1):
            # Envia a tarefa para o executor ao invés de esperar
            futuros.append(executor.submit(escanear_porta, ip, porta, portas_abertas_encontradas))
        
        # Conta quantas falharam (fechadas)
        for futuro in futuros:
            if not futuro.result():
                portas_fechadas += 1

    tempo_fim = time.time()
    tempo_total = tempo_fim - tempo_inicio
    
    # Salva o resultado num arquivo .txt
    nome_arquivo = f"scan_{ip}.txt"
    with open(nome_arquivo, "w") as arquivo:
        arquivo.write(f"Resultados do Scan - Alvo: {ip}\n")
        arquivo.write("-" * 40 + "\n")
        for linha in portas_abertas_encontradas:
            arquivo.write(linha + "\n")
        arquivo.write("-" * 40 + "\n")
        arquivo.write(f"Total Abertas: {len(portas_abertas_encontradas)} | Total Fechadas: {portas_fechadas}\n")
        arquivo.write(f"Tempo total: {tempo_total:.2f} segundos\n")

    # Exibe o resumo final
    print("\n" + "="*40)
    print("RESUMO DA VARREDURA AVANÇADA")
    print("="*40)
    print(f"Portas Abertas: {len(portas_abertas_encontradas)}")
    print(f"Portas Fechadas: {portas_fechadas}")
    print(f"Tempo total: {tempo_total:.2f} segundos (Olha a diferença!)")
    print(f"Resultados salvos no arquivo: {nome_arquivo}")
    print("="*40)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso correto: python scanner.py <IP> <PORTA_INICIO-PORTA_FIM>")
        sys.exit(1)
        
    alvo_ip = sys.argv[1]
    range_portas = sys.argv[2].split('-') 
    porta_inicio = int(range_portas[0])
    porta_fim = int(range_portas[1])
    
    scanner_avancado(alvo_ip, porta_inicio, porta_fim)
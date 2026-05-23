import socket
import sys

def scan_single_port(ip, port):
    print(f"Iniciando verificação no IP {ip} na porta {port}...\n")
    
    try:
        # Cria o socket TCP
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Define o timeout de 2 segundos exigido na Fase 1
        s.settimeout(2)
        
        # Tenta conectar. O connect_ex retorna 0 se a conexão for bem sucedida.
        resultado = s.connect_ex((ip, port))
        
        if resultado == 0:
            print(f"[+] SUCESSO: A porta {port} está ABERTA em {ip}!")
        else:
            print(f"[-] A porta {port} está FECHADA ou filtrada em {ip}.")
            
        # Fecha a conexão
        s.close()
        
    except socket.error as erro:
        print(f"Erro de conexão: Não foi possível alcançar o host. Detalhes: {erro}")
    except ValueError:
        print("Erro: Certifique-se de digitar um número de porta válido.")

if __name__ == "__main__":
    # Verifica se o usuário passou o IP e a PORTA no terminal
    if len(sys.argv) != 3:
        print("Uso incorreto!")
        print("Digite no terminal: python basico.py <IP> <PORTA>")
        sys.exit(1)
        
    alvo_ip = sys.argv[1]
    
    # Converte o argumento da porta para número inteiro
    try:
        alvo_porta = int(sys.argv[2])
        scan_single_port(alvo_ip, alvo_porta)
    except ValueError:
        print("Erro: A porta deve ser um número inteiro.")
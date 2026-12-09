import socket
import subprocess
import sys
import os 
import time

help = """uso: chat.py -s porta [--nolog]
       chat.py -c ip porta
       chat.py -h

Chat TCP entre dois terminais, em turnos (um fala, o outro responde).

MODOS:
  -s porta          escuta na porta e aguarda um cliente conectar
  -c ip porta       conecta ao servidor em ip:porta

OPÇÕES:
  --nolog           servidor: não grava a conversa em chat.log
  -h, --help        mostra esta ajuda e sai

COMANDOS (digitados no servidor durante a conversa):
  /hist, /history   exibe o histórico salvo
  /apagar, /erase   apaga o histórico
  /sair, /exit      encerra a conexão e fecha os dois lados

EXEMPLOS:
  python3 chat.py -s 4444                 servidor com histórico
  python3 chat.py -s 4444 --nolog         servidor sem histórico
  python3 chat.py -c 192.168.0.10 4444    cliente

NOTAS:
  - Portas válidas: 1 a 65535 (abaixo de 1024 exige permissão de root).
  - Com --nolog, /hist e /apagar ficam indisponíveis.
  - O histórico fica em chat.log, no diretório atual."""

MENU_LOG = """
COMANDOS DISPONÍVEIS:

  /hist       mostra o histórico da conversa      (/history)
  /filtro     pesquisa mensagens no histórico     (/filter)
  /apagar     apaga o histórico salvo             (/erase)
  /clear      limpa a tela
  /menu       mostra este menu                    (/)
  /sair       encerra a conexão                   (/exit)
"""


MENU_SEMLOG = """
COMANDOS DISPONÍVEIS:
  /clear    limpa a tela
  /menu     mostra este menu                 (/)
  /sair     encerra a conexão                (/exit)

  O histórico está desativado (--nolog).
"""

MENU_CLIENTE = """
COMANDOS DISPONÍVEIS:
  /clear    limpa a tela
  /menu     mostra este menu                 (/)
  /sair     encerra a conexão                (/exit)
"""

#Servidor com log
def Servidor_log():
    def save_log():
        while True:
            if os.path.exists("chat.log"):
                f = open("chat.log", "a")
                f.write(f"\n> {msg}\n")
                f.write(f"{client[0]}: {dados}\n")
                f.close()
                break
            else:
                f = open("chat.log", "w")
                f.write("Registro: ")
                f.close()
        

    def history():   
        while True:
            if os.path.exists("chat.log"):
                subprocess.run(["clear"])
                f = open("chat.log", "r")
                dados = f.read()
                if dados == "Registro: ":
                    print("-"*30)
                    print(f"  Histórico:")
                    print("-"*30)
                    print(" Nenhum resultado encontrado!\n")
                else:
                    print(dados)
                input(" ENTER para voltar..")
                subprocess.run(["clear"])        
                break      
            else:
                f = open("chat.log", "w")
                f.write("Registro: ")
                f.close()
    def remove_history():
        subprocess.run(["clear"])
        with open("chat.log", "w") as f:
            f.write("Registro: ")
        print(f"Conectado com {client[0]}:{client[1]}!\n")

    ip = "0.0.0.0"
    port = int(sys.argv[2])

    subprocess.run(["clear"])
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    #try:
    s.bind((ip, port))
    s.listen(1)
    print("Esperando conexão..")

    con, client = s.accept()
    subprocess.run(["clear"])
    print(f"Conectado com {client[0]}:{client[1]}!\n")

    try:
        while True:
            msg = input("> ")
            if msg in ("/history","/hist"):
                history()
                print(f"Conectado com {client[0]}:{client[1]}!\n")

            elif msg in ("/erase", "/eraser", "/apagar"):
                remove_history()

            elif msg in ("/exit","/sair"):
                con.send(msg.encode())
                subprocess.run(["clear"])
                print("Conexão encerrada!")
                s.close()
                exit()
            elif msg == "/clear":
                subprocess.run(["clear"])
                print(f"Conectado com {client[0]}:{client[1]}!\n")
                continue
            elif msg in ("/menu", "/"):
                subprocess.run(["clear"])
                print(MENU_LOG)
                input("\nENTER para continuar.")
                subprocess.run(["clear"])
                continue
            
            elif msg in ("/filtro", "/filter"):
                
                while True:
                    if os.path.exists("chat.log"):
                        subprocess.run(["clear"])
                        buscar = input("Filtro: ").lower()
                        
                        subprocess.run(["clear"])
                        print("-"*20)
                        print(f"Filtro: {buscar}")
                        print("-"*20)

                        cont = 0

                        with open("chat.log", "r") as f:
                            leit = f.read().splitlines()
                            for i in leit:
                                if buscar in i.lower():
                                    cont += 1
                                    print(f"[{cont}] {i}")

                        if cont == 0:
                            print("Nenhum resultado encontrado!")
                        input("\nEnter para continuar..")
                        subprocess.run(["clear"])
                        print(f"Conectado com {client[0]}:{client[1]}!\n")       
                        break    
                    else:
                        f = open("chat.log", "w")
                        f.write("Registro: ")
                        f.close()
                
            elif not msg:
                print("\033[A\r\033[2K", end="", flush=True)
                continue
            else:
                con.send(msg.encode())

                dados = con.recv(1024).decode()
                if dados in ("/sair", "/exit", "$exit"):
                    subprocess.run(["clear"])
                    print("Conexão encerrada!")
                    s.close()
                    exit() 
                elif not dados:
                    s.close()
                    subprocess.run(["clear"])
                    print("Conexão encerrada!")
                    break
                else:
                    print(f"{client[0]}: {dados}\n")
                    save_log()
    except OSError:
        print("Erro: a porta já está em uso.")
    except KeyboardInterrupt:
        con.send("$exit".encode())
        s.close()
        subprocess.run(["clear"])
        print("Conexão encerrada!") 
        exit()

#Servidor sem logs
def Servidor_semlogs():
    import socket,subprocess

    ip = "0.0.0.0"
    port = int(sys.argv[2])

    subprocess.run(["clear"])
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.bind((ip, port))
        s.listen(1)
        print("Esperando conexão..")

        con, client = s.accept()
        subprocess.run(["clear"])
        print(f"Conectado com {client[0]}:{client[1]}!\n")
        try:
            while True:
                msg = input("> ")
                if msg in ("/history","/hist"):
                    subprocess.run(["clear"])
                    input("Opção não disponível.")
                    subprocess.run(["clear"])
                    continue
                
                elif msg in ("/erase", "/eraser", "/apagar"):
                    subprocess.run(["clear"])
                    input("Opção indisponível.")
                    subprocess.run(["clear"])
                    continue
                
                elif msg in ("/exit","/sair"):
                    con.send(msg.encode())
                    subprocess.run(["clear"])
                    print("Conexão encerrada!")
                    s.close()
                    exit()
                elif msg == "/clear":
                    subprocess.run(["clear"])
                    print(f"Conectado com {client[0]}:{client[1]}!\n")
                    continue
                elif msg in ("/menu", "/"):
                    subprocess.run(["clear"])
                    print(MENU_SEMLOG)
                    input("\nENTER para continuar.")
                    subprocess.run(["clear"])
                    print(f"Conectado com {client[0]}:{client[1]}!\n")
                    continue
                elif not msg:
                    print("\033[A\r\033[2K", end="", flush=True)
                    continue
                else:
                    con.send(msg.encode())

                dados = con.recv(1024).decode()
                if dados in ("/sair", "/exit", "$exit"):
                    subprocess.run(["clear"])
                    print("Conexão encerrada!")
                    s.close()
                    exit() 
                elif not dados:
                    s.close()
                    subprocess.run(["clear"])
                    print("Conexão encerrada!")
                    break
                else:
                    print(f"{client[0]}: {dados}\n")
        except KeyboardInterrupt:
                con.send("$exit".encode())
                s.close()
                subprocess.run(["clear"])
                print("Conexão encerrada!") 
                exit()
    except OSError:
            print("Erro: a porta já está em uso.")

#Cliente
def Cliente():
    import socket,subprocess

    ip = sys.argv[2]
    port = int(sys.argv[3])

    subprocess.run(["clear"])
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    while True:
        try:
            s.connect((ip, port))
            subprocess.run(["clear"])
            print("Conectado com sucesso!")
            try:
                while True:
                    dados = (f"{s.recv(1024).decode()}")
                    if dados in ("/sair", "/exit", "$exit"):
                        s.close()
                        subprocess.run(["clear"])
                        print("Conexão encerrada!")
                        break
                    elif not dados:
                        s.close()
                        subprocess.run(["clear"])
                        print("Conexão encerrada!")
                        break
                    else:
                        print(f"\n{dados}")

                        while True:
                            msg = input("> ")
                            if msg in ("/exit","/sair"):
                                s.send(msg.encode())
                                subprocess.run(["clear"])
                                print("Conexão encerrada!")
                                s.close()
                                exit()
                            elif msg == "/clear":
                                subprocess.run(["clear"])
                                print("Conectado com sucesso!")
                            elif msg in ("/menu", "/"):
                                subprocess.run(["clear"])
                                print(MENU_CLIENTE)
                                input("\nENTER para continuar.")
                                subprocess.run(["clear"])
                                print("Conectado com sucesso!")
                            else:
                                s.send(msg.encode())
                                break
            except KeyboardInterrupt:
                subprocess.run(["clear"])
                s.send("$exit".encode())
                s.close()
                print("Conexão encerrada!") 
                exit()
        except ConnectionRefusedError:
            print("Esperando servidor..")
            time.sleep(2)
        except OSError:
            break


#Ativador
try:
    if sys.argv[1] == "-s":
        if "--nolog" in sys.argv:
            Servidor_semlogs()
        else:
            Servidor_log()

    elif sys.argv[1] == "-c":
        Cliente()

    elif sys.argv[1] in ("-h", "--help"):
        print(help)

except IndexError:
    print("Consultar: python3 chat.py --help")




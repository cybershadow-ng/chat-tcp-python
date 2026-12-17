import socket
import subprocess
import sys
import os
import time
import getpass

help = """USO:
  chat.py -s porta [--nolog] [-p]
  chat.py -c ip porta
  chat.py -h

Chat TCP entre dois terminais, em turnos
(um fala, o outro responde).

MODOS:
  -s porta          inicia o servidor e aguarda conexão
  -c ip porta       conecta ao servidor informado

OPÇÕES:
  --nolog           desativa o histórico da conversa
  -p, --password    ativa a proteção por senha
  -h, --help        exibe esta ajuda e sai

COMANDOS DO SERVIDOR:
  /hist, /history   exibe o histórico da conversa
  /filtro, /filter  pesquisa mensagens no histórico
  /apagar, /erase   apaga o histórico salvo
  /clear            limpa a tela
  /menu             exibe os comandos disponíveis
  /sair, /exit      encerra a conexão

COMANDOS DO CLIENTE:
  /clear            limpa a tela
  /menu             exibe os comandos disponíveis
  /sair, /exit      encerra a conexão

EXEMPLOS:
  python3 chat.py -s 4444
  python3 chat.py -s 4444 --nolog
  python3 chat.py -s 4444 -p
  python3 chat.py -s 4444 --password
  python3 chat.py -c 192.168.0.10 4444

NOTAS:
  - Portas válidas: 1 a 65535.
  - Portas abaixo de 1024 podem exigir root.
  - Com --nolog, o histórico fica desativado.
  - /hist, /filtro e /apagar não funcionam com --nolog.
  - A senha é definida pelo servidor.
  - Após 3 tentativas incorretas, o acesso é encerrado.
  - O histórico fica salvo em chat.log.
  - Os comandos de histórico estão disponíveis apenas no servidor.
"""


MENU_LOG = """
┌────────────── COMANDOS ──────────────┐

  /hist       Histórico da conversa
  /filtro     Pesquisar mensagens
  /apagar     Apagar histórico
  /clear      Limpar tela
  /menu       Mostrar comandos
  /sair       Encerrar conexão

└─────────────────────────────────────┘
"""

MENU_SEMLOG = """
┌────────────── COMANDOS ──────────────┐

  /clear      Limpar tela
  /menu       Mostrar comandos
  /sair       Encerrar conexão

───────────────────────────────────────
  Histórico desativado (--nolog).
└─────────────────────────────────────┘
"""

MENU_CLIENTE = """
┌────────────── COMANDOS ──────────────┐

  /clear      Limpar tela
  /menu       Mostrar comandos
  /sair       Encerrar conexão

└─────────────────────────────────────┘
"""


# Servidor com log
def Servidor_log():
    def password_server():
        cont = 0
        try:
            subprocess.run(["clear"])
            print("┌────────────────────────┐")
            print("│   🔐 SERVIDOR SEGURO   │")
            print("└────────────────────────┘")
            senha = getpass.getpass("\n[🔑] Defina a senha: ", echo_char="*")
            while True:
                try:
                    con.send("$password".encode())
                except ConnectionError:
                    subprocess.run(["clear"])
                    print("[✓] Conexão encerrada.")
                    s.close()
                    break

                try:
                    dados = con.recv(1024).decode()
                    if dados == senha:
                        con_servidorlog()
                        break
                    elif cont >= 3:
                        subprocess.run(["clear"])
                        con.send("$passwor_tent".encode())
                        con.recv(1024)
                        s.close()
                        exit()
                    else:
                        cont += 1
                except ConnectionResetError:
                    subprocess.run("clear")
                    s.close()
                    print("[✓] Conexão encerrada.")
                    break
        except KeyboardInterrupt:
            subprocess.run(["clear"])
            con.send("$exit".encode())
            con.recv(1024)
            s.close()
        except ConnectionResetError:
            subprocess.run(["clear"])
            con.send("$passwor_tent".encode())
            con.recv(1024)
            s.close()
            try_connect()

    def try_connect():
        while True:
            try:
                subprocess.run(["clear"])
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                ip = "0.0.0.0"
                port = int(sys.argv[2])

                s.bind((ip, port))
                s.listen(1)
                print("[+] Aguardando conexão...")

                try:
                    con, client = s.accept()
                    return s, con, client

                except KeyboardInterrupt:
                    subprocess.run(["clear"])
                    exit()

            except OSError:
                subprocess.run(["clear"])
                print("[~] Nova tentativa em breve...")
                s.close()
                time.sleep(2)
            except KeyboardInterrupt:
                subprocess.run(["clear"])
                exit()

    def con_servidorlog():
        try:
            subprocess.run(["clear"])
            print(f"● Conectado com {client[0]}\n")

            try:
                while True:
                    msg = input("Você > ")
                    if msg in ("/history", "/hist"):
                        history()
                        print(f"● Conectado com {client[0]}\n")

                    elif msg in ("/erase", "/eraser", "/apagar"):
                        remove_history()

                    elif msg in ("/exit", "/sair"):
                        con.send(msg.encode())
                        subprocess.run(["clear"])
                        print("[✓] Conexão encerrada.")
                        con.recv(1024)
                        s.close()
                        exit()
                    elif msg == "/clear":
                        subprocess.run(["clear"])
                        print(f"● Conectado com {client[0]}\n")
                        continue
                    elif msg in ("/menu", "/"):
                        subprocess.run(["clear"])
                        print(MENU_LOG)
                        input("\nENTER para retornar..")
                        subprocess.run(["clear"])
                        print(f"● Conectado com {client[0]}\n")
                        continue

                    elif msg in ("/filtro", "/filter"):

                        while True:
                            if os.path.exists("chat.log"):

                                subprocess.run(["clear"])
                                buscar = input("Buscar: ").lower()

                                subprocess.run(["clear"])
                                print("┌─────────────────────────┐")
                                print(f"│{('Filtro: ' + buscar):^25}│")
                                print("└─────────────────────────┘")

                                cont = 0

                                try:
                                    with open("chat.log", "r") as f:
                                        leit = f.read().splitlines()
                                        for i in leit:
                                            if buscar in i.lower():
                                                cont += 1
                                                print(f"[{cont}] {i}")
                                except OSError as e:
                                    print(f"Erro: {e}")

                                if cont == 0:
                                    print("Nenhum registro localizado.")
                                input("\nENTER para retornar..")
                                subprocess.run(["clear"])
                                print(f"● Conectado com {client[0]}\n")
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

                        dados = con.recv(4096).decode()
                        if dados in ("/sair", "/exit", "$exit"):
                            subprocess.run(["clear"])
                            print("[✓] Conexão encerrada.")
                            s.close()
                            exit()
                        elif not dados:
                            s.close()
                            subprocess.run(["clear"])
                            print("[✓] Conexão encerrada.")
                            break
                        else:
                            print(f"↳ {client[0]}: {dados}\n")
                            save_log(msg, dados, client)
            except (KeyboardInterrupt, EOFError):
                con.send("$exit".encode())
                s.close()
                subprocess.run(["clear"])
                print("[✓] Conexão encerrada.")
                exit()
        except OSError:
            print("» A porta solicitada está ocupada.")
        except KeyboardInterrupt:
            subprocess.run(["clear"])

        return msg, dados

    def save_log(msg, dados, client):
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
                    print("-" * 30)
                    print(f"  Histórico:")
                    print("-" * 30)
                    print(" Nenhum resultado encontrado!\n")
                else:
                    print(dados)
                input("\nENTER para retornar..")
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
        print(f"● Conectado com {client[0]}\n")

    if "-p" in sys.argv or "--password" in sys.argv:
        s, con, client = try_connect()
        password_server()
    else:
        s, con, client = try_connect()
        msg, dados = con_servidorlog()


# Servidor sem logs
def Servidor_semlogs():
    def password_server():
        cont = 0
        try:
            subprocess.run(["clear"])
            print("┌────────────────────────┐")
            print("│   🔐 SERVIDOR SEGURO   │")
            print("└────────────────────────┘")
            senha = getpass.getpass("\n[🔑] Defina a senha: ", echo_char="*")
            while True:
                try:
                    con.send("$password".encode())
                except ConnectionError:
                    subprocess.run(["clear"])
                    print("[✓] Conexão encerrada.")
                    s.close()
                    break

                try:
                    dados = con.recv(1024).decode()
                except ConnectionResetError:
                    subprocess.run(["clear"])
                    print("[✓] Conexão encerrada.")
                    s.close()
                    break

                if not dados:
                    subprocess.run(["clear"])
                    print("[✓] Conexão encerrada.")
                    s.close()
                    break
                elif dados == senha:
                    con_servidorsemlog()
                    break
                else:
                    cont += 1
                    if cont >= 3:
                        subprocess.run(["clear"])
                        try:
                            con.send("$passwor_tent".encode())
                            con.recv(1024)
                        except OSError:
                            pass
                        s.close()
                        print("Acabaram as tentativas!")
                        break
        except KeyboardInterrupt:
            subprocess.run(["clear"])
            try:
                con.send("$exit".encode())
                con.recv(1024)
            except OSError:
                pass
            s.close()

    def try_connect():
        while True:
            try:
                subprocess.run(["clear"])
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                ip = "0.0.0.0"
                port = int(sys.argv[2])

                s.bind((ip, port))
                s.listen(1)
                print("[+] Aguardando conexão...")

                try:
                    con, client = s.accept()
                    return s, con, client

                except KeyboardInterrupt:
                    subprocess.run(["clear"])
                    exit()

            except OSError:
                subprocess.run(["clear"])
                print("[~] Nova tentativa em breve...")
                s.close()
                time.sleep(2)
            except KeyboardInterrupt:
                subprocess.run(["clear"])
                exit()

    def con_servidorsemlog():
        try:
            subprocess.run(["clear"])
            print(f"● Conectado com {client[0]}\n")

            try:
                while True:
                    msg = input("Você > ")
                    if msg in (
                        "/history",
                        "/hist",
                        "/erase",
                        "/eraser",
                        "/apagar",
                        "/filtro",
                        "/filter",
                    ):
                        subprocess.run(["clear"])
                        input("Opção não disponível..")
                        subprocess.run(["clear"])
                        print(f"● Conectado com {client[0]}\n")
                        continue

                    elif msg in ("/exit", "/sair"):
                        con.send(msg.encode())
                        subprocess.run(["clear"])
                        print("[✓] Conexão encerrada.")
                        con.recv(1024)
                        s.close()
                        exit()

                    elif msg == "/clear":
                        subprocess.run(["clear"])
                        print(f"● Conectado com {client[0]}\n")
                        continue

                    elif msg in ("/menu", "/"):
                        subprocess.run(["clear"])
                        print(MENU_SEMLOG)
                        input("\nENTER para retornar..")
                        subprocess.run(["clear"])
                        print(f"● Conectado com {client[0]}\n")
                        continue

                    elif not msg:
                        print("\033[A\r\033[2K", end="", flush=True)
                        continue

                    else:
                        con.send(msg.encode())

                        dados = con.recv(4096).decode()
                        if dados in ("/sair", "/exit", "$exit"):
                            subprocess.run(["clear"])
                            print("[✓] Conexão encerrada.")
                            s.close()
                            exit()
                        elif not dados:
                            s.close()
                            subprocess.run(["clear"])
                            print("[✓] Conexão encerrada.")
                            break
                        else:
                            print(f"↳ {client[0]}: {dados}\n")

            except (KeyboardInterrupt, EOFError):
                con.send("$exit".encode())
                s.close()
                subprocess.run(["clear"])
                print("[✓] Conexão encerrada.")
                exit()
        except OSError:
            print("» A porta solicitada está ocupada.")
        except KeyboardInterrupt:
            subprocess.run(["clear"])

    try:
        s, con, client = try_connect()
        if "-p" in sys.argv or "--password" in sys.argv:
            password_server()
        else:
            con_servidorsemlog()
    except OSError:
        print("» A porta solicitada está ocupada.")
    except KeyboardInterrupt:
        subprocess.run(["clear"])


# Cliente
def Cliente():
    ip = sys.argv[2]
    port = int(sys.argv[3])

    subprocess.run(["clear"])

    try:
        while True:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            try:
                s.connect((ip, port))
                break
            except ConnectionRefusedError:
                s.close()
                subprocess.run(["clear"])
                print("[*] Conectando ao servidor...")
                time.sleep(2)
    except KeyboardInterrupt:
        s.close()
        subprocess.run(["clear"])
        return
    except OSError as e:
        s.close()
        print(f"Erro ao conectar: {e}")
        return

    subprocess.run(["clear"])
    print("● Conectado")
    dados = ""
    try:
        while True:
            dados = s.recv(4096).decode()
            if not dados or dados in ("/sair", "/exit", "$exit"):
                break
            elif dados == "$password":
                subprocess.run(["clear"])
                msg = getpass.getpass("🔒 Informe a senha: ", echo_char="*")
                s.send(msg.encode())
                subprocess.run(["clear"])
                print("● Conectado")
                continue
            elif dados == "$passwor_tent":
                s.close()
                break
            else:
                print(f"\n[SERVER] {dados}")

            while True:
                msg = input("Você > ")
                if not msg:
                    print("\033[A\r\033[2K", end="", flush=True)
                    continue
                elif msg in ("/exit", "/sair"):
                    s.send(msg.encode())
                    s.close()
                    subprocess.run(["clear"])
                    print("[✓] Conexão encerrada.")
                    return
                elif msg == "/clear":
                    subprocess.run(["clear"])
                    print("● Conectado")
                elif msg in ("/menu", "/"):
                    subprocess.run(["clear"])
                    print(MENU_CLIENTE)
                    input("\nENTER para retornar..")
                    subprocess.run(["clear"])
                    print("● Conectado")
                else:
                    s.send(msg.encode())
                    break
    except (KeyboardInterrupt, EOFError):
        s.send("$exit".encode())
    except OSError as e:
        print(f"Erro na conexão: {e}")

    if dados == "$passwor_tent":
        subprocess.run(["clear"])
        print("Suas tentativas acabaram.")
    else:
        subprocess.run(["clear"])
        s.close()
        print("[✓] Conexão encerrada.")


# Ativador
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
    print("Uso:")
    print("  Servidor: python3 chat.py -s [porta] [--nolog] [-p]")
    print("  Cliente:   python3 chat.py -c [ip] [porta]")
    print("  Ajuda:     python3 chat.py --help")

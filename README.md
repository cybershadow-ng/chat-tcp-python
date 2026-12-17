# Python TCP Chat

Um sistema de chat via TCP desenvolvido em Python, que permite a comunicação entre dois terminais através de uma conexão de rede.

## 🚀 Funcionalidades

- Comunicação entre dois computadores pela rede.
- Modo servidor (`-s`) e cliente (`-c`).
- Comunicação em turnos: um usuário envia uma mensagem e o outro responde.
- Salvamento automático do histórico em `chat.log`.
- Opção de desativar o registro das conversas (`--nolog`).
- Proteção por senha opcional (`-p` / `--password`).
- Consulta do histórico de mensagens.
- Pesquisa de mensagens salvas.
- Exclusão do histórico.
- Comandos para limpar a tela e encerrar a conexão.

## 📋 Requisitos

- Python 3.x
- Conexão de rede entre os dispositivos.
- Terminal com suporte aos comandos básicos de limpeza de tela.

Não é necessário instalar bibliotecas externas: o projeto utiliza módulos nativos do Python.

## 📥 Instalação

Clone o repositório:

```
git clone https://github.com/cybershadow-ng/chat-tcp-python
```

Entre na pasta:

```
cd chat-tcp-python
```

## 💻 Como utilizar

### 1. Iniciar o servidor

```
python3 chat.py -s 4444
```

O servidor ficará aguardando uma conexão.

### 2. Conectar como cliente

Em outro terminal ou computador:

```
python3 chat.py -c IP_DO_SERVIDOR 4444
```

Substitua `IP_DO_SERVIDOR` pelo endereço IP do computador que está executando o servidor.

### 3. Iniciar sem salvar o histórico

```
python3 chat.py -s 4444 --nolog
```

Nesse modo, as mensagens não são registradas no arquivo `chat.log`.

### 4. Iniciar com proteção por senha

```
python3 chat.py -s 4444 -p
```

O servidor pede para definir uma senha antes de aceitar a conexão. O cliente precisa informá-la corretamente para entrar no chat. Após **3 tentativas incorretas**, a conexão é encerrada automaticamente.

A opção pode ser combinada com `--nolog`:

```
python3 chat.py -s 4444 --nolog -p
```

## ⌨️ Comandos disponíveis

**Servidor**

| Comando | Função |
|---|---|
| `/hist` | Exibe o histórico |
| `/filtro` | Pesquisa mensagens no histórico |
| `/apagar` | Apaga o histórico |
| `/clear` | Limpa a tela |
| `/menu` | Exibe os comandos disponíveis |
| `/sair` | Encerra a conexão |

**Cliente**

| Comando | Função |
|---|---|
| `/clear` | Limpa a tela |
| `/menu` | Exibe os comandos disponíveis |
| `/sair` | Encerra a conexão |

Os comandos de histórico (`/hist`, `/filtro`, `/apagar`) ficam indisponíveis quando o servidor é iniciado com `--nolog`.

## 📁 Arquivos

- `chat.py` — Código principal do projeto.
- `chat.log` — Arquivo criado automaticamente para armazenar o histórico das conversas (quando o log está ativo).

## ⚙️ Funcionamento

O projeto utiliza a biblioteca `socket` do Python para estabelecer uma conexão TCP entre servidor e cliente.

O servidor aguarda a conexão, recebe e envia mensagens. O cliente se conecta ao endereço IP e à porta informados.

A comunicação acontece em turnos, permitindo que os usuários conversem diretamente pelo terminal.

Quando a proteção por senha está ativa, o servidor exige a senha antes de liberar o chat, encerrando a conexão após 3 tentativas incorretas.

## ⚠️ Observações

- A porta utilizada deve estar disponível.
- Portas abaixo de 1024 geralmente exigem permissões especiais no Linux.
- O firewall pode precisar permitir a conexão.
- O projeto aceita uma conexão de cliente por servidor.
- O sistema não implementa criptografia do tráfego: tanto as mensagens quanto a senha (quando usada) trafegam em texto puro na rede.

## 👨‍💻 Autor

Desenvolvido por **Aiyran Libanori**.

Projeto desenvolvido em Python com foco em comunicação TCP, redes e programação de sockets.

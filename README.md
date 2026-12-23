<div align="center">

# 💬 Python TCP Chat

**Converse entre dois computadores direto pelo terminal.**

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/interface-CLI-black)

[Instalação](#-instalação) • [Uso](#-uso) • [Comandos](#%EF%B8%8F-comandos) • [Como funciona](#%EF%B8%8F-como-funciona) • [Roadmap](#-roadmap)

</div>

> [!WARNING]
> As mensagens e a senha trafegam **sem criptografia**. Não envie dados sensíveis.

## ✨ Funcionalidades

- 🖥️ Modos servidor (`-s`) e cliente (`-c`)
- 🔐 Proteção por senha opcional (`-p`)
- 📝 Histórico salvo no servidor em `chat.log`
- 🔎 Consulta, filtro e exclusão do histórico
- 🙈 Modo sem registro (`--nolog`)

## 📦 Instalação

🐧 **Feito para Linux** (usa o comando `clear`).

```bash
git clone https://github.com/cybershadow-ng/chat-tcp-python.git
cd chat-tcp-python
```

Não há bibliotecas externas para instalar. A opção de senha exige **Python 3.14 ou superior**.

## 🚀 Uso

**1. Inicie o servidor:**

```bash
python3 chat.py -s 4444
```

**2. Conecte o cliente, em outro terminal ou computador:**

```bash
python3 chat.py -c IP_DO_SERVIDOR 4444
```

| Cenário | Comando do servidor |
|---|---|
| Padrão, com histórico | `python3 chat.py -s 4444` |
| Sem histórico | `python3 chat.py -s 4444 --nolog` |
| Com senha | `python3 chat.py -s 4444 -p` |
| Ajuda | `python3 chat.py -h` |

Exemplo na tela do servidor (valores ilustrativos):

```text
● Conectado com 192.168.0.20

Você > oi
↳ 192.168.0.20: olá!
```

## ⌨️ Comandos

| Comando | Função | Disponível em |
|---|---|---|
| `/hist` | Exibe o histórico | Servidor |
| `/filtro` | Pesquisa no histórico | Servidor |
| `/apagar` | Apaga o histórico | Servidor |
| `/clear` | Limpa a tela | Servidor e cliente |
| `/menu` | Mostra os comandos | Servidor e cliente |
| `/sair` | Encerra a conexão | Servidor e cliente |

Com `--nolog`, os comandos de histórico ficam indisponíveis.

## ⚙️ Como funciona

1. O servidor abre um socket TCP na porta escolhida e aguarda.
2. O cliente se conecta, tentando novamente se o servidor ainda não estiver no ar.
3. Se houver senha, ela é pedida ao cliente.
4. A conversa acontece em turnos: o servidor fala primeiro e o cliente responde.

## ⚠️ Limitações

- Apenas um cliente por servidor.
- Não é possível enviar duas mensagens seguidas.
- Sem criptografia.

## 🗺 Roadmap

- [ ] Envio e recebimento simultâneos com `threading`
- [ ] Criptografia com TLS
- [ ] Suporte a vários clientes

## 🤝 Contribuindo

Sugestões e correções são bem-vindas. Abra uma *issue* ou envie um *pull request*.

## 👨‍💻 Autor

Desenvolvido por **Aiyran Libanori**.

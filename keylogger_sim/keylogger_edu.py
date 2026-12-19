"""
keylogger_edu.py
----------------
Demonstracao DIDATICA de captura de teclas, com CONSENTIMENTO e AVISO VISIVEL.

PRINCIPIOS DE SEGURANCA DESTA DEMONSTRACAO (o oposto de um spyware):
  1. CONSENTIMENTO: so inicia depois que voce digita "SIM" confirmando.
  2. TRANSPARENCIA: exibe um banner enorme avisando que a captura esta ATIVA
     e mostra na tela, em tempo real, que esta gravando. Nada e oculto.
  3. LOCAL: grava apenas em um arquivo .txt nesta mesma pasta. NAO envia por
     e-mail, NAO faz conexao de rede, NAO exfiltra nada.
  4. SEM FURTIVIDADE: nao se esconde, nao cria persistencia, nao disfarca processo.
  5. CONTROLE: voce para quando quiser pressionando a tecla ESC.

Use APENAS na sua propria maquina, com seu proprio consentimento, para fins de
estudo. Capturar teclas de outra pessoa sem autorizacao e crime.

Dependencia:
    pip install pynput

Uso:
    python keylogger_edu.py
"""

from datetime import datetime
from pathlib import Path

try:
    from pynput import keyboard
except ImportError:
    print("[!] Falta a biblioteca 'pynput'. Instale com:  pip install pynput")
    raise SystemExit(1)

ARQUIVO_LOG = Path(__file__).parent / "captura_demo.txt"

BANNER = r"""
################################################################
#                                                              #
#        CAPTURA DE TECLAS ATIVA  ---  SIMULACAO EDUCACIONAL    #
#                                                              #
#   Tudo o que voce digitar sera gravado em texto nesta        #
#   pasta (captura_demo.txt). Nada e enviado para fora.        #
#                                                              #
#   >> Pressione ESC para ENCERRAR a captura. <<               #
#                                                              #
################################################################
"""


def pedir_consentimento():
    print("=" * 60)
    print(" DEMONSTRACAO DE KEYLOGGER (educacional, com consentimento)")
    print("=" * 60)
    print("""
Este programa vai registrar as teclas que VOCE digitar, nesta maquina,
em um arquivo de texto local, para fins de estudo. Ele exibe um aviso
constante e NAO envia nada pela rede.

Ao continuar, voce confirma que:
  - esta rodando na sua propria maquina;
  - consente com a captura das SUAS teclas;
  - entende que capturar teclas de terceiros sem autorizacao e ilegal.
""")
    resposta = input('Digite "SIM" (em maiusculas) para iniciar, ou Enter para cancelar: ')
    return resposta.strip() == "SIM"


def registrar(texto):
    with ARQUIVO_LOG.open("a", encoding="utf-8") as f:
        f.write(texto)


def ao_pressionar(tecla):
    try:
        # tecla comum (letra, numero, simbolo)
        caractere = tecla.char
        registrar(caractere)
        # TRANSPARENCIA: mostra na tela que esta gravando (nada e oculto)
        print(f"[gravando] tecla: {caractere!r}")
    except AttributeError:
        # teclas especiais (espaco, enter, shift, etc.)
        especial = f"[{tecla}]"
        registrar(especial + (" " if tecla == keyboard.Key.space else ""))
        if tecla == keyboard.Key.enter:
            registrar("\n")
        print(f"[gravando] tecla especial: {tecla}")


def ao_soltar(tecla):
    if tecla == keyboard.Key.esc:
        print("\n[+] ESC pressionado. Encerrando a captura...")
        return False  # para o listener


def main():
    if not pedir_consentimento():
        print("\n[cancelado] Nada foi capturado.")
        return

    cabecalho = (
        f"\n===== Sessao de captura (SIMULACAO) iniciada em "
        f"{datetime.now().strftime('%d/%m/%Y %H:%M:%S')} =====\n"
    )
    registrar(cabecalho)

    print(BANNER)
    print(f"[i] Gravando em: {ARQUIVO_LOG.resolve()}\n")

    with keyboard.Listener(on_press=ao_pressionar, on_release=ao_soltar) as listener:
        listener.join()

    registrar(f"\n===== Sessao encerrada em {datetime.now().strftime('%H:%M:%S')} =====\n")
    print(f"\n[OK] Captura encerrada. Log salvo em: {ARQUIVO_LOG.resolve()}")
    print("[i] Abra o arquivo para ver o que foi registrado.")


if __name__ == "__main__":
    main()

"""
ransomware_sim.py
-----------------
Demonstracao DIDATICA e INOFENSIVA do EFEITO de um ransomware.

IMPORTANTE - leia antes de rodar:
  Este script NAO criptografa nada. Ele apenas ILUSTRA, de forma visual e
  totalmente reversivel, o que a vitima veria num ataque:
    - os arquivos "somem" (na verdade, sao renomeados com a extensao .locked_sim)
    - aparece uma nota de resgate marcada como SIMULACAO

  Nao ha criptografia real porque o objetivo e ENTENDER o fluxo, nao produzir
  uma ferramenta de ataque. A recuperacao e trivial (basta renomear de volta),
  justamente o oposto de um ransomware real.

  Tudo acontece SOMENTE dentro da pasta ./sandbox criada por setup_sandbox.py.

Uso:
    python setup_sandbox.py      # cria os arquivos de teste
    python ransomware_sim.py     # simula o "travamento"
    python decrypt.py            # reverte (destrava)
"""

from pathlib import Path
from datetime import datetime

SANDBOX = Path(__file__).parent / "sandbox"
EXTENSAO_SIM = ".locked_sim"
NOME_NOTA = "LEIA-ME_RESGATE_SIMULADO.txt"

NOTA_RESGATE = f"""
============================================================
   !!! ISTO E UMA SIMULACAO EDUCACIONAL - NAO E REAL !!!
============================================================

[ Em um ataque REAL, aqui estaria uma mensagem como esta: ]

Seus arquivos foram criptografados!
Para recupera-los, envie X em criptomoeda para o endereco ...
Voce tem 72 horas antes que a chave seja destruida.

------------------------------------------------------------
[ REALIDADE DESTA DEMONSTRACAO: ]

Nenhum arquivo foi criptografado. Eles apenas foram renomeados
com a extensao "{EXTENSAO_SIM}" dentro da pasta sandbox.
Rode  python decrypt.py  para reverter tudo em segundos.

Gerado em: {{data}}
============================================================
"""


def checar_sandbox():
    if not SANDBOX.exists():
        print("[!] Pasta sandbox nao encontrada.")
        print("    Rode primeiro: python setup_sandbox.py")
        return False
    return True


def simular_travamento():
    print("=" * 60)
    print(" SIMULACAO DE RANSOMWARE (inofensiva)")
    print("=" * 60)

    alvos = [
        p for p in SANDBOX.iterdir()
        if p.is_file()
        and p.suffix != EXTENSAO_SIM
        and p.name != NOME_NOTA
    ]

    if not alvos:
        print("[i] Nenhum arquivo para 'travar'. Talvez ja esteja simulado,")
        print("    ou a sandbox esta vazia. Rode setup_sandbox.py.")
        return

    print(f"[+] Alvos encontrados na sandbox: {len(alvos)}\n")
    for arquivo in alvos:
        # Acrescenta o sufixo ao nome completo (ex: relatorio.txt -> relatorio.txt.locked_sim)
        novo_nome = arquivo.parent / (arquivo.name + EXTENSAO_SIM)
        arquivo.rename(novo_nome)
        print(f"    [TRAVADO-SIM] {arquivo.name}  ->  {novo_nome.name}")

    # Deixa a nota de resgate na pasta (como um ransomware real faria).
    nota = SANDBOX / NOME_NOTA
    nota.write_text(
        NOTA_RESGATE.format(data=datetime.now().strftime("%d/%m/%Y %H:%M:%S")),
        encoding="utf-8",
    )
    print(f"\n[+] Nota de resgate (simulada) criada: {nota.name}")
    print("\n[i] Para reverter: python decrypt.py")


if __name__ == "__main__":
    if checar_sandbox():
        simular_travamento()

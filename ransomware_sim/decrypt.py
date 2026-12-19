"""
decrypt.py
----------
Reverte a demonstracao feita por ransomware_sim.py.

Como a "simulacao" apenas renomeou os arquivos (nao houve criptografia),
destravar significa remover a extensao .locked_sim e apagar a nota de resgate.

Isto representa, de forma didatica, o papel da CHAVE DE DESCRIPTOGRAFIA:
num ataque real, so quem tem a chave consegue reverter. Aqui, a "chave" e
publica de proposito, para garantir que a demonstracao seja sempre reversivel.

Uso:
    python decrypt.py
"""

from pathlib import Path

SANDBOX = Path(__file__).parent / "sandbox"
EXTENSAO_SIM = ".locked_sim"
NOME_NOTA = "LEIA-ME_RESGATE_SIMULADO.txt"


def destravar():
    print("=" * 60)
    print(" REVERTENDO A SIMULACAO (destravando arquivos)")
    print("=" * 60)

    if not SANDBOX.exists():
        print("[!] Pasta sandbox nao encontrada. Nada a fazer.")
        return

    travados = list(SANDBOX.glob(f"*{EXTENSAO_SIM}"))

    if not travados:
        print("[i] Nenhum arquivo travado encontrado. Tudo ja esta normal.")
    else:
        print(f"[+] Arquivos a destravar: {len(travados)}\n")
        for arquivo in travados:
            # remove apenas o sufixo .locked_sim do fim do nome, voltando ao original
            nome_sem_sufixo = arquivo.name[: -len(EXTENSAO_SIM)]
            nome_original = arquivo.parent / nome_sem_sufixo
            arquivo.rename(nome_original)
            print(f"    [OK] {arquivo.name}  ->  {nome_original.name}")

    # Remove a nota de resgate simulada, se existir.
    nota = SANDBOX / NOME_NOTA
    if nota.exists():
        nota.unlink()
        print(f"\n[+] Nota de resgate removida: {nota.name}")

    print("\n[OK] Simulacao revertida. Arquivos recuperados.")


if __name__ == "__main__":
    destravar()

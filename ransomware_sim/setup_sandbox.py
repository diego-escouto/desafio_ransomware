"""
setup_sandbox.py
-----------------
Cria um ambiente de testes isolado (sandbox) com arquivos "alvo" fictícios
para a simulação de ransomware.

CONTEXTO: exercício educacional de cibersegurança. Este script NÃO toca em
nenhum arquivo real do sistema. Ele apenas cria uma pasta própria e enche
com arquivos de mentira, que serão os alvos da demonstração.
"""

from pathlib import Path

# Pasta sandbox: tudo acontece SOMENTE aqui dentro.
SANDBOX = Path(__file__).parent / "sandbox"

# Arquivos de teste que vamos gerar (conteudo ficticio).
ARQUIVOS_TESTE = {
    "relatorio_financeiro.txt": "Receita Q1: R$ 120.000\nDespesas: R$ 80.000\nLucro: R$ 40.000\n",
    "clientes.csv": "nome,email,cidade\nAna,ana@exemplo.com,Recife\nBruno,bruno@exemplo.com,Olinda\n",
    "senhas_antigas.txt": "wifi_casa: 12345678\nemail: senha_fake_123\n(ARQUIVO FICTICIO - dados inventados)\n",
    "notas_projeto.md": "# Projeto X\n- Reuniao segunda\n- Entregar modulo ate sexta\n",
    "foto_evento.txt": "[placeholder de imagem - arquivo de texto fingindo ser uma foto]\n",
}


def criar_sandbox():
    SANDBOX.mkdir(exist_ok=True)
    print(f"[+] Sandbox criada em: {SANDBOX.resolve()}")

    for nome, conteudo in ARQUIVOS_TESTE.items():
        caminho = SANDBOX / nome
        caminho.write_text(conteudo, encoding="utf-8")
        print(f"    - arquivo de teste criado: {nome}")

    print("\n[OK] Ambiente de teste pronto.")
    print("Agora voce pode rodar: python ransomware_sim.py")


if __name__ == "__main__":
    criar_sandbox()

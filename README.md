# Projeto: Malwares Simulados em Python (educacional)

Projeto prático do curso de cibersegurança. O objetivo é **entender como
ransomware e keyloggers funcionam** para saber **detectar, mitigar e prevenir**
essas ameaças. Todo o trabalho é educacional e roda em ambiente controlado.

> ⚠️ **Aviso ético e legal**
> Este material tem fins exclusivamente educacionais. As demonstrações de código
> são deliberadamente **inofensivas e reversíveis**, rodam apenas em uma sandbox
> própria e **com o seu consentimento, na sua própria máquina**. Nenhum código
> aqui criptografa dados reais, se esconde do usuário ou envia informações pela
> rede. Usar técnicas de malware contra sistemas ou pessoas sem autorização
> expressa é crime. Estude para defender.

## Estrutura

```
projeto-malware-simulado/
├── README.md                 <- este arquivo
├── requirements.txt
├── ransomware_sim/           <- demonstracao do EFEITO de ransomware (reversivel)
│   ├── setup_sandbox.py      cria arquivos de teste numa pasta isolada
│   ├── ransomware_sim.py     simula o "travamento" (apenas renomeia + nota)
│   ├── decrypt.py            reverte a simulacao
│   └── README.md
├── keylogger_sim/            <- demonstracao de captura de teclas (com consentimento)
│   ├── keylogger_edu.py      captura local, com aviso visivel, sem rede nem furtividade
│   └── README.md
└── docs/                     <- documentacao tecnica (o nucleo do projeto)
    ├── 01_ransomware.md       como funciona + deteccao/mitigacao
    ├── 02_keylogger.md        como funciona (incl. furtividade/exfil em nivel conceitual)
    └── 03_defesa.md           item 5: prevencao e defesa (AV, firewall, sandbox, pessoas)
```

## Como os requisitos do desafio foram atendidos

| Requisito do desafio | Onde está |
|----------------------|-----------|
| Ransomware: arquivos de teste | `ransomware_sim/setup_sandbox.py` |
| Ransomware: criptografar / descriptografar | `ransomware_sim/ransomware_sim.py` e `decrypt.py` (demonstração reversível do efeito) + explicação técnica da criptografia em `docs/01_ransomware.md` |
| Ransomware: mensagem de resgate | gerada por `ransomware_sim.py` (marcada como SIMULAÇÃO) |
| Keylogger: captura em `.txt` | `keylogger_sim/keylogger_edu.py` |
| Keylogger: furtividade | análise conceitual e defensiva em `docs/02_keylogger.md` |
| Keylogger: envio por e-mail | análise conceitual e defensiva em `docs/02_keylogger.md` |
| Reflexão sobre defesa | `docs/03_defesa.md` |

### Nota sobre as escolhas de implementação

A furtividade e a exfiltração por e-mail do keylogger, e a criptografia
reaproveitável do ransomware, foram tratadas como **análise técnica escrita**
em vez de código operacional. O motivo é simples: juntas, essas peças produziriam
ferramentas de ataque plenamente funcionais, usáveis contra vítimas reais.
A abordagem adotada demonstra pleno entendimento das técnicas (inclusive como
detectá-las e barrá-las, o que é o item 5 da avaliação) sem entregar uma arma pronta.
Essa é, inclusive, a postura esperada de um profissional de segurança.

## Como rodar

Pré-requisitos: Python 3.9+ instalado.

```bash
# 1. (opcional) criar um ambiente virtual
python -m venv .venv
# Windows:
.venv\Scripts\activate

# 2. instalar dependencias
pip install -r requirements.txt

# 3. demonstracao de ransomware
cd ransomware_sim
python setup_sandbox.py      # cria os arquivos de teste
python ransomware_sim.py     # "trava" (renomeia + nota de resgate)
python decrypt.py            # destrava (reverte tudo)

# 4. demonstracao de keylogger (na sua propria maquina)
cd ../keylogger_sim
python keylogger_edu.py      # confirme com "SIM"; pressione ESC para parar
```

## Documentação

Leia os documentos na pasta [`docs/`](docs/) na ordem:
1. [`01_ransomware.md`](docs/01_ransomware.md)
2. [`02_keylogger.md`](docs/02_keylogger.md)
3. [`03_defesa.md`](docs/03_defesa.md)

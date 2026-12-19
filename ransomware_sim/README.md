# Módulo: Ransomware Simulado

Demonstração **didática e totalmente reversível** do *efeito* de um ransomware.
Não há criptografia real: os scripts apenas ilustram o que a vítima veria, dentro
de uma pasta sandbox isolada. A explicação técnica completa (inclusive como a
criptografia funciona de verdade e como detectar um ataque) está em
[`../docs/01_ransomware.md`](../docs/01_ransomware.md).

## Arquivos

- **`setup_sandbox.py`** cria a pasta `sandbox/` e a enche com arquivos de teste
  fictícios (os "alvos"). Nenhum arquivo real do sistema é tocado.
- **`ransomware_sim.py`** simula o "travamento": renomeia os arquivos da sandbox
  com a extensão `.locked_sim` e deixa uma nota de resgate marcada como SIMULAÇÃO.
- **`decrypt.py`** reverte tudo: remove a extensão e apaga a nota. Representa o
  papel da chave de descriptografia (aqui, pública de propósito, para ser sempre reversível).

## Como rodar

```bash
python setup_sandbox.py
python ransomware_sim.py
python decrypt.py
```

## Por que não há criptografia real

Um script que criptografa arquivos e gera nota de resgate funciona igual dentro
ou fora de uma sandbox. Para manter o projeto estritamente educacional, a
demonstração ilustra o **fluxo e o efeito visual** sem produzir uma ferramenta
reaproveitável como arma. O entendimento da criptografia em si está documentado
em [`../docs/01_ransomware.md`](../docs/01_ransomware.md).

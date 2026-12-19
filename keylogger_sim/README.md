# Módulo: Keylogger Simulado

Demonstração **didática** de captura de teclas, feita com **consentimento
explícito e aviso visível**. A explicação técnica completa (incluindo furtividade
e exfiltração por e-mail em nível conceitual, e como se defender) está em
[`../docs/02_keylogger.md`](../docs/02_keylogger.md).

## Arquivo

- **`keylogger_edu.py`** captura as teclas que *você* digitar e grava num arquivo
  `.txt` local (`captura_demo.txt`), nesta mesma pasta.

## Salvaguardas (o oposto de um spyware)

1. **Consentimento**: só inicia depois que você digita `SIM`.
2. **Transparência**: banner de aviso e feedback em tela mostrando que está gravando.
3. **Local**: grava só em arquivo local. Sem rede, sem e-mail, sem exfiltração.
4. **Sem furtividade**: não se esconde, não cria persistência, não disfarça processo.
5. **Controle**: encerra a qualquer momento com a tecla `ESC`.

## Como rodar

```bash
pip install pynput
python keylogger_edu.py
```

Confirme com `SIM`, digite algumas coisas e pressione `ESC` para parar. Depois
abra `captura_demo.txt` para ver o que foi registrado.

## Por que furtividade e e-mail não foram implementados

Captura de teclas + ocultação do usuário + envio automático por e-mail formam,
juntas, um spyware funcional, usável para espionar uma pessoa real sem o
conhecimento dela. Para manter o projeto educacional, essas duas capacidades são
tratadas como **análise escrita** em [`../docs/02_keylogger.md`](../docs/02_keylogger.md),
onde o foco é entender as técnicas e, principalmente, como detectá-las e bloqueá-las.

## Observação

Em alguns sistemas, a captura de teclado exige permissões (no Windows pode pedir
execução como administrador; no macOS, permissão de Acessibilidade). Isso é
esperado e, por si só, já é um mecanismo de defesa do sistema operacional.

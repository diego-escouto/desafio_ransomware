# Keylogger: como funciona e como se defender

> Documento educacional. Parte do projeto prático de cibersegurança.
> Objetivo: entender a mecânica da ameaça para saber detectar, mitigar e prevenir.

## 1. O que é um keylogger

Keylogger ("registrador de teclas") é um tipo de spyware que **captura tudo o que a
vítima digita**: senhas, mensagens, números de cartão, buscas. É uma ferramenta de
**vigilância e roubo de credenciais**.

Existem duas grandes categorias:

- **Keylogger de software**: um programa que intercepta as teclas pelo sistema operacional.
- **Keylogger de hardware**: um dispositivo físico (ex: um conector entre o teclado e o
  PC, ou um "USB" espião) que grava as teclas sem depender de software.

Este projeto trata dos keyloggers de software, que são os mais comuns.

## 2. Como a captura de teclas funciona (conceito)

Um keylogger de software precisa "ouvir" os eventos de teclado antes (ou junto) do
aplicativo que a pessoa está usando. As técnicas mais comuns:

- **Hooks de teclado**: o sistema operacional permite registrar funções que são
  chamadas a cada tecla pressionada (no Windows, por exemplo, via a API `SetWindowsHookEx`).
  Bibliotecas de automação em Python usam mecanismos parecidos.
- **Polling de estado das teclas**: o programa pergunta repetidamente ao sistema quais
  teclas estão pressionadas.
- **Captura em nível de driver**: mais profundo e furtivo, intercepta antes de chegar
  ao sistema. É mais difícil de detectar e de implementar.

O dado capturado é, no começo, apenas um fluxo de teclas. O malware costuma enriquecer
isso com: janela ativa no momento, data e hora, e às vezes capturas de tela.

## 3. Furtividade (como atacantes tentam se esconder)

Esta seção é **conceitual e defensiva**: o ponto é você reconhecer e combater essas
técnicas, não reproduzi-las. Um keylogger malicioso tenta passar despercebido assim:

| Técnica de ocultação | Como funciona | Por que o atacante usa |
|----------------------|---------------|------------------------|
| Nome de processo disfarçado | finge ser um processo legítimo (ex: "svchost") | não levantar suspeita no gerenciador de tarefas |
| Persistência | se registra para iniciar com o sistema (chave Run do registro, tarefa agendada, serviço) | sobreviver a reinícios |
| Execução sem janela | roda em segundo plano, sem interface | a vítima não percebe que está rodando |
| Ofuscação do arquivo | empacotamento/packing do binário | dificultar análise e detecção por assinatura |
| Armazenamento oculto | guarda os logs em pastas de sistema ou cifrados | esconder as evidências |

**Cada uma dessas técnicas tem uma contramedida**, listada na seção 5 e no documento
[`03_defesa.md`](03_defesa.md).

## 4. Exfiltração de dados (como os dados roubados saem)

Capturar teclas só é útil para o atacante se os dados chegarem até ele. Os canais de
exfiltração mais comuns:

- **E-mail (SMTP)**: o malware envia o arquivo de log para uma conta controlada pelo
  atacante. Simples, mas gera tráfego SMTP de saída detectável.
- **HTTP/HTTPS para um servidor C2** (command and control): envia os dados para um
  servidor do atacante, disfarçado de tráfego web normal.
- **DNS tunneling**: esconde os dados dentro de consultas DNS. Furtivo, porque DNS
  raramente é bloqueado.
- **Serviços de nuvem legítimos**: usa APIs de Telegram, Discord, Google Drive, etc.,
  para se misturar ao tráfego comum.

> **Perspectiva defensiva:** todo keylogger precisa, em algum momento, "ligar pra casa".
> Esse é um dos melhores pontos para detectar: **monitorar o tráfego de saída**.
> Uma máquina de escritório que de repente começa a enviar e-mails SMTP ou faz conexões
> periódicas a um endereço desconhecido é um forte indicador de comprometimento.

## 5. Detecção e mitigação

| Vetor | Como detectar / mitigar |
|-------|-------------------------|
| Hook de teclado suspeito | EDR que monitora chamadas como `SetWindowsHookEx` |
| Persistência | auditar chaves Run do registro, tarefas agendadas e serviços novos |
| Processo disfarçado | verificar assinatura digital e caminho real do executável |
| Exfiltração por e-mail/rede | firewall de saída, inspeção de tráfego, bloqueio de SMTP não autorizado |
| Captura de credenciais | uso de gerenciador de senhas (autofill reduz digitação), MFA |

A **autenticação multifator (MFA)** merece destaque: mesmo que a senha seja capturada,
o atacante não entra sem o segundo fator. É uma das defesas mais eficazes contra o
objetivo final de um keylogger.

## 6. Sobre a demonstração deste projeto

A pasta [`../keylogger_sim/`](../keylogger_sim/) contém uma demonstração **didática,
com consentimento e aviso visível**. Ela captura teclas em um arquivo `.txt` local
apenas enquanto exibe claramente que a captura está ativa, e **não implementa
furtividade nem exfiltração por e-mail ou rede**. Essas duas capacidades são tratadas
somente como análise escrita neste documento, porque juntas transformariam a
demonstração em spyware funcional. O objetivo aqui é entender e defender, não espionar.

# Reflexão sobre defesa: prevenção e proteção

> Documento educacional. Atende ao item 5 do desafio.
> Tema: medidas de prevenção e defesa contra malwares (antivírus, firewall,
> sandboxing, conscientização do usuário), mais boas práticas complementares.

## Introdução

Entender como ransomware e keyloggers funcionam só tem valor prático se virar
**capacidade de defesa**. Esta reflexão organiza as medidas em camadas, seguindo o
princípio de **defesa em profundidade**: nenhuma proteção isolada é suficiente, então
combinamos várias, de forma que a falha de uma seja coberta por outra.

## 1. Antivírus e EDR

**Antivírus tradicional** detecta ameaças comparando arquivos com um banco de
**assinaturas** conhecidas. É eficaz contra malware já catalogado, mas tem um ponto
cego: ameaças novas ou modificadas (que mudam a assinatura) podem passar.

**EDR (Endpoint Detection and Response)** é a evolução. Em vez de olhar só o arquivo,
ele monitora **comportamento**: um processo que começa a criptografar centenas de
arquivos, ou que registra um hook de teclado, dispara alerta independente de assinatura.

Boas práticas:
- Manter o antivírus/EDR sempre atualizado (assinaturas e motor).
- Ativar a proteção em tempo real, não só varreduras agendadas.
- Em ransomware, habilitar proteções específicas (ex: "acesso controlado a pastas" no
  Windows, que impede apps não autorizados de alterar pastas protegidas).

## 2. Firewall

O firewall controla o tráfego de rede que entra e sai da máquina ou da rede.

- **Firewall de entrada**: bloqueia conexões não solicitadas de fora. Reduz a superfície
  de ataque (ex: impedir acesso externo a RDP, um vetor clássico de ransomware).
- **Firewall de saída**: muitas vezes esquecido, mas crucial contra spyware. Um keylogger
  precisa enviar os dados para fora; um firewall de saída bem configurado pode **bloquear
  ou alertar** sobre conexões a destinos desconhecidos e sobre SMTP não autorizado.

Boas práticas:
- Negar por padrão, permitir por exceção (default deny).
- Segmentar a rede, para que um host comprometido não alcance tudo.
- Monitorar e registrar o tráfego de saída, não só o de entrada.

## 3. Sandboxing

Sandbox é um **ambiente isolado** onde código suspeito roda sem alcançar o sistema real.

- **Análise de malware**: abrir um anexo duvidoso numa sandbox revela o que ele faz
  (quais arquivos toca, com quem se conecta) sem risco para a máquina de produção.
- **Isolamento de aplicativos**: navegadores e leitores de PDF modernos rodam partes do
  conteúdo em sandbox, limitando o estrago de uma exploração.
- **Máquinas virtuais descartáveis**: testar algo arriscado numa VM que pode ser
  destruída depois. (Foi o princípio usado nas demonstrações deste projeto: tudo
  confinado a uma pasta sandbox dedicada.)

Boas práticas:
- Nunca executar anexos ou binários desconhecidos direto na máquina principal.
- Usar VMs isoladas e sem acesso a dados reais para experimentos.

## 4. Conscientização do usuário

A maioria dos ataques começa com uma ação humana: clicar num link, abrir um anexo,
digitar a senha num site falso. Por isso **o usuário é a primeira linha de defesa**,
e também o elo mais explorado.

Boas práticas de conscientização:
- **Reconhecer phishing**: desconfiar de urgência, remetentes estranhos, links que não
  batem com o texto, pedidos de credenciais.
- **Não executar anexos inesperados**, mesmo de contatos conhecidos (contas são invadidas).
- **Verificar antes de agir**: na dúvida, confirmar por outro canal.
- **Treinamento contínuo** e simulações de phishing dentro da organização.
- **Cultura de reportar**: facilitar que a pessoa avise a equipe de segurança sem medo.

## 5. Backup: a defesa definitiva contra ransomware

Se os dados estão criptografados pelo atacante mas você tem um backup limpo, o resgate
perde o poder. A regra de ouro é o **backup 3-2-1**:

- **3** cópias dos dados,
- em **2** tipos de mídia diferentes,
- com **1** cópia **offline / fora do local** (offsite).

A cópia offline é a chave: ransomware moderno procura e criptografa backups conectados.
Um backup desconectado (ou imutável) é o que garante a recuperação.

Boas práticas:
- **Testar a restauração** periodicamente. Backup que nunca foi testado pode não funcionar.
- Manter versões (para voltar a um ponto anterior à infecção).
- Proteger o backup com credenciais separadas e, de preferência, imutabilidade.

## 6. Medidas complementares

- **Atualização e correção (patching)**: fechar vulnerabilidades conhecidas antes que
  sejam exploradas.
- **Princípio do menor privilégio**: usuários e processos só com as permissões que
  realmente precisam. Limita o estrago de um comprometimento.
- **Autenticação multifator (MFA)**: neutraliza o objetivo de um keylogger, pois a senha
  sozinha não basta.
- **Gerenciador de senhas**: além de senhas fortes e únicas, o autofill reduz digitação
  manual, dificultando a captura por keylogger.
- **Monitoramento e logs centralizados (SIEM)**: visibilidade para detectar cedo.
- **Plano de resposta a incidentes**: saber o que fazer *antes* de acontecer reduz o impacto.

## Conclusão

Nenhuma ferramenta sozinha protege. A segurança eficaz vem da **combinação de camadas**:
tecnologia (antivírus/EDR, firewall, sandbox, backup), processo (patching, menor
privilégio, resposta a incidentes) e pessoas (conscientização). Entender como as
ameaças operam, como vimos nos documentos [`01_ransomware.md`](01_ransomware.md) e
[`02_keylogger.md`](02_keylogger.md), é o que permite posicionar cada camada no lugar certo.

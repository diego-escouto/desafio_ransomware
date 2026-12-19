# Ransomware: como funciona e como se defender

> Documento educacional. Parte do projeto prático de cibersegurança.
> Objetivo: entender a mecânica da ameaça para saber detectar, mitigar e prevenir.

## 1. O que é ransomware

Ransomware é uma categoria de malware que **sequestra o acesso aos dados** da vítima,
normalmente criptografando arquivos, e depois **exige um pagamento (resgate)** para
devolver o acesso. O nome vem de "ransom" (resgate) + "software".

Existem duas famílias principais:

- **Crypto ransomware**: criptografa os arquivos. Sem a chave, os dados ficam inacessíveis.
- **Locker ransomware**: bloqueia a tela ou o acesso ao sistema, sem necessariamente
  criptografar arquivo por arquivo.

O foco deste projeto é o crypto ransomware, que é o mais comum e mais destrutivo.

## 2. Ciclo de vida de um ataque

O comportamento típico segue estas fases:

```
1. Entrega (delivery)
   e-mail de phishing, anexo malicioso, link, RDP exposto, exploração de vulnerabilidade

2. Execução (execution)
   o código roda na maquina da vitima, muitas vezes com privilegios elevados

3. Reconhecimento (discovery)
   o malware mapeia arquivos de interesse: documentos, planilhas, bancos de dados,
   imagens, backups locais

4. Criptografia (encryption)
   cada arquivo alvo e cifrado; a extensao costuma ser trocada (ex: .locked, .crypt)

5. Nota de resgate (ransom note)
   um arquivo de texto ou imagem e deixado em cada pasta, com instrucoes de pagamento
   (geralmente em criptomoeda) e um prazo

6. Exfiltracao (double extortion)
   ataques modernos tambem ROUBAM os dados antes de criptografar, e ameacam vazar
   se o resgate nao for pago
```

## 3. A parte da criptografia (conceito)

O que torna o ransomware eficaz é o uso de **criptografia forte e corretamente
implementada**. O esquema mais comum é **híbrido**:

- Para cada arquivo, gera-se uma **chave simétrica** (ex: AES-256). Criptografia
  simétrica é rápida e serve bem para arquivos grandes.
- Essa chave simétrica é então criptografada com a **chave pública** do atacante
  (ex: RSA). Só o atacante tem a chave privada correspondente.

Resultado prático: mesmo tendo o arquivo cifrado na mão, a vítima não consegue
recuperar a chave simétrica sem a chave privada do criminoso. É por isso que
"quebrar na força bruta" não é viável contra uma implementação correta.

> **Observação defensiva importante:** famílias de ransomware mal implementadas no
> passado reutilizaram chaves fixas, usaram geradores de números aleatórios fracos
> ou guardaram a chave localmente. Nesses casos, pesquisadores conseguiram criar
> ferramentas gratuitas de descriptografia (ver projeto **No More Ransom**). É a
> prova de que a qualidade da implementação define se há ou não recuperação.

## 4. Sinais de detecção (como perceber que está acontecendo)

| Sinal | O que observar |
|-------|----------------|
| Atividade de disco anormal | leitura e escrita massiva de arquivos em pouco tempo |
| Mudança de extensões em massa | muitos arquivos virando `.locked`, `.crypt`, etc. |
| Entropia dos arquivos | arquivos cifrados têm entropia alta (parecem "aleatórios") |
| Exclusão de shadow copies | comandos como `vssadmin delete shadows` são bandeira vermelha |
| Processos desconhecidos | binário sem assinatura consumindo CPU e acessando muitos arquivos |
| Nota de resgate | aparecimento de arquivos tipo `LEIA-ME.txt` em várias pastas |

Ferramentas de **EDR** (Endpoint Detection and Response) monitoram justamente esses
padrões de comportamento, em vez de depender só de assinatura de arquivo.

## 5. Mitigação e recuperação

Se um ataque está em andamento ou já aconteceu:

1. **Isolar a máquina** da rede imediatamente (desconectar cabo/Wi-Fi) para conter a propagação.
2. **Não pagar o resgate** como primeira opção: não há garantia de recuperação e financia o crime.
3. **Identificar a família** do ransomware (sites como No More Ransom ajudam).
4. **Restaurar a partir de backup** limpo e offline.
5. **Preservar evidências** para análise forense e, se aplicável, registro de ocorrência.

## 6. Prevenção

A prevenção detalhada está no documento [`03_defesa.md`](03_defesa.md). Em resumo:
backups testados e offline, atualização de sistemas, princípio do menor privilégio,
filtragem de e-mail, EDR e treinamento de usuários.

## 7. Sobre a demonstração deste projeto

A pasta [`../ransomware_sim/`](../ransomware_sim/) contém uma demonstração **didática
e inofensiva**. Ela cria arquivos de teste próprios numa sandbox isolada e ilustra o
*efeito visual* de um ataque (renomeação e nota de resgate marcada como SIMULAÇÃO),
sem implementar criptografia reaproveitável como arma. O objetivo é entender o fluxo,
não produzir uma ferramenta funcional de ataque.

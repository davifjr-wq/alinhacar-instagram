# Instagram da Alinhacar — procedimento do post

Este repositório guarda as artes dos posts do Instagram da Alinhacar (@alinhacaralinhamento).
As imagens ficam públicas em `https://raw.githubusercontent.com/davifjr-wq/alinhacar-instagram/main/posts/<arquivo>` (.png ou .jpg)`,
e esse é o link que o Buffer usa.

## Sobre a oficina (use só isto, não invente)
- Alinhacar: alinhamento, geometria, balanceamento, pneus, rodas e conserto de pneu.
- **NÃO trabalha com suspensão.** Nunca cite suspensão, amortecedor, mola etc. como serviço.
- **Sem agendamento**: atendimento por ordem de chegada ("é só chegar").
- Rua Dr. Heitor Blum, 416 – Estreito, Florianópolis/SC. Telefone (48) 3248-2007. Seg a sex, 8h às 18h.
- Site: alinhacaralinhamento.com.br
- Não invente preços, promoções, descontos, prazos ou garantias.

## Passo a passo
1. Se já existir `posts/AAAA-MM-DD.json` e a imagem (`.png` ou `.jpg`) para a data da publicação, use essa arte pronta e pule para o passo 4. Se o `.json` tiver o campo `caption`, use exatamente essa legenda no passo 5.
   Senão, leia `historico.md` e escolha um tema que não tenha saído nas últimas 8 semanas.
   Use `temas.md` como ponto de partida e leve em conta a época do ano em Florianópolis (verão, férias, viagens de fim de ano, Carnaval, volta às aulas, chuvas de inverno etc.).
2. Crie `posts/AAAA-MM-DD.json` (data da publicação) no formato:
   ```json
   {"kicker":"Fique de olho","title":"Título curto e forte","items":["até 5 itens curtos"],"cta":"Sem agendamento: é só chegar!","gap":36}
   ```
   Em vez de `items`, pode usar `"paragraphs":["texto"]`. Título até ~45 caracteres; itens até ~40 caracteres cada.
3. Gere a arte: `python3 scripts/card.py posts/AAAA-MM-DD.json posts/AAAA-MM-DD.png`.
   Abra a imagem e confira se nada cortou, sobrepôs ou ficou fora da área. Ajuste e gere de novo se preciso.
4. Faça commit e push para `main` (a imagem precisa estar no GitHub antes do passo 5).
5. No Buffer (organização `6b137de9b7c8bbd58b21c40e`, canal Instagram `6b137f058541f09ecb4f0141`), crie o post:
   - `assets`: imagem com a URL raw acima e `altText` descrevendo a arte
   - `metadata.instagram`: `{"type":"post","shouldShareToFeed":true}`
   - `schedulingType`: `automatic`; `mode`: `customScheduled`; `dueAt` no fuso -03:00
   - Publicação direta (não é rascunho).
   - Legenda em português, tom próximo e direto, 3 a 6 linhas, 1 a 3 emojis no máximo, chamada final "Sem agendamento, é só chegar!", endereço, e **no máximo 5 hashtags** (o Instagram limita a 5; ex.: #alinhamento #balanceamento #pneus #florianopolis #alinhacar).
6. Acrescente uma linha em `historico.md` (data, tema, id do post no Buffer), faça commit e push.
7. Avise o dono com um resumo curto: tema, horário agendado e a legenda.

Datas especiais: `scripts/natal.py` gera uma arte de Natal mais elaborada (fundo com luzes, enfeites e título dourado), salva em .jpg (`python3 scripts/natal.py posts/X.json posts/X.jpg`; o .json tem kicker, title, title_size, lines, body_size; `"ornaments": false` tira os enfeites de Natal e `"icon": "volante"` ou `"roda"` desenha uma ilustração dourada no topo; `"rows": [["data","situação"], ...]` faz uma tabela de horários). Esse é o estilo preferido do dono (mais profissional) — use-o também nos posts semanais, com ornaments false e um ícone. Use como referência de acabamento para outras datas comemorativas.

Se algo falhar (Buffer desconectado, push recusado, imagem não aceita), não tente contornar: pare e avise o dono explicando o que aconteceu.

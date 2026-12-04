---
name: carrossel-conteudo-ia
description: >-
  Gera carrosséis de Instagram/LinkedIn sobre temas de IA a partir de PESQUISA (web search) — não a partir de um vídeo/texto que o usuário já forneceu. Cobre três formatos recorrentes de conteúdo do Diário da IA — NOVIDADE (um lançamento/acontecimento recente no universo de IA), PESQUISA TÉCNICA (um paper/achado técnico recente) e CASO DE USO (uma aplicação de IA numa área de negócio, com métrica/resultado concreto). Use esta skill sempre que o usuário pedir "carrossel de novidade de hoje", "carrossel sobre pesquisa técnica", "carrossel de caso de uso", ou pedir a rotina diária de 3 carrosséis de IA. Esta skill pesquisa o tema, estrutura o conteúdo em slides (capa, contexto, pontos numerados, CTA) e usa o motor de renderização da skill carrossel-movimento-ai (fundo branco, título verde, foto esmaecida de fundo) pra gerar os PNGs finais.
---

# Carrossel de Conteúdo IA (Diário da IA)

Skill "de conteúdo": pesquisa um tema de IA na web, estrutura em slides e renderiza um carrossel pronto pra Instagram/LinkedIn no padrão visual do Diário da IA. É complementar à skill **carrossel-movimento-ai** (que cuida só do visual/renderização) — esta skill cuida da parte de pesquisa e estruturação editorial.

## Os 3 formatos de conteúdo

### 1. Novidade
Um lançamento, anúncio ou acontecimento recente e relevante no universo de IA (novo modelo, aquisição, mudança regulatória, movimento de mercado).
- Pesquise notícias das últimas 24-48h. Priorize o que for mais consequente/comentado, não só o mais recente.
- Ângulo: "o que aconteceu" + "por que isso importa pra quem usa/decide sobre IA".

### 2. Pesquisa técnica
Um paper, benchmark ou achado técnico recente (interpretabilidade, nova arquitetura, novo método de treinamento, avaliação de segurança).
- Prefira papers/anúncios de laboratórios (Anthropic, OpenAI, DeepMind, Meta, academia) com repercussão em múltiplas fontes — sinal de que é um achado real, não só marketing.
- Ângulo: "o que foi descoberto" + "como testaram/validaram" + "por que importa" (evite jargão sem explicar).

### 3. Caso de uso
Uma aplicação concreta de IA numa área de negócio (jurídico, saúde, varejo, indústria, RH, financeiro etc.) com **métrica ou resultado numérico**.
- Um caso de uso sem número (sem "reduziu X%", "economizou R$Y", "caiu de A pra B") é fraco pra esse formato — pesquise até achar o dado concreto.
- Ângulo: "o problema" → "a solução aplicada" → "o resultado direto" → "o que ninguém esperava" (o insight que vai além do óbvio).

## Fluxo de trabalho

1. **Pesquise o tema.** Use `web_search` (várias queries se necessário — data específica, nome de empresa/produto, "resultado", "métrica"). Para novidade e pesquisa técnica, busque a data atual e o dia anterior. Para caso de uso, busque até achar um número concreto — não generalize com "estudos mostram que IA economiza tempo" sem uma fonte específica.
   - Se depois de pesquisar o melhor que se achou for uma fonte fraca (blog não-primário, dado sem atribuição clara), gere o carrossel mesmo assim mas **avise o usuário no final** que a fonte não é primária e vale conferir antes de publicar.
   - Não invente números, nomes ou citações. Se um dado for incerto, use linguagem que reflita isso ("segundo reportagens", "estimativa de X") em vez de apresentar como fato definitivo.

2. **Estruture em slides**, seguindo o formato de 7-8 slides (ver `references/exemplos/` para os três exemplos completos já testados: `novidade.json`, `pesquisa_tecnica.json`, `caso_de_uso.json`):
   - **Capa** (`type: cover`): kicker (categoria + fonte/data), título de impacto (a frase/número mais forte do tema), subtítulo de 1-2 linhas.
   - **Contexto** (`type: content`, sem `number`): situa quem/o quê/quando, sem números ainda.
   - **3-5 pontos numerados** (`type: content` com `number: "01"`, "02"...): um ponto por slide — fato em texto normal (`color: text`) + uma frase de conclusão/insight em destaque (`color: green_light`).
   - **CTA final** (`type: cta`): amarra o significado maior + termina com uma pergunta genuína pro público + `closing: "Comenta aqui embaixo."`.

3. **Gere o config.json** e rode o renderizador:
   ```bash
   python3 scripts/build_carousel.py caminho/para/config.json
   ```
   (Mesmo script e schema da skill `carrossel-movimento-ai` — ver `references/schema.md` nela para todos os campos. `photo_path` deve apontar pra foto de perfil do usuário se disponível, senão pode omitir.)

4. **Confira 2-3 slides visualmente** (capa + um ponto + CTA) antes de entregar — texto não pode estourar margem nem ficar ilegível sobre a foto de fundo.

5. **Copie pra `/mnt/user-data/outputs/`** com nomes que não colidam entre carrosséis diferentes na mesma entrega (prefixo por tema, ex. `1_novidade_slide_01.png`) e use `present_files`.

6. **Escreva a legenda do post** como texto na conversa: resumo em 2-4 linhas com os fatos principais + pergunta ou gancho final + hashtags relevantes (#IA + termos específicos do tema).

7. **Sempre feche com o aviso de precisão**: diga quais afirmações vieram de fontes primárias (site oficial do lab, paper) vs. secundárias (blogs, agregadores), e recomende conferir números antes de publicar quando a fonte for secundária.

## Quando usar esta skill vs. carrossel-movimento-ai

- Usuário fornece o conteúdo-fonte (vídeo, texto, link, print) → use só **carrossel-movimento-ai** direto (não precisa pesquisar).
- Usuário pede um carrossel sobre um tema de IA sem fornecer fonte, ou pede especificamente "novidade do dia" / "pesquisa técnica" / "caso de uso" → use **esta skill** (que pesquisa e depois invoca o mesmo motor de renderização).

## Referências

- `references/exemplos/novidade.json`, `pesquisa_tecnica.json`, `caso_de_uso.json` — três configs completos e já validados, um de cada formato. Use como modelo de estrutura e tom.
- `scripts/build_carousel.py` — motor de renderização (idêntico ao da skill carrossel-movimento-ai). Ver o schema completo de campos na skill carrossel-movimento-ai (`references/schema.md`).

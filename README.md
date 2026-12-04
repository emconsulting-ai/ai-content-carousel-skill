# AI Content Carousel Skill

> Gera carrosséis de Instagram/LinkedIn sobre IA a partir de pesquisa na web, em três formatos: novidade, pesquisa técnica e caso de uso.

**Conteúdo · Marketing · Redes sociais** · Open source por [Movimento.ai](https://www.movimento.ai)

*English:* Generates research-based Instagram/LinkedIn carousels about AI in three formats: news, technical research and use case.

## O que faz

- Pesquisa o tema, estrutura os slides (capa, contexto, pontos, CTA) e renderiza PNGs
- Motor de renderização em Python (`scripts/build_carousel.py`)
- Exemplos de entrada JSON para os três formatos

## Como usar

Este repositório é uma **Agent Skill** (formato `SKILL.md`), pronta para o Claude e outros agentes compatíveis.

1. Baixe o repositório como `.zip` (ou `git clone`).
2. No Claude, adicione a pasta como skill (Configurações → Capabilities → Skills), ou copie para `~/.claude/skills/` no Claude Code.
3. Peça a tarefa em linguagem natural; a skill é acionada pela descrição no `SKILL.md`.

Os scripts também rodam isoladamente; veja o `SKILL.md` para os comandos e dependências.

## Arquivos

- `SKILL.md`
- `references/exemplos/caso_de_uso.json`
- `references/exemplos/novidade.json`
- `references/exemplos/pesquisa_tecnica.json`
- `scripts/build_carousel.py`

## Privacidade

Todos os exemplos, parâmetros e nomes deste repositório são fictícios ou foram anonimizados. Nenhum dado de cliente está incluído. Substitua os campos de exemplo (`Seu Nome`, `Sua Empresa`, `CLIENTE EXEMPLO`) pelos seus.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) é uma consultoria de estratégia e implementação de IA: assessment, governança, agentes, skills e treinamento. Quer adaptar esta skill para a sua operação? [Agende uma conversa](https://calendly.com/eniomoraes/30min).

## Licença

[MIT](LICENSE) © 2026 Movimento.ai

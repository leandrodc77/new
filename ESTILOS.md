# Árvore de estilos dos Reels

> Arquivo gerado por `estilos.py`. Para mudar, edite o `estilos.py` e rode `python3 estilos.py md`.

Todo vídeo é a soma de três escolhas:

1. **Raiz**: as regras fixas, iguais em todos os vídeos.
2. **Cor**: diz o tema.
3. **Ilustração**: diz o visual.

```
Medicina Legalis
├── RAIZ: regras fixas de todo vídeo
│   ├── 1. Abertura
│   ├── 2. Tema
│   ├── 3. Por que importa
│   ├── 4. Dois pontos de aprendizagem, numerados
│   ├── 5. Fechamento
│   └── voz, som de abertura, capa e texto do post
├── COR: o tema
│   ├── pastel: História da medicina
│   ├── verde: Medicina mesmo: clínica, exames e tratamentos
│   ├── azul: a definir (sugestão: Justiça, perícia e leis)
│   ├── bonina: a definir (sugestão: Saúde e sociedade: planos de saúde, políticas e a relação com o paciente)
│   └── pardo: a definir (sugestão: Histórias de crime, investigação e tribunal)
├── ILUSTRAÇÃO: o visual
│   ├── grafico: dados e conceitos, quando não há imagem que ajude
│   ├── tracos-finos: histórias antigas, sem imagens da época
│   ├── historico: histórias com fotografias reais e datas para seguir
│   ├── gravura: histórias sem fotos livres, ou em que não convém mostrar as pessoas reais
│   ├── imagens-de-epoca: histórias com fotos, gravuras ou documentos reais
│   ├── colagem: estudos e notícias, em tom lúdico
│   └── realista: temas que tocam pessoas: pacientes, famílias, decisões de saúde
└── VÍDEOS: cada um é raiz + cor + ilustração
    ├──  1. curativo-bem-feito: verde
    ├──  2. phineas-gage: pastel
    ├──  3. sedacao-anestesista: verde
    ├──  4. semmelweis-v2: azul + tracos-finos
    ├──  5. bolsa-do-residente: azul
    ├──  6. enamed-quem-pode-ser-medico: azul
    ├──  7. ia-muda-de-ideia-final: azul
    ├──  8. exame-melhorou-narrado: azul
    ├──  9. quem-paga-a-pericia: azul
    ├── 10. onze-segundos: bonina
    ├── 11. hansen-condenado: azul
    ├── 12. stf-o-que-analisou: pastel
    ├── 13. mascara-ombredanne: pastel + imagens-de-epoca
    ├── 14. anestesista-de-itabira: pastel + imagens-de-epoca
    ├── 15. onze-canceres: verde + colagem
    ├── 16. bronquiolite-quem-paga: bonina + realista
    ├── 17. whatsapp-responder: azul + realista
    ├── 18. quanto-vale-um-olho: pastel + imagens-de-epoca
    ├── 19. menina-de-lassance: pastel + historico
    ├── 20. fotos-que-faltaram: azul + realista
    ├── 21. vespera-da-singularidade: verde + realista
    ├── 22. exame-complementar: verde + realista
    ├── 23. operar-ou-nao: verde + realista
    ├── 24. dose-do-exercicio: bonina + realista
    ├── 25. sete-horas-sem-pulso: azul + realista
    ├── 26. colonoscopia-normal: verde + realista
    ├── 27. primeira-voz-do-ano: bonina + realista
    ├── 28. o-que-tem-na-caneta: verde + realista
    ├── 29. licenca-paternidade: azul + realista
    ├── 30. auxilio-negado: bonina + realista
    ├── 31. rolo-de-papel: pastel + historico
    ├── 32. duas-pericias: azul + realista
    ├── 33. lapide-dos-oculos: pastel + historico
    ├── 34. receita-para-todos: verde + realista
    └── 35. ele-confessou: pardo + gravura
```

## Raiz: o que nunca muda

- **Formato:** 1080x1920, tela cheia de Reels, narrado.
- **Método:** pesquisa com fontes, roteiro para aprovação, só depois a produção.
- **Assinatura da marca:** conhecimento médico pericial.
- **Dourado:** sempre presente, em qualquer cor de fundo.
- **Voz:** Lucas (ElevenLabs).
- **Som da abertura:** um único sopro de ar, suave, bem abaixo da voz.

### Estrutura do vídeo

1. Abertura: marca em animação rápida (menos de 1 s), jogada para cima; título em fade in rápido, com tempo para ler. Não ler o nome da marca.
2. Tema: o que vai ser falado.
3. Por que importa.
4. Dois pontos de aprendizagem, numerados.
5. Fechamento: mensagem prática e a logo, sem corte seco.

### Capa

- Segue o estilo do vídeo.
- Título, imagem e logo dentro do quadrado central (cabe na grade do perfil).
- Abaixo da logo, duas linhas finas e discretas: nome completo, CRM e RQE; e a especialidade. Não escrever a palavra "médico".

### Texto do post

- Curto (cerca de 800 a 970 caracteres), com emojis.
- Começa por "OBJETIVOS DE APRENDIZAGEM".
- Entregue no chat, em caixa de copiar, e também em arquivo.
- Termina com as fontes e as hashtags.

## Cor: o tema

| Cor | Tema | Fundo | Texto | Dourado |
|---|---|---|---|---|
| **Pastel** (`pastel`) | História da medicina | `#E6D7BC` | `#33291F` | `#80571F` |
| **Verde médico** (`verde`) | Medicina mesmo: clínica, exames e tratamentos | `#125C4E` | `#F7F1E3` | `#E9CC8E` |
| **Azul-marinho** (`azul`) | a definir (sugestão: Justiça, perícia e leis) | `#1F2A4D` | `#F5F0E6` | `#E3CB98` |
| **Bonina** (`bonina`) | a definir (sugestão: Saúde e sociedade: planos de saúde, políticas e a relação com o paciente) | `#85184F` | `#FBF4E8` | `#EBCB8B` |
| **Papel pardo** (`pardo`) | a definir (sugestão: Histórias de crime, investigação e tribunal) | `#C49C72` | `#26180C` | `#70470F` |

## Ilustração: o visual

### Gráfico (`grafico`)

**Quando usar:** Dados e conceitos, quando não há imagem que ajude.

- Números, ícones e textos animados.
- **Capa:** Fundo limpo em degradê, título com uma palavra em itálico dourado e um único objeto em 3D ligado ao tema.

### Traços finos (`tracos-finos`)

**Quando usar:** Histórias antigas, sem imagens da época.

- Desenhos de linha que se desenham na tela.
- Papel envelhecido e documentos de época.
- **Capa:** Fundo limpo, título e um único objeto ligado ao tema.

### Histórico (`historico`)

**Quando usar:** Histórias com fotografias reais e datas para seguir.

- Fotografias de época inteiras, numa linha do tempo com o ano em destaque.
- Visual realista e limpo: fundo liso em degradê, sem textura de papel.
- Nada caricaturado e nada com cara de recorte de papel.
- Mesma tonalidade em todas as fotos, zoom lento e legenda curta ao lado de um fio dourado.
- Dizer quem está na foto; se não houver foto da pessoa, dizer isso na tela.
- Dar o crédito da imagem.
- **Capa:** A imagem histórica principal, com o título.

### Gravura de época (`gravura`)

**Quando usar:** Histórias sem fotos livres, ou em que não convém mostrar as pessoas reais.

- Desenhos a bico de pena em sépia, com poucos toques de cor, direto sobre o papel.
- As bordas do desenho se fundem no papel: sem moldura e sem recorte.
- O desenho aparece como tinta se espalhando, com zoom lento.
- Conferir se a idade e a época das pessoas batem com a história.
- Não mostrar a cena do crime nem as vítimas.
- Avisar na tela que a ilustração foi gerada por IA.
- **Capa:** O desenho mais forte da história, com o título por cima.

### Imagens de época (`imagens-de-epoca`)

**Quando usar:** Histórias com fotos, gravuras ou documentos reais.

- Fotos e gravuras reais, de domínio público ou do acervo da família.
- Pode combinar com traços finos.
- Dar o crédito da imagem.
- **Capa:** A imagem histórica principal, com o título.

### Colagem de jornal (`colagem`)

**Quando usar:** Estudos e notícias, em tom lúdico.

- Gravuras antigas recortadas e papel rasgado.
- Letras de jornal recortadas e rabiscos à mão.
- Movimento em pequenos saltos, como colagem feita à mão.
- **Capa:** Colagem com letras recortadas e um personagem.

### Realista (`realista`)

**Quando usar:** Temas que tocam pessoas: pacientes, famílias, decisões de saúde.

- Fotos e ilustrações realistas, em tela cheia ou em cartões.
- Zoom lento e transições suaves.
- Avisar na tela quando a imagem for ilustrativa ou gerada por IA.
- Nunca usar rosto de pessoa real sem autorização.
- Documentos e telas simulados levam o aviso "representação ilustrativa".
- **Capa:** Uma foto realista forte, com o título por cima.

## Vídeos feitos

| Nº | Pasta | Cor | Ilustração |
|---|---|---|---|
| 1 | curativo-bem-feito | verde | não registrada |
| 2 | phineas-gage | pastel | não registrada |
| 3 | sedacao-anestesista | verde | não registrada |
| 4 | semmelweis-v2 | azul | tracos-finos |
| 5 | bolsa-do-residente | azul | não registrada |
| 6 | enamed-quem-pode-ser-medico | azul | não registrada |
| 7 | ia-muda-de-ideia-final | azul | não registrada |
| 8 | exame-melhorou-narrado | azul | não registrada |
| 9 | quem-paga-a-pericia | azul | não registrada |
| 10 | onze-segundos | bonina | não registrada |
| 11 | hansen-condenado | azul | não registrada |
| 12 | stf-o-que-analisou | pastel | não registrada |
| 13 | mascara-ombredanne | pastel | imagens-de-epoca |
| 14 | anestesista-de-itabira | pastel | imagens-de-epoca |
| 15 | onze-canceres | verde | colagem |
| 16 | bronquiolite-quem-paga | bonina | realista |
| 17 | whatsapp-responder | azul | realista |
| 18 | quanto-vale-um-olho | pastel | imagens-de-epoca |
| 19 | menina-de-lassance | pastel | historico |
| 20 | fotos-que-faltaram | azul | realista |
| 21 | vespera-da-singularidade | verde | realista |
| 22 | exame-complementar | verde | realista |
| 23 | operar-ou-nao | verde | realista |
| 24 | dose-do-exercicio | bonina | realista |
| 25 | sete-horas-sem-pulso | azul | realista |
| 26 | colonoscopia-normal | verde | realista |
| 27 | primeira-voz-do-ano | bonina | realista |
| 28 | o-que-tem-na-caneta | verde | realista |
| 29 | licenca-paternidade | azul | realista |
| 30 | auxilio-negado | bonina | realista |
| 31 | rolo-de-papel | pastel | historico |
| 32 | duas-pericias | azul | realista |
| 33 | lapide-dos-oculos | pastel | historico |
| 34 | receita-para-todos | verde | realista |
| 35 | ele-confessou | pardo | gravura |

## Como escolher o estilo de um vídeo novo

1. Qual é o tema? Ele define a **cor**.
2. Que imagens existem ou combinam? Isso define a **ilustração**.
3. A **raiz** vale sempre.

Exemplo: `python3 estilos.py bonina realista` mostra o estilo completo desse vídeo.

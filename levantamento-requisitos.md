# Jacobs Internacional — Levantamento de Requisitos
**Data:** 23/04/2026 | **Atualizado:** 28/04/2026
**Status:** Aguardando aprovação de orçamento pelo cliente antes de iniciar qualquer alteração

---

## ⚠️ Observação crítica — Dois sites distintos

| Domínio | Idioma | Escopo deste trabalho |
|---|---|---|
| `jacobscomunicacao.com` | Português (Brasil) | ❌ Fora do escopo atual |
| `jacobscommunication.com` | Inglês (Internacional) | ✅ Todo o desenvolvimento aqui |

O arquivo Figma é **"Jacob Website English"** — todas as alterações são no site em inglês.

---

## Acesso ao Figma

### Extensão VS Code
- ID: `figma.figma-vscode-extension` (instalada e ativa)
- Token pessoal: solicitar ao usuário no início de cada sessão (nunca salvar aqui por segurança)
- Para autenticar: `Ctrl+Shift+P` → "Figma: Sign In"

### Acesso via API REST (para agentes)
```
GET https://api.figma.com/v1/files/{FILE_KEY}/nodes?ids={NODE_ID}&depth={N}
Header: X-Figma-Token: <TOKEN>
```

### Arquivo principal
- **File Key:** `fj7APL1nsBa88mXVr1pPj2`
- **Nome:** Jacob Website English
- **URL Figma:** https://www.figma.com/design/fj7APL1nsBa88mXVr1pPj2/Jacob-Website-English

### Node inspecionado
- **Node ID:** `72:26` (na URL: `node-id=72-26`)
- **Nome:** `Home_2`
- **Tipo:** CANVAS (página)

---

## Estrutura do Canvas Home_2 — 11 Frames

| Frame ID | Nome | Filhos | Conteúdo principal |
|---|---|---|---|
| `3184:464` | PG INICIAL | 7 | FOR BRANDS, FOR CREATORS, BG BANNER, MARCAS, RODAPÉ |
| `3237:1188` | FOR CREATORS | 18 | BG BANNER, SECTION CREATORS, SECAO, PARA VOCE, TALK TO US, RODAPÉ, MARCAS, nav |
| `3214:51` | FOR BRANDS | 17 | PHRASE, OUR IMPACT, WHY PARTNER WITH US, CASES OF SUCCESS, BG BANNER, MARCAS, RODAPÉ |
| `5007:878` | CASTING | 5 | BG BANNER, Meet #TeamJacobs, filtros, CTA+RODAPÉ |
| `3115:6` | ABOUT | 7 | BG BANNER, FRASE, WHO WE ARE, MISSION VISION VALUES, ANA JACOBS, RODAPÉ |
| `5007:522` | CASES OF SUCCESS | 13 | BG BANNER, LINHA CREATORS, marcas: CROCS, LANCOME, L'OREAL, GARNIER, MAC, MATTEL |
| `5023:196` | CONTACT US (v1) | 1 | (simplificado) |
| `5010:2` | CONTACT US (v2) | 9 | MENU, BG BANNER, FRASES, CASES, L'OREAL, BURGER KING, LANCÔME, CTA, RODAPÉ |
| `1012:5131` | Casting_adaptado | 59 | variante 1 |
| `1012:3999` | Casting_adaptado | 205 | variante 2 |
| `1012:2920` | Casting_adaptado | 176 | variante 3 |

### Navegação comum (todos os frames)
- `LOGO JACOBS`, `REDES` (redes sociais)
- Nav: HOME, FOR CREATORS, FOR BRANDS, CAST, ABOUT, CASES, CONTACT

### Árvore completa salva em
- `C:\Users\HP\Desktop\figma_tree.txt` (1.314 linhas, depth 3)

### Como buscar detalhes de um frame específico
```powershell
$token = "<TOKEN>"
$id = "3184:464"   # ex: PG INICIAL
Invoke-RestMethod -Uri "https://api.figma.com/v1/files/fj7APL1nsBa88mXVr1pPj2/nodes?ids=$id&depth=5" `
  -Headers @{ "X-Figma-Token" = $token } | ConvertTo-Json -Depth 10
```

---

## Escopo levantado — 3 itens para orçamento

### 1. Fotos nos círculos — HOME
- Trocar 11 imagens dos círculos da home pelas novas do Figma
- Imagens identificadas via imageRef na API (Ativo 45, 50, 62, 63, 66, 73, 74, 79, 82, 87, 135 @1100x)
- Ação: baixar imagens via Figma API e substituir no WordPress/Elementor

### 2. Página CASTING (nova — versão inglês)
- Criar página nova com layout do Figma (frame id=5007:878)
- Título: "Meet #TeamJacobs"
- Filtros: All, Fitness, Fashion, Beauty, Diversity, Entrepreneurship, Humor, Lifestyle, Motherhood, Makeup, Hair, Self-care
- Grid com 14 influencers (nome + foto + Instagram/TikTok)
- CTA: "Connecting Brands and Influencers" + "TALK TO #TEAMJACOBS"
- Footer e nav padrão

### 3. Cases of Success — Reconstrução completa da página
**URL:** `jacobscommunication.com/cases-of-success/`
**Altura atual da página:** ~9.333px | **Após alteração:** ~2.000px estimados

#### O que existe hoje no site (e será REMOVIDO)
A página atual contém 3 cases editoriais completos, cada um com foto, texto narrativo e métricas:
- **Case L'Oréal** — "From Development to Market Launch": The Challenge + Our Approach + The Impact (4 bullets com foto) + Why It Worked
- **Case Burger King** — Campanha de diversidade: The Campaign + Our Role (lista 3 itens) + The Impact (4 bullets) + Why It Worked
- **Case Lancôme** — Parceria com creator Livia Kohler: The Challenge + Our Approach + The Impact (3 bullets com foto) + Why It Worked

> ⚠️ Fazer backup completo da página antes de remover qualquer conteúdo.

#### O que o Figma define (será CRIADO)
Substituir os 3 cases editoriais por um **grid de 12 logos de marcas parceiras**.

**Estrutura da página conforme Figma (frame `5007:522`, 13 seções):**

| Seção | Conteúdo | Ação |
|---|---|---|
| Menu de navegação | For Creators, For Brands, Cast, About, Cases, Contact + Logo + Redes sociais | ✅ Manter |
| BG BANNER | Banner principal: logo JC no círculo + fundo colorido + bolas decorativas | ✅ Manter |
| LINHA CREATORS | Faixa com texto "CASES DE SUCESSO #TEAMJACOBS" | ✅ Manter/verificar¹ |
| Frase | "In a world of noise, influencers amplify your brand with meaning." | ❓ Confirmar com cliente² |
| Case L'Oréal (editorial) | Texto + foto + métricas | ❌ Remover |
| Case Burger King (editorial) | Texto + foto + métricas | ❌ Remover |
| Case Lancôme (editorial) | Texto + foto + métricas | ❌ Remover |
| **Grid de 12 logos** | Marcas parceiras (ver tabela abaixo) | ✅ Criar |
| CTA | "Connecting Brands and Influencers" + "TALK TO #TEAMJACOBS" | ✅ Manter |
| Footer | 4 colunas padrão | ✅ Manter |

> ¹ Confirmar se "CASES DE SUCESSO" ou "CASES OF SUCCESS" (PT vs EN)
> ² A frase "In a world of noise..." existe no site atual mas não aparece separada no frame do Figma — confirmar permanência

#### Grid de logos — 12 marcas (Figma `5021:195 / Group 2592`)

| # | Marca | Situação |
|---|---|---|
| 1 | L'Oréal | Era case editorial → agora apenas logo |
| 2 | Lancôme | Era case editorial → agora apenas logo |
| 3 | Crocs | Nova |
| 4 | Estée Lauder | Nova |
| 5 | Kiko | Nova |
| 6 | Garnier | Nova |
| 7 | Mattel | Nova |
| 8 | Too Faced | Nova |
| 9 | M.A.C | Nova |
| 10 | LG | Nova |
| 11 | Pantene | Nova |
| 12 | Kylie | Nova |
| — | Burger King | ❌ Removida (não está no Figma) |

#### Pendências — cliente precisa confirmar/fornecer

| # | Pendência | Bloqueante? |
|---|---|---|
| 1 | Logos das 10 marcas novas em PNG fundo transparente ou SVG | ✅ Sim (ou extrair do Figma via API) |
| 2 | Confirmar se frase "In a world of noise..." permanece na página | ✅ Sim |
| 3 | Confirmar se cases editoriais (L'Oréal, BK, Lancôme) serão apenas removidos ou arquivados | ✅ Sim |
| 4 | Confirmar se a mesma alteração será feita também no site PT-BR (`jacobscomunicacao.com`) | ✅ Sim |

#### Pontos de risco técnico

1. **Logos com fundo branco nativo** — alguns logos de marca têm fundo branco e precisam de tratamento (remoção de fundo) para funcionar sobre fundos coloridos ou escuros
2. **Burger King** — tem case editorial completo no site; remover requer backup prévio caso o cliente queira recuperar futuramente
3. **Proporcionalidade dos logos** — logos de segmentos diferentes (moda, beleza, tecnologia, brinquedos) têm dimensões e pesos visuais distintos; será necessário padronizar altura/largura no grid

---

## Estimativa de horas

| Item | Descrição | Horas |
|---|---|---|
| 1 | Fotos nos círculos da home | 2–3h |
| 2 | Página Casting nova (filtros + grid + responsividade) | 8–12h |
| 3a | Cases of Success — remover 3 cases editoriais + backup | 1h |
| 3b | Cases of Success — obter/tratar 12 logos (extração Figma ou arquivos do cliente) | 2–3h |
| 3c | Cases of Success — construir grid de logos no Elementor | 2–3h |
| 3d | Cases of Success — responsividade (mobile 2col / tablet 3col / desktop 4col) + testes | 2h |
| **Total** | | **17–24h** |

> Obs: se as imagens dos influencers (item 2) precisarem de tratamento/otimização, acrescentar +1–2h

---

## Considerações técnicas — WordPress + Elementor

### Abordagem: Mobile First
Todas as alterações devem ser desenvolvidas com abordagem mobile first, respeitando os breakpoints do Elementor ativos no projeto.

**Breakpoints padrão Elementor:**
| Nome | Largura | Observação |
|---|---|---|
| Mobile | até 767px | Base — desenvolver primeiro |
| Tablet | 768px – 1024px | Ajustes de grid e espaçamentos |
| Desktop | 1025px+ | Layout final expandido |

**Breakpoints adicionais (Elementor Pro — verificar se ativos no projeto):**
| Nome | Largura |
|---|---|
| Mobile Extra | até 880px |
| Tablet Extra | até 1365px |
| Widescreen | 2400px+ |

> ⚠️ Antes de iniciar: verificar no painel do Elementor quais breakpoints estão habilitados em **Site Settings → Layout → Breakpoints** para não criar estilos em breakpoints inexistentes.

---

### Item 1 — Fotos nos círculos (Home)
- Mobile: verificar tamanho e recorte das imagens nos círculos (podem ter dimensões diferentes por breakpoint)
- Confirmar se os círculos já têm responsividade configurada ou se há ajuste de tamanho por breakpoint

### Item 2 — Página Casting com filtros
- Mobile: filtros em scroll horizontal ou menu dropdown colapsável (não caber todos inline)
- Grid de influencers: 1 coluna no mobile → 2 no tablet → 3-4 no desktop
- Cards: foto + nome + ícones devem ser testados em todos os breakpoints
- JavaScript de filtragem deve funcionar em touch (eventos touch além de click)

### Item 3 — Cases of Success (reconstrução da página)
- **Remoção:** Deletar os 3 blocos editoriais (L'Oréal, Burger King, Lancôme) — fazer backup antes
- **Grid responsivo:** 2 colunas no mobile → 3 no tablet → 4 no desktop
- Logos novos devem ter tamanho, proporção e tratamento de fundo padronizados entre si e consistentes com o layout

---

### Itens 1 e 3 (fotos e logos)
- Resolvidos diretamente no Elementor, sem necessidade de plugin adicional
- Item 3 requer atenção especial: não é simples troca de logos — é reconstrução da seção principal da página

### Item 2 — Página Casting com filtros (ponto de atenção)
- Elementor (mesmo Pro) não possui filtragem dinâmica de grid nativa
- Os filtros de categoria (Fitness, Fashion, Beauty etc.) exigem lógica de show/hide nos cards

**Opções para o orçamento:**

| Opção | Serviço | Custo | Observação |
|---|---|---|---|
| Recomendada | JavaScript/CSS customizado embutido no Elementor | Sem custo de plugin | Suficiente para grid estático com categorias fixas; sem dependência de plugin pago |
| Alternativa | JetSmartFilters (Crocoblock) | ~$23/ano | Plugin específico para filtros no Elementor |
| Alternativa | Isotope.js / MixItUp via código customizado | Sem custo de plugin | Mais dev time, sem dependência externa |

- Se o cliente já tem Elementor Pro ativo: recomendar JavaScript/CSS customizado
- Se incluir JetSmartFilters: acrescentar licenciamento anual como item separado no orçamento

---

## Resumo para envio ao cliente

> Olá, tudo bem?
>
> Finalizamos a análise do Figma e do site atual. Segue o resumo do que será executado:
>
> **1. Atualização de fotos — Home**
> Substituição das fotos nos círculos da página inicial pelas novas imagens definidas no layout do Figma, com ajustes de recorte e proporção para todos os tamanhos de tela.
>
> **2. Nova página — Casting**
> Criação da página de Casting do zero seguindo o novo layout, com:
> - Sistema de filtros por categoria (Fitness, Fashion, Beauty, Lifestyle, entre outros)
> - Grid de apresentação dos influencers com foto, nome e links para Instagram e TikTok
> - Layout totalmente responsivo para mobile, tablet e desktop
>
> **3. Reconstrução — Cases of Success**
> Reestruturação completa da página Cases of Success. A página atual exibe 3 cases editoriais detalhados (L'Oréal, Burger King e Lancôme), que serão removidos e substituídos por um grid de 12 logos de marcas parceiras, conforme o novo layout definido no Figma:
> - **Removidos:** cases editoriais de L'Oréal, Burger King e Lancôme; logo Burger King
> - **Adicionados:** grid com 12 logos — Crocs, Lancôme, Estée Lauder, Kiko, L'Oréal, Garnier, Mattel, Too Faced, M.A.C, LG, Pantene, Kylie
> - Layout totalmente responsivo: 2 colunas mobile → 3 colunas tablet → 4 colunas desktop
>
> Todas as alterações serão desenvolvidas com foco em **mobile first**, garantindo a melhor experiência em dispositivos móveis e adaptação para tablet e desktop.
>
> Qualquer dúvida, estou à disposição!

---

## Segurança
⚠️ NUNCA registrar o token do Figma diretamente neste arquivo.
- O token deve ser solicitado ao usuário no início de cada sessão ou lido de variável de ambiente.
- Tokens expostos devem ser revogados em: Figma → Settings → Personal Access Tokens

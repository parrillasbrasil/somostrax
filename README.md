# SOMOSTRAX: site da consultoria de IA e operações

Site estático da SOMOSTRAX, consultoria de IA e operações da MODTRAX para pequenas e médias empresas. HTML, CSS e JavaScript puros, sem bibliotecas e sem requisições a terceiros (as fontes são locais). Fica em `docs/`, gerado a partir do código-fonte da raiz. O raciocínio de design está em `DESIGN.md`.

## Estrutura

| Caminho | O que é |
|---|---|
| `docs/` | Site pronto, publicado pelo GitHub Pages. Não edite à mão: é apagado e regerado pelo `build.py`. |
| `content.py` | Todos os textos: frentes, escada de ofertas, compromissos, cenários, FAQ, opções do formulário. |
| `art.py` | Ilustrações SVG geradas, uma por frente. |
| `build.py` | Gera as 16 páginas, `sitemap.xml` e `robots.txt` e copia CSS, JS e imagens para `docs/`. |
| `src/css`, `src/js` | Estilos e scripts. `src/js/config.js` concentra as conexões externas. |
| `src/assets` | Fontes, logos e imagem de compartilhamento (`img/og.jpg`). O logo original está em `logo-original.png` e não vai para o site. |
| `tools/` | `prep_logo.py` gera os logos do site e os ícones a partir de `logo-original.png`; `make_og.py` gera `img/og.jpg`. Rode só se o logo ou a imagem de compartilhamento mudarem. |
| `DESIGN.md` | Intenção, metas, conceito visual e os compromissos que o site promete. |

Páginas: início, soluções, 8 páginas de frente (`solucao-*.html`), como trabalhamos, casos, sobre, diagnóstico gratuito (formulário), privacidade e 404.

## Publicar no GitHub Pages

1. No repositório, vá em **Settings → Pages**.
2. Em "Build and deployment", escolha **Deploy from a branch**, branch `main`, pasta **`/docs`**.
3. Para usar domínio próprio, preencha "Custom domain" e aponte o DNS para o GitHub.

No plano gratuito o Pages exige repositório público. Tudo em `config.js` fica visível, então não coloque chaves secretas nele.

## Editar e regerar

Precisa só de Python 3 (biblioteca padrão):

```
python3 build.py
```

Teste local: `python3 -m http.server 8000 --directory docs` e abra http://localhost:8000.

## O que conectar (`src/js/config.js`)

Nada abaixo foi inventado. Enquanto estiver vazio, o recurso fica desligado ou mostra um aviso.

- `WHATSAPP_NUMBER`: só dígitos com DDI e DDD, por exemplo `5551999999999`. Vazio: botão e links de WhatsApp ficam ocultos.
- `CONTACT_EMAIL`: e-mail da SOMOSTRAX. Vazio: links de e-mail ficam ocultos.
- `FORM_ENDPOINT`: URL que recebe o pedido de diagnóstico. Vazio: o formulário não envia nada, avisa a pessoa e oferece copiar o texto.
- `SOCIAL`: instagram, linkedin, youtube, behance, tiktok, vimeo. Só aparecem no rodapé os preenchidos.

### Formulário

Com `FORM_ENDPOINT` preenchido, o site faz um POST em JSON (`Content-Type: application/json`):

```json
{
  "origem": "site-somostrax",
  "formulario": "diagnostico",
  "pagina": "/diagnostico.html",
  "enviadoEm": "2026-01-01T12:00:00.000Z",
  "referrer": "",
  "nome": "...", "email": "...", "whatsapp": "...",
  "empresa": "...", "segmento": "Indústria", "porte": "11 a 50 pessoas",
  "frentes": ["Agentes de IA", "Dados e painéis"],
  "descricao": "...",
  "inicio": "Neste mês",
  "consentimento": { "aceito": true, "texto": "...", "em": "ISO-8601" },
  "utm": { "utm_source": "..." }
}
```

- Resposta 2xx mostra "Pedido enviado". Qualquer outra resposta, falha de rede ou mais de 15 s mostra erro, com os dados preservados e opções de copiar, WhatsApp e e-mail. O site nunca mostra sucesso sem confirmação do servidor.
- O endpoint precisa aceitar CORS do domínio do site (`Access-Control-Allow-Origin` e `Access-Control-Allow-Headers: Content-Type`). Serve para webhook do CRM da MODTRAX, Make, Zapier, n8n, Formspree, Google Apps Script ou função serverless.
- Proteções básicas incluídas: campo-isca, tempo mínimo de 3 s, limite de tentativas por sessão, validação por etapa e consentimento obrigatório. Para proteção forte contra spam, valide também no servidor.
- Pré-preenchimento por link: `diagnostico.html?frente=agentes-de-ia` marca a frente; `?cenario=industria` marca as frentes do cenário e sugere um texto inicial.
- Eventos para analytics: `window` dispara `stx:evento` (`diagnostico_enviado`, `diagnostico_erro`, `diagnostico_sem_destino`).

## Antes de divulgar

O site promete coisas que o negócio precisa cumprir. Confirme cada uma (também listadas em `DESIGN.md`):

1. Diagnóstico gratuito de 60 minutos, com relatório escrito (3 ineficiências, 2 quick wins, avaliação de viabilidade).
2. NDA assinado por quem trabalha no projeto, inclusive freelancers, antes de qualquer acesso a dados.
3. Código, documentação e contas entregues ao cliente (sem lock-in).
4. Escopo e valor fechados por escrito antes de começar.
5. Resposta ao pedido de diagnóstico em até 2 dias úteis.
6. Primeiro quick win em produção em torno de 30 a 45 dias, conforme o caso.

Outros pontos:

- **Domínio:** `https://www.somostrax.com.br` é uma suposição usada em canonical, sitemap, Open Graph e JSON-LD. Se for outro, altere `SITE["url"]` em `content.py` e rode `python3 build.py`.
- **Local:** a página "Sobre" diz que a SOMOSTRAX está em Porto Alegre (RS) e atende de forma remota. Ajuste se não for assim.
- **Política de privacidade:** `privacidade.html` é um modelo com campos entre colchetes (razão social, CNPJ, prazo de retenção, DPO). Complete e peça revisão jurídica.
- **Caso 01 (cartório de notas):** está em `casos.html`, escrito em `content.py` (`CASE01`) só com o que Giuliano Ascari informou em 26/11/2026. O nome do cartório não é divulgado e a origem da perda não é detalhada, por pedido dele. **Antes de divulgar:** (a) a página afirma que todo caso tem autorização do cliente por escrito, então guarde esse registro (uma mensagem do cartório já serve); (b) como houve um caso de roubo no cartório, peça a um advogado que leia o texto; (c) os R$ 27 são de novembro de 2026 **com o mês em andamento**, e a página promete atualizar quando o mês fechar: atualize `CASE01` e o texto de "Como se lê"; (d) o caso inclui o faturamento médio do cartório (R$ 800 mil por mês); retire se o cliente não quiser.
- **Preços:** o site não publica valores. A pergunta "Quanto custa?" do FAQ explica isso.
- **Logo:** o logo novo (SOMOSTRAX, consultoria de IA e operações, a MODTRAX company) é preto com verde-limão. Como o cabeçalho e o rodapé são escuros, o site usa uma versão com o preto trocado por branco-papel e o verde mantido (`tools/prep_logo.py`). O cabeçalho mostra o ícone e o nome; o rodapé mostra o logo completo, com a assinatura. O ícone de aba e o de celular usam os quatro cantos do símbolo sobre fundo escuro. Se você tiver um arquivo vetorial (SVG) do logo, ele fica mais nítido que este PNG: me envie. O verde do site agora é o do logo, `#B4FA03`.
- **Acessibilidade:** navegação por teclado, foco visível, menu com foco preso, `prefers-reduced-motion` respeitado. Razões de contraste das combinações de cor do site medidas em 4,6:1 ou mais. Falta uma auditoria com leitor de tela antes do lançamento oficial.
- **Teste:** verificado em Chromium (1440, 768 e 390 px) nas 16 páginas, sem erros de console, links quebrados ou rolagem lateral, e o formulário nos quatro estados. Não foi testado em Safari nem em aparelhos reais.

## Licenças

Fontes: Archivo, Space Grotesk e Instrument Serif (SIL OFL), hospedadas em `src/assets/fonts`.

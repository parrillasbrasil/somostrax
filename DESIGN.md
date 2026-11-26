# SOMOSTRAX, consultoria de IA e operações: desenho do site

Aprovado por Giuliano em 26/11/2026 ("Perfeito! Agora vamos criar um site disso?").

## Intenção
Trocar o site da agência por um site de consultoria para pequenas e médias empresas. O visitante precisa entender em segundos
o que acontece se ele chamar a SOMOSTRAX: um diagnóstico gratuito de 60 minutos, um relatório escrito e, se fizer sentido, um primeiro
projeto pequeno funcionando em produção.

## Metas
- Levar o visitante ao formulário do diagnóstico gratuito.
- Mostrar o catálogo completo (8 frentes) sem parecer uma lista de serviços genéricos.
- Manter a marca SOMOSTRAX (logo novo, verde-limão `#B4FA03` do próprio logo) e a MODTRAX como braço de software.

## Não metas / anti-metas
- Nenhum caso, cliente, número de resultado, prêmio, certificação, tamanho de equipe ou preço inventado.
- Nenhum slogan dos concorrentes pesquisados (Andon Sigma, Fulcrum IA, Winneria).
- Nenhum formulário que finja enviar quando não há destino.

## Conceito visual: "o relatório marcado"
O produto da primeira conversa é um relatório. O site inteiro é um relatório: papel frio, tinta preta e duas marcas de caneta.
- Caneta vermelha circula onde a operação perde tempo. Marca-texto verde ácido (cor da marca) mostra o que muda.
- Seções em papel (claro) alternam com seções escuras ("sala de controle"). Cabeçalho e rodapé sempre escuros, porque usamos a versão clara do logo (o original é preto).
- Verde ácido nunca é cor de texto sobre papel; sobre papel ele é só marca-texto (fundo) com texto preto.
- Tipografia: Archivo expandida em caixa normal nos títulos, Space Grotesk no texto, Instrument Serif itálico só nas anotações de caneta.
- Um momento de movimento: as marcas do relatório do herói se desenham uma vez. O resto é estático, respeitando `prefers-reduced-motion`.

## Estrutura
index, metodo, solucoes, 8× solucao-<frente>, casos (Caso 01 + cenários ilustrativos), sobre, diagnostico (formulário), privacidade, 404.

## Oferta (escada)
Diagnóstico gratuito → Mapa da operação → Quick win em produção → Escala → Solução sob medida (sem lock-in).

## Compromissos que o negócio precisa cumprir (o site os promete)
1. O diagnóstico é gratuito e entrega um relatório escrito (3 ineficiências, 2 quick wins, avaliação de viabilidade).
2. NDA assinado por quem trabalha no projeto, inclusive freelancers, antes de qualquer acesso a dados.
3. Código, documentação e contas ficam com o cliente (sem lock-in).
4. Escopo e valor fechados por escrito antes de começar.
5. Resposta ao pedido de diagnóstico em até 2 dias úteis.
6. Primeiro quick win em produção em torno de 30 a 45 dias, conforme o caso.

## Caso 01 (26/11/2026)
- **Caso 01:** só fatos confirmados pelo Giuliano. Anônimo (cartório de notas), crédito "Projeto da SOMOSTRAX, desenvolvido pela equipe da MODTRAX". Fora do texto, por decisão dele: "alto renome", "fácil de burlar" e qualquer causa da perda. O 74% é de **redução de tempo** (1.440 s ÷ 5.538 s = 26%), nunca de "aumento de velocidade".
- **Simulador:** foi construído a partir da tabela de demonstração do site da Andon Sigma (o visitante digitava números e via a conta). O Giuliano não gostou e pediu para remover; foi removido por inteiro (página, seção da home, CSS, JS e testes). O commit 9c2c307 guarda a versão que existiu, caso a ideia volte.

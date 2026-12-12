# Baroni Icons — Backlog de continuidade

## 1. Suavizar as curvas das fontes — P0
- [ ] Investigar o pipeline SVG → OTF e fonte variável, especialmente expansão de strokes, operações booleanas e conversão de curvas em segmentos.
- [ ] Preservar curvas Bézier sempre que possível; evitar poligonização e simplificação que altere a geometria original.
- [ ] Manter os SVGs originais como referência visual, sem redesenhá-los desnecessariamente.
- [ ] Garantir topologia compatível entre masters da fonte variável e testar interpolação.
- [ ] Regenerar fontes afetadas e comparar outlines no Figma em diferentes pesos.

Referência: imagem comparativa de 12/12/2026. Esquerda: fonte convertida em curvas, excesso de pontos. Direita: SVG convertido, curvas limpas.

Aceite: curvas suaves, redução substancial de pontos redundantes, fidelidade visual ao SVG e funcionamento da interpolação sem deformações.

## 2. Ampliar categoria Animals — P2
- [ ] Inventariar ícones existentes e evitar duplicatas.
- [ ] Criar novos animais (sugestões: leão, elefante, girafa, zebra, macaco, urso, coelho, tartaruga, crocodilo, tubarão, baleia, polvo, coruja, borboleta, abelha).
- [ ] Seguir grid, proporções, nomenclatura e estilos existentes.
- [ ] Atualizar catálogo, fontes, metadados e contagem de ícones.

Aceite: novos ícones consistentes com a coleção e disponíveis nos formatos e estilos suportados.

## 3. Corrigir Duotone no Figma — P0
- [ ] Inspecionar as tabelas internas da fonte colorida e testar a renderização no Figma local.
- [ ] Validar se a falha é de geração da fonte ou suporte a COLR/CPAL / SVG OpenType.
- [ ] Se necessário, gerar fontes monocromáticas complementares Baroni Duotone Primary e Secondary, com métricas e ligaturas idênticas.
- [ ] Sobrepor dois glyphs no componente Baroni / Icon, sincronizar o nome do ícone e controlar visibilidade por estilo.
- [ ] Testar opacidade secundária (25% como ponto de partida), cores, tamanhos e estilos Line/Filled.
- [ ] Preservar instâncias existentes e atualizar instruções.
- [ ] Pendência relacionada: incluir Stroke 1.5 px no seletor de espessura, preservando pesos existentes e padrão; validar eixo variável localmente.

Bloqueio anterior: a integração remota não reconheceu as fontes Baroni instaladas no Mac. O componente original não foi alterado. A causa exata do duotone ainda não foi confirmada.

Aceite: Duotone renderiza duas tonalidades no Figma, sem quebrar os demais estilos nem a seleção por nome.

## 4. Disponibilizar arquivo Figma no site — P1
- [ ] Usar o arquivo Baroni Icons.fig já enviado pelo usuário ou exportar uma cópia atualizada após as correções.
- [ ] Adicionar downloads/baroni-icons.fig ao repositório (ou release, se necessário pelo tamanho).
- [ ] Adicionar botão Download Figma File ao site e link no README.
- [ ] Manter Open in Figma e largura máxima do site de 1456 px.
- [ ] Publicar e testar download e importação do .fig.

Bloqueio anterior: a integração GitHub disponível aceitava apenas arquivos de texto; o binário não foi publicado.

## Entrega final
- [ ] Validar fontes, SVGs, componente Figma e downloads.
- [ ] Atualizar documentação e publicar versão consistente dos artefatos.

Figma: https://www.figma.com/design/E8GoGQs7RALqyXCCaN24fh/Baroni-Icons
Site: https://www.neybarao.com/baroni-icons/
Repositório informado anteriormente: https://github.com/neybarao/baroni-icons

Prioridades e sugestões técnicas são propostas, não decisões já implementadas. Nenhuma tarefa deste backlog foi concluída nesta sessão.

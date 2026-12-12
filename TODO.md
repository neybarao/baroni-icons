# TODO: próximos lotes de ícones

Meta do Ney: o Baroni Icons deve cobrir os ícones do [Material Icons](https://github.com/google/material-design-icons) do Google, desenhados no estilo próprio do Baroni (nunca copiar os desenhos do Material). A lista de cobertura vem das pastas `src/<categoria>` desse repositório. O relatório de lacunas completo está no CSV `lacunas-material-icons.csv` da pasta de arquivos do projeto no Claude, e o resumo na seção "Estado atual" abaixo.

## Estado atual

- Lotes 1 a 3 publicados na `main`: `third_batch` (30), `fourth_batch` (31) e `fifth_batch` (26). Esses lotes levaram a biblioteca a 326 ícones.
- A biblioteca tem 1165 ícones: 1054 de interface e 111 formatos de arquivo. Os lotes complementares `sixth_batch` e `seventh_batch` acrescentaram 28 ícones no commit `443c4db7b00cd012944d40d6f4fbc9f023240c1a`.
- Os 12 lotes iniciais foram concluídos. Para os lotes seguintes, consulte a [lista de nomes da fonte Material Icons](https://github.com/google/material-design-icons/blob/master/font/MaterialIcons-Regular.codepoints) e confira conceitos equivalentes no Baroni antes de desenhar.
- Variantes `_outline`, `_border` e `_off` do Material não precisam de ícone próprio quando o estilo Line já cobre. Marcas (facebook, whatsapp, android), variantes numéricas (2mp a 24mp, 1k a 10k), assentos de avião e ajustes de câmera (`wb_*`, `hdr_*`, `panorama_*`) ficam de fora por enquanto.

## Como publicar cada lote

1. Ler este arquivo e o `README.md`. Conferir o catálogo atual antes de desenhar: `grep -o "^ *('[a-z0-9-]*'" src/icons.py`. Pular o que já existe por nome ou por desenho (ver "Duplicatas" abaixo).
2. Adicionar um novo dicionário no **fim** de `src/icons.py`, por exemplo `sixth_batch = {...}`, com o formato `{'Categoria': [(nome, palavras-chave, corpo, detalhe), ...]}`. Nunca mexer em lotes publicados nem inserir no meio: isso muda os códigos da fonte.
3. Em `src/build.py`, importar o novo dicionário na linha `from icons import ...` e acrescentar `*sixth_batch.items()` ao fim da lista do `for category, icons in [...]`.
4. Atualizar a contagem de ícones na primeira frase do `README.md` ("The collection includes N icons").
5. Rodar o build e conferir (ver abaixo), empacotar o CSS e as fontes WOFF2 em uma nova pasta versionada no CDN, atualizar o link no README e fazer commit direto na `main`. Conferir o GitHub Actions e o catálogo publicado. O Ney pediu **sem PR**.
6. Marcar o lote como feito neste arquivo (ou removê-lo da lista).

## Como rodar o build

No Ubuntu/Debian: `sudo apt-get install -y python3-gdal python3-fonttools python3-brotli python3-cairo librsvg2-bin imagemagick` e `python3 src/build.py` (a saída vai para `dist/`, que o `.gitignore` já ignora). O build imprime milhares de avisos `swig/python detected a memory leak`; são inofensivos, filtre com `grep -v "memory leak"`.

Atenção: se o `python3` do sistema for mais novo que o do pacote `python3-gdal` (aconteceu com Python 3.13 contra 3.12), o import de `osgeo` falha. Use o binário certo, como `python3.12 src/build.py`.

Para conferir visualmente, converta os SVGs de `dist/svg/{line,filled,duotone}/<nome>.svg` com `rsvg-convert -w 96 -h 96 -b white` e monte uma folha com `montage` (ImageMagick). Olhe os **três estilos** de cada ícone antes de publicar.

Verificação de segurança dos códigos da fonte: antes de commitar, compare `dist/fonts/README.txt` com o de antes do lote. Todas as linhas antigas devem continuar idênticas, e só devem aparecer linhas novas no fim. Compare também os SVGs antigos (`cmp`): nenhum ícone publicado pode mudar sem intenção.

## Regras de construção (do README)

- Canvas 24 x 24, `viewBox="0 0 24 24"`, grade de 1 unidade.
- Área de desenho 18 x 18, de (3,3) a (21,21). É um guia: curvas e formas estreitas podem passar um pouco para equilíbrio óptico.
- Traço de 1,8 com pontas e junções arredondadas (o build aplica; os paths só descrevem a linha central).
- Três estilos por ícone, todos gerados pelo build a partir do mesmo par de paths: **Line** (traços), **Filled** (silhueta sólida com detalhes recortados) e **Duotone** (preenchimento secundário a 26% de opacidade).

## Como funciona cada entrada em `icons.py`

Cada ícone é `(nome, palavras-chave, corpo, detalhe)`:

- **corpo**: silhueta **fechada** (termina em `Z`). Vira o preenchimento no Filled e o fundo a 26% no Duotone.
- **detalhe**: traços internos, abertos ou fechados. No Filled viram recortes; no Line e no Duotone viram traço.
- Helpers disponíveis: `box(l,t,r,b,raio)`, `circle(x,y,r)`, `disc` (círculo 9 de raio centrado), `card`, `panel`. Em lotes novos, os helpers `person`, `bubble`, `bell_body`, `handset` e `lens` já existem e podem ser reaproveitados.
- Nome em kebab-case curto, em inglês. Palavras-chave: sinônimos que alguém digitaria na busca do catálogo.
- Use as categorias existentes (Navigation, Files, Communication, Media, Organization, System, Transportation, Food, Animals, Text Formatting, Devices, Design, Code, Lifestyle, Social). Categorias novas (Commerce, Places, People, Home, Sports) só onde o lote abaixo diz "nova".

## Decisões de estilo já tomadas

- Símbolos que o Material desenha soltos (close, add, remove, more, undo, redo, setas, play) vão **dentro do `disc`**, como as setas e chevrons do Baroni. Por isso `cancel`, `add-circle`, `remove-circle`, `arrow-back-ios` e `check` não viraram ícones à parte.
- Sinais de "desligado" (visibility-off, bell-off, mail-off) usam uma diagonal `M3.5 3.5 L20.5 20.5` sobre o ícone base. No Filled ela aparece como corte.
- Pontos e marcas minúsculas são desenhados com um traço de comprimento 0,2 (por exemplo `M12 7.6 V7.8`), que o traço arredondado transforma em ponto.
- **Controles vazios** (radio, checkbox-blank) ficam como corpo fechado e detalhe vazio `''`: o Line mostra o contorno e o Filled mostra a forma cheia. O Ney revisou isso e preferiu assim, então não tente "corrigir" o Filled desses dois.
- **Meio-estrela** (`star-half`): metade esquerda sólida como corpo e a metade direita como pontos (traços de 0,2) sobre o contorno da estrela. Use a mesma ideia para outros ícones de "metade".
- `search` não leva risco de brilho dentro da lente. Mantenha ícones simples: evite detalhes menores que 1 unidade.
- Ícones com dois objetos (chats, contacts, users) evitam sobreposição: encaixe as formas lado a lado ou separe com folga de pelo menos 1,5 unidade para não fecharem no Filled.
- Nomes de conceitos do Material que colidem com nomes existentes precisam de outro nome. Exemplo: o lote 4 traz `radio` (rádio de transmissão) mas `radio` já é o botão de opção; use `radio-broadcast`.

## Duplicatas: o que já existe

Antes de desenhar, pule ou renomeie o que já foi feito (por nome ou por desenho). Casos conhecidos dos lotes abaixo:

- Lote 5: `insert-link` duplica `link` (lote 1/3). `add-comment` pode ser `chat` com `+`.
- Lote 6: `attachment` duplica `attach`. `file-copy` duplica `duplicate`. `backup` e `restore` podem reaproveitar `cloud` e `history`. `delete-forever` pode ser `delete` com um `x`.
- Lote 7: `battery-alert`, `battery-charging-full` são variantes de `battery`. `computer` duplica `monitor` ou `laptop`. A televisão e o fone com microfone já entraram como `television` e `headset`. `screen-rotation` segue pendente.
- Lote 9: `directions-run` e `directions-walk` entram na categoria nova Places. `navigation` duplica `compass` e `location` em parte: desenhe uma seta de navegação (cursor) e dê outro nome se preciso.
- Lote 10: `verified` duplica `shield` (com check) em parte. `account-box` duplica `profile`.
- Todos: `map`, `store`, `star-half` etc. checar com o `grep` do passo 1.

Quando houver dúvida, é melhor ter um ícone a menos do que dois iguais.

## Lotes complementares concluídos

- `sixth_batch` (16 ícones): Design ganhou 8 ícones de gráficos, pintura e alinhamento. Devices ganhou 8 ícones de conectividade, armazenamento, áudio, televisão e tema escuro.
- `seventh_batch` (12 formatos): SRT, VTT, ICS, EML, GO, RS, KT, VUE, WASM, DEB, RPM e MIDI.

## Lotes concluídos do plano Material

- Lote 4, Player e mídia (`media_batch`): 25 ícones publicados em `dbad829b67f8d99b2b4e4cae9f8fc048a3481049`. Os conceitos `stop-circle`, `pause-circle`, `volume-mute`, `subtitles` e `videocam` já estão representados por `stop`, `pause`, `volume-off`, `captions` e `video-call`. O rádio de transmissão entrou como `radio-broadcast`.

- Lote 5, Editor de texto e gráficos: 21 ícones em `editor_batch`. `link`, `align-top` e `align-middle` já estavam no catálogo (`6009f9a8ebaa1d4eacd93fd09bda56be35430492`).
- Lote 6, Arquivos e nuvem: 24 ícones em `files_batch`. `attach`, `duplicate`, `cloud-upload` e `history` cobrem os conceitos reaproveitados (`6009f9a8ebaa1d4eacd93fd09bda56be35430492`).
- Lote 7, Dispositivos e conectividade: 20 ícones em `device_batch`. `gps-fixed` cobre `my-location`, e `monitor` e `laptop` cobrem `computer` (`6009f9a8ebaa1d4eacd93fd09bda56be35430492`).

- Lote 8, Comércio e finanças: 28 ícones em `commerce_batch`, incluindo `pix` (`ab34898f895ada01fa64fdfaa10644777efd96bb`).
- Lote 9, Mapas, lugares e mobilidade: 30 ícones em `places_batch`. `navigation-arrow` cobre `navigation` e `near-me` (`ab34898f895ada01fa64fdfaa10644777efd96bb`).

- Lote 10, Pessoas, acessibilidade e emoções: 25 ícones em `people_batch`. `shield` e `profile` já cobrem `verified` e `account-box` (`fb16f92baaab9885af69315d1937b6476eec1364`).
- Lote 11, Casa e clima: 25 ícones em `home_batch`. `dark-mode` já cobre `nightlight` (`fb16f92baaab9885af69315d1937b6476eec1364`).
- Lote 12, Esportes e lazer: 23 ícones em `sports_batch` (`fb16f92baaab9885af69315d1937b6476eec1364`).

- Lote 13, Agenda e produtividade: 30 ícones em `productivity_batch` (`052980cba8443a7acb3ff61c5b0317078a2aa137`).
- Lote 14, Segurança e privacidade: 26 ícones em `security_batch` (`052980cba8443a7acb3ff61c5b0317078a2aa137`).

- Lote 15, Análises e modos de visualização: 27 ícones em `analytics_batch` (`3e6af04454118c15fa0b0af8c8d80d83f045ac0f`).
- Lote 16, Mensagens, chamadas e e-mail: 25 ícones em `messages_batch` (`3e6af04454118c15fa0b0af8c8d80d83f045ac0f`).
- Revisão do Pix: recortes em V e contorno ajustados de acordo com a imagem de referência (`3e6af04454118c15fa0b0af8c8d80d83f045ac0f`).

- Lote 17, Veículos, transporte e logística: 24 ícones em `transport_detail_batch` (`1e53259491f2fcbee38f1b0bd6f5b0319734fc7f`).
- Lote 18, Ferramentas de edição e layout: 29 ícones em `border_batch` (`1e53259491f2fcbee38f1b0bd6f5b0319734fc7f`).

- Revisão visual de `attach`, `search`, `document`, `clock`, `heart`, `shopping-bag` e `flag`. Inclusão de `tune` e `fire` em `reference_batch` (`68d8d8a67855b2fa8b7139f31f5aa4ae6d291501`).
- Lote 19, Saúde, higiene e atendimento: 22 ícones em `health_batch` (`68d8d8a67855b2fa8b7139f31f5aa4ae6d291501`).
- Lote 20, Alimentação, bebidas e cozinha: 23 ícones em `dining_batch` (`68d8d8a67855b2fa8b7139f31f5aa4ae6d291501`).

- Lote 21, Fotografia, captura e vídeo: 24 ícones em `camera_batch` (`4b0a2499b88eb05c274e69d2c51f28d5e135e140`).
- Lote 22, Lugares, edifícios e infraestrutura: 24 ícones em `places_detail_batch` (`4b0a2499b88eb05c274e69d2c51f28d5e135e140`).
- Lote 23, Dispositivos, acessórios e conectividade: 25 ícones em `hardware_batch` (`4b0a2499b88eb05c274e69d2c51f28d5e135e140`).

- Lote 24, Navegação, movimentação e ações de interface: 23 ícones em `navigation_detail_batch` (`7b773229c31773f433e1960f53526a363edbc559`).
- Lote 25, Edição de código, dados e ferramentas: 25 ícones em `code_detail_batch` (`7b773229c31773f433e1960f53526a363edbc559`).

- Lote 26, Natureza, energia e clima: 24 ícones em `nature_batch` (`9b07887fcabe08e542cb2a2a1e5141c11b927d21`).
- Lote 27, Gerenciamento de arquivos, área de transferência e favoritos: 25 ícones em `file_detail_batch` (`9b07887fcabe08e542cb2a2a1e5141c11b927d21`).
- Lote 28, Comércio e meios de pagamento: 23 ícones em `commerce_detail_batch` (`9b07887fcabe08e542cb2a2a1e5141c11b927d21`).
- Lote 29, Gestos, acessibilidade e interação: 24 ícones em `gesture_batch` (`9b07887fcabe08e542cb2a2a1e5141c11b927d21`).

- Lote 30, Sinalização, restrições e segurança em espaços: 20 ícones em `signage_batch` (`4df61d4d1e966e8fd79ca8c5c0821f01534c8168`).
- Lote 31, Configurações de dispositivos e preferências: 21 ícones em `settings_detail_batch` (`4df61d4d1e966e8fd79ca8c5c0821f01534c8168`).
- Lote 32, Esportes e atividades ao ar livre: 17 ícones em `sport_detail_batch` (`4df61d4d1e966e8fd79ca8c5c0821f01534c8168`).
- Lote 33, Casa, mobiliário e acabamentos: 20 ícones em `home_detail_batch` (`4df61d4d1e966e8fd79ca8c5c0821f01534c8168`).

- Lote 34, Edição, inclusão e organização: 25 ícones em `editor_action_batch` (`2f20253e41043a1770e0f53f012cdab88db121c7`).
- Lote 35, Perfis, grupos e reações: 23 ícones em `social_detail_batch` (`2f20253e41043a1770e0f53f012cdab88db121c7`).
- Lote 36, Educação, leitura e tipografia: 20 ícones em `education_batch` (`2f20253e41043a1770e0f53f012cdab88db121c7`).
- Lote 37, Viagem, eventos e hospitalidade: 19 ícones em `travel_services_batch` (`2f20253e41043a1770e0f53f012cdab88db121c7`).

## Lotes pendentes

- Continuar a comparação com a referência Material Icons, priorizando conceitos sem equivalente no catálogo e registrando as lacunas por categoria.

## Observações finais

- Ignorar a coluna "categoria" dos lotes quando um ícone encaixar melhor numa categoria existente. Só criar categoria nova quando o lote disser "nova" e houver pelo menos 20 ícones.
- Detalhe local: o Material tem um ícone `pix`; para um público brasileiro vale desenhar um (losango com setas curvas) no lote 8.
- Ao fim de cada lote, anotar neste arquivo qual commit o publicou e quantos ícones foram feitos de fato.

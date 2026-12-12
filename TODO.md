# TODO: próximos lotes de ícones

Meta do Ney: o Baroni Icons deve cobrir os ícones do [Material Icons](https://github.com/google/material-design-icons) do Google, desenhados no estilo próprio do Baroni (nunca copiar os desenhos do Material). A lista de cobertura vem das pastas `src/<categoria>` desse repositório. O relatório de lacunas completo está no CSV `lacunas-material-icons.csv` da pasta de arquivos do projeto no Claude, e o resumo na seção "Estado atual" abaixo.

## Estado atual

- Lotes 1 a 3 publicados na `main`: `third_batch` (30), `fourth_batch` (31) e `fifth_batch` (26). Esses lotes levaram a biblioteca a 326 ícones.
- A biblioteca tem 354 ícones: 243 de interface e 111 formatos de arquivo. Os lotes complementares `sixth_batch` e `seventh_batch` acrescentaram 28 ícones no commit `443c4db7b00cd012944d40d6f4fbc9f023240c1a`.
- Cobertura do Material clássico (2.209 ícones): cerca de 7,5% antes do lote 1. Depois dos 12 lotes planejados, 351 conceitos a mais.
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

- Lote 4: `stop-circle` e `pause-circle` duplicam `stop` e `pause` (já dentro de disco). `volume-mute` duplica `volume-off`. `radio`: ver acima.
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

## Lotes pendentes

## Lote 4: Player e mídia

Categoria: Media. Quantidade proposta: 30.

Ícones (nomes do Material, só como referência de conceito; usar kebab-case curto no Baroni):

fast-forward, fast-rewind, skip-previous, replay, shuffle, repeat-one, playlist-add, playlist-play, queue-music, album, radio, equalizer, videocam, videocam-off, mic-off, volume-down, volume-mute, subtitles, speed, picture-in-picture, cast, airplay, library-music, hd, slow-motion-video, podcasts, lyrics, music-off, stop-circle, pause-circle

## Lote 5: Editor de texto e gráficos

Categoria: Text Formatting, Design. Ainda há 24 propostas neste lote.

Ícones (nomes do Material, só como referência de conceito; usar kebab-case curto no Baroni):

format-list-bulleted, format-align-justify, format-indent-increase, format-indent-decrease, format-line-spacing, text-fields, title, format-size, format-clear, format-color-text, highlight, subscript, superscript, wrap-text, horizontal-rule, table-chart, functions, notes, insert-link, add-comment, vertical-align-top, vertical-align-center, vertical-align-bottom, align-horizontal-left

## Lote 6: Arquivos e nuvem

Categoria: Files. Quantidade proposta: 28.

Ícones (nomes do Material, só como referência de conceito; usar kebab-case curto no Baroni):

cloud, cloud-upload, cloud-download, cloud-done, cloud-off, cloud-sync, create-new-folder, folder-shared, folder-copy, folder-delete, attachment, file-copy, note-add, upload-file, file-open, topic, newspaper, text-snippet, drive-file-move, drive-file-rename-outline, backup, restore, delete-forever, unarchive, move-to-inbox, file-present, find-in-page, snippet-folder

## Lote 7: Dispositivos e conectividade

Categoria: Devices, System. Ainda há 22 propostas neste lote.

Ícones (nomes do Material, só como referência de conceito; usar kebab-case curto no Baroni):

bluetooth-connected, bluetooth-disabled, wifi-off, signal-cellular-alt, airplanemode-active, battery-charging-full, battery-alert, brightness-high, brightness-low, screen-rotation, nfc, my-location, gps-fixed, data-usage, memory, computer, developer-board, widgets, screenshot, cable, lan, devices

## Lote 8: Comércio e finanças (com Pix)

Categoria: nova: Commerce. Quantidade proposta: 28.

Ícones (nomes do Material, só como referência de conceito; usar kebab-case curto no Baroni):

shopping-cart, add-shopping-cart, remove-shopping-cart, store, storefront, credit-card, payment, account-balance-wallet, account-balance, receipt, receipt-long, savings, paid, attach-money, euro, currency-pound, currency-yen, currency-bitcoin, pix, percent, discount, point-of-sale, loyalty, request-quote, price-check, currency-exchange, shopping-basket, local-mall

## Lote 9: Mapas, lugares e mobilidade

Categoria: Navigation, Transportation; nova: Places. Quantidade proposta: 31.

Ícones (nomes do Material, só como referência de conceito; usar kebab-case curto no Baroni):

map, directions, navigation, near-me, pin-drop, add-location, route, alt-route, local-hospital, local-pharmacy, local-parking, local-gas-station, local-grocery-store, hotel, atm, local-police, local-fire-department, local-library, museum, school, park, local-airport, local-taxi, subway, tram, two-wheeler, electric-scooter, directions-walk, directions-run, ev-station, electric-car

## Lote 10: Pessoas, acessibilidade e emoções

Categoria: Social; nova: People. Quantidade proposta: 27.

Ícones (nomes do Material, só como referência de conceito; usar kebab-case curto no Baroni):

accessibility, accessible, sentiment-dissatisfied, sentiment-neutral, sentiment-very-satisfied, sentiment-very-dissatisfied, mood-bad, face, child-care, elderly, pregnant-woman, family-restroom, man, woman, waving-hand, handshake, volunteer-activism, psychology, badge, verified, admin-panel-settings, manage-accounts, supervisor-account, account-box, person-off, sign-language, hearing

## Lote 11: Casa e clima

Categoria: Lifestyle; nova: Home. Quantidade proposta: 26.

Ícones (nomes do Material, só como referência de conceito; usar kebab-case curto no Baroni):

thermostat, ac-unit, lightbulb, filter-drama, thunderstorm, snowing, foggy, water-drop, air, storm, nightlight, bedtime, blinds, door-front, window, bed, shower, bathtub, kitchen, chair, table-restaurant, garage, doorbell, solar-power, electric-bolt, light

## Lote 12: Esportes e lazer

Categoria: Lifestyle; nova: Sports. Quantidade proposta: 23.

Ícones (nomes do Material, só como referência de conceito; usar kebab-case curto no Baroni):

sports-soccer, sports-basketball, sports-tennis, sports-volleyball, sports-football, sports-baseball, sports-golf, hiking, pool, spa, casino, celebration, festival, emoji-events, toys, piano, surfing, skateboarding, downhill-skiing, self-improvement, theater-comedy, local-movies, attractions

## Observações finais

- Ignorar a coluna "categoria" dos lotes quando um ícone encaixar melhor numa categoria existente. Só criar categoria nova quando o lote disser "nova" e houver pelo menos 20 ícones.
- Detalhe local: o Material tem um ícone `pix`; para um público brasileiro vale desenhar um (losango com setas curvas) no lote 8.
- Ao fim de cada lote, anotar neste arquivo qual commit o publicou e quantos ícones foram feitos de fato.

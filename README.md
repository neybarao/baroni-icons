# Baroni Icons

Biblioteca de ícones de interface de Ney Barão. [Abrir catálogo](https://neybarao.github.io/baroni-icons/).

36 desenhos em seis categorias, cada um com versões Linha, Preenchido e Duotone. A busca aceita nomes em inglês e palavras-chave em português. No catálogo, escolha o ícone e o tamanho para copiar o vetor no Figma ou baixar o SVG. O pacote de fontes inclui TTF, WOFF2, CSS e o mapa de caracteres. Exemplo com o CSS carregado:

```html
<span class="baroni-duotone" aria-hidden="true">folder</span>
```

## Construção e publicação

Cada entrada de `src/icons.py` define a silhueta e seus detalhes em uma grade 24 × 24. A área principal ocupa aproximadamente 18 unidades com ajustes ópticos, traço 1,8 e terminações arredondadas. O gerador usa as mesmas curvas nas três famílias. Para manter os códigos de fontes estáveis ao expandir, preserve a ordem dos ícones existentes ou fixe os códigos antes de reorganizar.

Em Debian/Ubuntu, instale `python3-gdal python3-fonttools python3-brotli python3-cairo`, execute `/usr/bin/python3 src/build.py` e sirva `dist/` em HTTP. O workflow de Pages refaz o catálogo, as fontes e os ZIPs a cada push em main.

# 🎨 Temas, idiomas e mods

[← Voltar](../../README.ptbr.md) · [English](../mods.md)

## 🎨 Temas

Um tema troca na hora as texturas, as letras e os ícones, sem sair do jogo. Escolha um em
*Configurações > Temas*; o **Original** está sempre lá.

Coloque cada tema em `/data/lighthouse/themes/`: um pacote de recursos alternativos (`.o2r`) ou uma pasta com
vários. Os pacotes de uma pasta são lidos em ordem alfabética, e o último vence. Temas novos aparecem na próxima
vez que o jogo abrir.

```
/data/lighthouse/themes/
├── Interface em HD.o2r       um tema
└── HD completo/              outro
    ├── 1-cenario.o2r
    └── 2-letras.o2r
```

O fundo da pausa é uma foto: ele muda quando você volta ao jogo.

## 🌎 Idiomas

O idioma do jogo acompanha o do console quando há um pacote instalado para ele, até que você escolha um em
*Configurações > Geral > Idiomas*. Os pacotes vão em `/data/lighthouse/mods/~lang/`.

O Lighthouse recusa pacotes do formato antigo (langinfo versão 1). O
[`ps5/tools/convert-langpack.py`](../../ps5/tools/convert-langpack.py) atualiza um deles. A licença de um pacote
é do autor, então nenhum está incluído aqui.

Os idiomas do menu ficam em [`ps5/lang`](../../ps5/lang), um arquivo JSON para cada: o texto em inglês e a
tradução.

## 🧰 Mods

Os mods e os diálogos personalizados do Lighthouse funcionam como no original
([guias em inglês](https://github.com/HarbourMasters/Lighthouse/tree/main/docs/modding)). No console, eles vão em
`/data/lighthouse/mods/`.

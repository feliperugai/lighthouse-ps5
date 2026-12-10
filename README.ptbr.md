# Lighthouse para PlayStation 5

[English](README.md) | **Português (Brasil)**

Port não oficial do **[Lighthouse](https://github.com/HarbourMasters/Lighthouse)**, o port de
*Banjo-Kazooie* (Nintendo 64) para PC feito pelo HarbourMasters, para rodar de forma nativa em um
PS5 desbloqueado.

> **Upstream: [HarbourMasters/Lighthouse](https://github.com/HarbourMasters/Lighthouse)**
>
> O jogo é o Lighthouse. Todo o trabalho de levar Banjo-Kazooie para plataformas modernas
> (widescreen, taxa de quadros, melhorias, randomizer, mods) é da equipe dele: Malkierian, JeodC,
> Caladius, aMannus e demais contribuidores. Este repositório só acrescenta o que falta para ele
> rodar no PS5. Não é um projeto do HarbourMasters: problemas daqui não devem ser levados a eles.

**Nenhum dado do jogo está incluído.** É preciso ter a sua própria cópia de Banjo-Kazooie de
Nintendo 64.

## Situação

**Em desenvolvimento. Já compila, mas ainda não foi aberto em um console.**

| Etapa | Estado |
| --- | --- |
| Estrutura do repositório e ambiente de compilação | Pronta |
| Renderizador Vulkan no motor do Lighthouse | Compila |
| Compilar e empacotar o título | Pronto |
| Abrir no console | A fazer |
| Converter a ROM no console | A fazer |
| Controle, som e saves | A fazer |
| Botões do PlayStation nos textos, temas, campo de visão | Prontos, vistos só no PC |

## Como o upstream é usado

O código do Lighthouse não é copiado para cá. Ele entra como submódulo em `vendor/lighthouse`,
preso a uma revisão, com os submódulos dele (o motor, libultraship, e o conversor da ROM, Torch).
As mudanças para o PS5 ficam separadas, como patches:

| Caminho | O que é |
| --- | --- |
| `vendor/lighthouse` | O Lighthouse original (upstream), sem alterações gravadas |
| `ps5/patches/lighthouse.patch` | O que muda no Lighthouse |
| `ps5/patches/libultraship.patch` | O que muda no motor, principalmente o renderizador Vulkan |
| `ps5/patches/torch.patch` | O que muda no conversor da ROM |
| `ps5/src`, `ps5/sdl` | A camada do console: vídeo, controle, som e arquivos |
| `ps5/tools` | Os scripts de compilação e empacotamento |

Para atualizar o upstream: mover `vendor/lighthouse` para a nova revisão, reaplicar os patches com
`ps5/tools/setup-source.sh` e corrigir o que não encaixar.

## Idiomas e mods

Os mods, os diálogos personalizados e os pacotes de idioma do Lighthouse funcionam como no original
([guias em inglês](https://github.com/HarbourMasters/Lighthouse/tree/main/docs/modding)): os mods
vão em `/data/lighthouse/mods/` no console, e os pacotes de idioma em `/data/lighthouse/mods/~lang/`.

O idioma do jogo acompanha o do console quando há um pacote instalado para ele, até que um seja
escolhido no menu (Settings > General > Languages). O menu do Lighthouse também está em português (`ps5/lang/`). Ainda
não testado em um console.

Os **temas** (Configurações > Temas) trocam as texturas, as letras e os ícones sem sair do jogo: coloque
um `.o2r` de recursos alternativos, ou uma pasta com vários, em `/data/lighthouse/themes/`.

O Lighthouse recusa pacotes do formato antigo (langinfo versão 1). O `ps5/tools/convert-langpack.py`
atualiza um deles; a licença do pacote é do autor, então nenhum está incluído aqui.

## Compilar

Em Linux x86-64 (um contêiner serve), com `cmake`, `ninja`, `git`, `g++`, `python3` (com Pillow e
numpy) e os cabeçalhos da zlib:

```sh
git submodule update --init --recursive
ps5/tools/build.sh                  # eboot.bin, em dist/PPSA99464/
ps5/tools/assets.sh                 # lighthouse.o2r e as receitas do conversor da ROM
python3 ps5/art/make-title-art.py   # o ícone e o fundo, antes do build.sh
```

`PS5_STACK` (padrão `.deps/stack`) é uma pasta com o ferramental do PS5: `llvm/` (LLVM 18),
`ps5-payload-sdk/` e `PS5_Vulkan/` (com o RADV compilado), todos de mihawk-99 menos o LLVM, mais
`vulkan-headers/` e `zlib/include/`. Os três primeiros vêm prontos na pasta `deps/` da release do
[longshot-oberon](https://github.com/rimidalv333/longshot-oberon); nela, crie os atalhos de
`llvm/bin/clang` como `clang++`, `clang-cpp` e `llvm-clang++`, de `llvm-ar` como `llvm-ranlib` e de
`llvm-objcopy` como `llvm-strip`.

## ROMs aceitas

As mesmas do Lighthouse, em formato `.z64`:

| Versão | SHA-1 |
| --- | --- |
| Americana 1.0 | `1fe1632098865f639e22c11b9a81ee8f29c75d7a` |
| Americana 1.1 | `ded6ee166e740ad1bc810fd678a84b48e245ab80` |
| Japonesa | `90726d7e7cd5bf6cdfd38f45c9acbf4d45bd9fd8` |
| Europeia | `bb359a75941df74bf7290212c89fbc6e2c5601fe` |

## Créditos

- **[HarbourMasters/Lighthouse](https://github.com/HarbourMasters/Lighthouse)**: o jogo (upstream),
  sobre a descompilação de Banjo-Kazooie.
- [libultraship](https://github.com/Kenix3/libultraship) (Kenix3 e contribuidores) e
  [Torch](https://github.com/HarbourMasters/Torch): o motor e o conversor da ROM.
- [damiantw/PS5_Shipwright](https://github.com/damiantw/PS5_Shipwright): a camada do PS5 e o Vulkan
  no motor, que este port adapta.
- [griches/PS5_Ghostship](https://github.com/griches/PS5_Ghostship) (Gary Riches): a origem dessa camada.
- [mihawk-99](https://github.com/mihawk-99) (Mihawk): PS5_Vulkan, PS5_Mesa e PS5_PayloadSDK.
- [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk) (John Törnblom).

## Licença

GPL-3.0 para o conjunto e para o título compilado; cada arquivo mantém a licença de origem. Ver
[`LICENSING.md`](LICENSING.md). O código próprio do Lighthouse é CC0 1.0.

Banjo-Kazooie é marca da Microsoft/Rare. Este projeto não tem ligação com Microsoft, Rare,
Nintendo, Sony ou HarbourMasters.

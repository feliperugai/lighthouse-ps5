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

**Em desenvolvimento. Ainda não roda no console.**

| Etapa | Estado |
| --- | --- |
| Estrutura do repositório e ambiente de compilação | Pronta |
| Renderizador Vulkan no motor do Lighthouse | Em andamento |
| Compilar e empacotar o título | A fazer |
| Abrir no console | A fazer |
| Converter a ROM no console | A fazer |
| Controle, som e saves | A fazer |
| Botões do PlayStation nos textos do jogo | A fazer |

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

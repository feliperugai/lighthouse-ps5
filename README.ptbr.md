<div align="center">

<img src="docs/images/banner.png" alt="Lighthouse para PlayStation 5" width="100%">

**Banjo-Kazooie rodando de forma nativa em um PS5 desbloqueado.** 🐻🐦

[English](README.md) · **Português (Brasil)**

[Instalar](docs/pt-br/instalar.md) · [Recursos](docs/pt-br/recursos.md) · [DualSense](docs/pt-br/dualsense.md) · [Temas e idiomas](docs/pt-br/mods.md) · [Compilar](docs/pt-br/compilar.md)

</div>

> [!IMPORTANT]
> **Upstream: [HarbourMasters/Lighthouse](https://github.com/HarbourMasters/Lighthouse).** O jogo é o
> Lighthouse: todo o trabalho de levar Banjo-Kazooie para plataformas modernas é da equipe dele (Malkierian,
> JeodC, Caladius, aMannus e demais contribuidores). Este é um port não oficial, que só acrescenta o que falta
> para rodar no PS5. Problemas daqui não devem ser levados a eles.

> [!NOTE]
> **Nenhum dado do jogo está incluído.** É preciso ter a sua própria cópia de Banjo-Kazooie de Nintendo 64.

## 📸 Como fica

| | |
| :---: | :---: |
| ![Spiral Mountain](docs/images/level.jpg) | ![Escolha de jogo, com os botões do PlayStation](docs/images/select-pt.jpg) |
| **A casa do Banjo** | **Botões do PlayStation nos textos do jogo** |
| ![O menu](docs/images/menu-pt.jpg) | ![A primeira abertura](docs/images/first-pt.jpg) |
| **O menu, de madeira e mel** | **A primeira abertura** |

<sub>Imagens da versão de PC, com as texturas originais do jogo.</sub>

## ✨ O que este port acrescenta

| | |
| --- | --- |
| 🚀 **4K nativo** | Renderizador Vulkan: cerca de 60 quadros por segundo em 4K na primeira abertura |
| 🎮 **Botões do PlayStation** | As falas mostram ✕ e L2 em vez de A e Z, e acompanham a sua configuração |
| 🍯 **Um menu próprio** | Madeira, mel e favos, feito para o controle, com um card que explica cada opção |
| 🎨 **Temas** | Troque texturas, letras e ícones sem sair do jogo |
| 💡 **DualSense** | Luz, gatilhos adaptáveis, som no controle, giroscópio e vibração fina |
| 🌎 **Idiomas** | Acompanha o idioma do console; o menu também está em português |
| 🔭 **Extras** | Campo de visão de 80% a 150% e transições mais rápidas |

Além de tudo o que o Lighthouse já tem: widescreen, melhorias, randomizer e mods.
Veja [todos os recursos](docs/pt-br/recursos.md) e [o que mudou em cada versão](CHANGELOG.md) (em inglês).

## 🧩 Situação

Funciona: a primeira abertura em um console foi em 10 de dezembro de 2026, em um PS5 Slim.

| | Estado |
| --- | --- |
| Abrir, converter a ROM, imagem em 4K | ✅ Visto no console |
| Português, pelo idioma do console | ✅ Visto no console |
| DualSense: L2 mais pesado, luz conforme a vida, som de dano, sininhos | ✅ Testado no controle |
| DualSense: o restante (giroscópio, vibração fina, outros efeitos) | 🧪 Ainda não testado em um controle |
| O menu: controle, card de descrição | ✅ Visto no console |
| Transição de quebra-cabeça ao pular a abertura | ✅ Visto no console |
| Botões do PlayStation nas falas, linhas de fala que sobem | ✅ Visto no console |
| Campo de visão, transições mais rápidas | ✅ Visto no console |
| Temas | 🖥️ Visto só no PC |

## ⚡ Começo rápido

1. Baixe o título em [Releases](../../releases) ou [compile](docs/pt-br/compilar.md).
2. Copie a pasta `PPSA99464` para `/data/homebrew/` no console.
3. Copie a sua ROM `.z64` para `/data/lighthouse/`.
4. Abra o jogo. Na primeira vez, ele converte a ROM em cerca de um minuto.

Aperte o **touchpad** para abrir o menu. Os detalhes estão em [Instalar](docs/pt-br/instalar.md).

## 🙏 Créditos

- **[HarbourMasters/Lighthouse](https://github.com/HarbourMasters/Lighthouse)**: o jogo (upstream),
  sobre a descompilação de Banjo-Kazooie.
- [libultraship](https://github.com/Kenix3/libultraship) (Kenix3 e contribuidores) e
  [Torch](https://github.com/HarbourMasters/Torch): o motor e o conversor da ROM.
- [damiantw/PS5_Shipwright](https://github.com/damiantw/PS5_Shipwright): a camada do PS5 e o Vulkan
  no motor, que este port adapta.
- [griches/PS5_Ghostship](https://github.com/griches/PS5_Ghostship) (Gary Riches): a origem dessa camada.
- [mihawk-99](https://github.com/mihawk-99) (Mihawk): PS5_Vulkan, PS5_Mesa e PS5_PayloadSDK.
- [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk) (John Törnblom).
- [Ícones de botões do Kenney](https://github.com/tanuki-billie/kenney-input-prompts) (CC0) e a fonte
  [Grandstander](https://github.com/Etcetera-Type-Co/Grandstander) (SIL OFL 1.1).

## ⚖️ Licença

GPL-3.0 para o conjunto e para o título compilado; cada arquivo mantém a licença de origem. Ver
[`LICENSING.md`](LICENSING.md). O código próprio do Lighthouse é CC0 1.0.

Banjo-Kazooie é marca da Microsoft/Rare. Este projeto não tem ligação com Microsoft, Rare,
Nintendo, Sony ou HarbourMasters.

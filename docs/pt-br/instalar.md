# 📦 Instalar

[← Voltar](../../README.ptbr.md) · [English](../install.md)

## O que é preciso

- Um PS5 desbloqueado que abra títulos de `/data/homebrew`, por exemplo com o
  [ShadowMount+](https://github.com/drakmor/ShadowMountPlus). Testado em um PS5 Slim, firmware 13.20.
- Uma conexão FTP com ele.
- O título, das [Releases](../../../../releases) ou [compilado](compilar.md): a pasta `PPSA99464`, com cerca de 68 MB.
- A sua própria ROM de Banjo-Kazooie.

## Passo a passo

1. Copie a pasta `PPSA99464` para `/data/homebrew/`.
2. Crie `/data/lighthouse/` e copie a ROM para lá. O nome não importa, desde que termine em `.z64`.
3. Espere o jogo aparecer na tela inicial e abra.
4. Responda **✕ Sim** quando ele disser que encontrou uma ROM. A conversão leva cerca de um minuto, só na
   primeira vez.

## Onde fica cada coisa

| No console | O que é |
| --- | --- |
| `/data/homebrew/PPSA99464/` | O programa do jogo. Substitua para atualizar |
| `/data/lighthouse/` | Tudo o que é seu: ROM, saves e configurações. As atualizações não mexem aqui |
| `/data/lighthouse/saves/` | Saves |
| `/data/lighthouse/mods/` | Mods; os pacotes de idioma ficam em `mods/~lang/` |
| `/data/lighthouse/themes/` | [Temas](mods.md) |
| `/data/lighthouse/logs/Lighthouse.log` | O registro, para quando algo der errado |

## ROMs aceitas

As mesmas do Lighthouse, em formato `.z64`:

| Versão | SHA-1 |
| --- | --- |
| Americana 1.0 | `1fe1632098865f639e22c11b9a81ee8f29c75d7a` |
| Americana 1.1 | `ded6ee166e740ad1bc810fd678a84b48e245ab80` |
| Japonesa | `90726d7e7cd5bf6cdfd38f45c9acbf4d45bd9fd8` |
| Europeia | `bb359a75941df74bf7290212c89fbc6e2c5601fe` |

## Se algo der errado

| O que acontece | O que fazer |
| --- | --- |
| Não encontra a ROM | Confira se ela está em `/data/lighthouse/` e termina em `.z64` |
| Engasga em lugares novos | Os shaders estão sendo preparados; eles ficam guardados para a próxima vez |
| Fechou ao usar um recurso do DualSense | Abra de novo: [esse recurso fica desligado](dualsense.md#-se-o-jogo-fechar) |

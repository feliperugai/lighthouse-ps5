# 🔨 Compilar

[← Voltar](../../README.ptbr.md) · [English](../building.md)

Com o [Docker](https://docs.docker.com/get-docker/), e mais nada para preparar:

```sh
./build.sh            # o título, em dist/PPSA99464/
./build.sh --zip      # e o ZIP da release
./build.sh --clean    # esquece o que já foi compilado
```

Funciona no Mac, no Linux e no Windows com WSL; em um Mac com chip Apple deve funcionar, mas devagar (não foi
testado). A primeira vez baixa cerca de 1,5 GB e levou pouco mais de meia hora em um Mac Intel; depois, só o que
mudou é compilado.

O compilador vem da [release oficial do LLVM](https://github.com/llvm/llvm-project/releases/tag/llvmorg-18.1.8). O
SDK e o driver do PS5, de mihawk-99, vêm já compilados da release
[`ps5-toolchain-1`](../../../../releases/tag/ps5-toolchain-1) deste repositório; o `SOURCES.md` dela diz a partir de
quê. Enquanto este repositório for privado, esse download precisa do [GitHub CLI](https://cli.github.com) conectado.

## 🧰 Sem o Docker

Em Linux x86-64, com `cmake`, `ninja`, `git`, `g++`, `python3` (com Pillow e
numpy) e os cabeçalhos da zlib:

```sh
git submodule update --init --recursive
python3 ps5/art/make-title-art.py   # prepara o ícone e os fundos 4K de ps5/art/title/
ps5/tools/build.sh                  # eboot.bin, em dist/PPSA99464/
ps5/tools/assets.sh                 # lighthouse.o2r e as receitas do conversor da ROM
```

`PS5_STACK` (padrão `.deps/stack`) é uma pasta com o ferramental do PS5: `llvm/` (LLVM 18),
`ps5-payload-sdk/` e `PS5_Vulkan/` (com o RADV compilado), todos de mihawk-99 menos o LLVM, mais
`vulkan-headers/` e `zlib/include/`. O [`docker/Dockerfile`](../../docker/Dockerfile) mostra como montá-la.

## 🧭 Como o upstream é usado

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

## 🏷️ Versões

Uma versão é `MAIOR.MENOR.CORREÇÃO`: correções aumentam o último número, recursos novos o do meio, e a 1.0.0 fica
para quando estiver estável. O mesmo número vai em `contentVersion` de `ps5/sce_sys/param.json` (0.1.0 é
`00.001.000`), que o jogo mostra, no [`CHANGELOG.md`](../../CHANGELOG.md) e na etiqueta (`v0.1.0`). Compile a release a partir de um
commit limpo: `build_id.txt` não pode dizer `-dirty`.

## ⬆️ Atualizar o upstream

Para atualizar: mover `vendor/lighthouse` para a nova revisão, reaplicar os patches com
`ps5/tools/setup-source.sh` e corrigir o que não encaixar.

## 🖥️ Testar no PC

Compile o `vendor/lighthouse` como no original, com `-DLIGHTHOUSE_PS5_PREVIEW=1` nas opções de C e de C++. A
versão de PC passa a ter o que este port acrescenta para quem joga, sem precisar de um console. O que seria
enviado a um DualSense vai para o registro.

Depois de mudar algo em `vendor/lighthouse`, grave nos patches com `ps5/tools/setup-source.sh --save`.

# 🔨 Compilar

[← Voltar](../../README.ptbr.md) · [English](../building.md)

Em Linux x86-64 (um contêiner serve), com `cmake`, `ninja`, `git`, `g++`, `python3` (com Pillow e
numpy) e os cabeçalhos da zlib:

```sh
git submodule update --init --recursive
python3 ps5/art/make-title-art.py   # prepara o ícone e os fundos 4K de ps5/art/title/
ps5/tools/build.sh                  # eboot.bin, em dist/PPSA99464/
ps5/tools/assets.sh                 # lighthouse.o2r e as receitas do conversor da ROM
```

`PS5_STACK` (padrão `.deps/stack`) é uma pasta com o ferramental do PS5: `llvm/` (LLVM 18),
`ps5-payload-sdk/` e `PS5_Vulkan/` (com o RADV compilado), todos de mihawk-99 menos o LLVM, mais
`vulkan-headers/` e `zlib/include/`. Os três primeiros vêm prontos na pasta `deps/` da release do
[longshot-oberon](https://github.com/rimidalv333/longshot-oberon); nela, crie os atalhos de
`llvm/bin/clang` como `clang++`, `clang-cpp` e `llvm-clang++`, de `llvm-ar` como `llvm-ranlib` e de
`llvm-objcopy` como `llvm-strip`.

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

Para atualizar o upstream: mover `vendor/lighthouse` para a nova revisão, reaplicar os patches com
`ps5/tools/setup-source.sh` e corrigir o que não encaixar.

## 🖥️ Testar no PC

Compile o `vendor/lighthouse` como no original, com `-DLIGHTHOUSE_PS5_PREVIEW=1` nas opções de C e de C++. A
versão de PC passa a ter o que este port acrescenta para quem joga, sem precisar de um console. O que seria
enviado a um DualSense vai para o registro.

Depois de mudar algo em `vendor/lighthouse`, grave nos patches com `ps5/tools/setup-source.sh --save`.

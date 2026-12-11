# 💡 DualSense

[← Voltar](../../README.ptbr.md) · [English](../dualsense.md)

> [!NOTE]
> Testados em um controle de verdade: o L2 mais pesado, a luz conforme a vida, e o som de dano e os sininhos no
> controle.
> O restante ainda não foi testado.

<img src="../images/dualsense-pt.jpg" alt="A página do DualSense no menu" width="720">

Tudo fica em *Configurações > DualSense*, cada item com a sua opção.

| | O que faz | De início |
| --- | --- | :---: |
| 💡 **Luz** | Mostra a vida do Banjo e pisca quando você encontra algo | Ligada |
| 🎯 **Gatilhos adaptáveis** | O L2 fica firme para agachar; ovos e voo são sentidos nos dois | Ligados |
| 🔔 **Som no controle** | Um sininho para notas, Jiggies e outros achados | Ligado |
| 🧭 **Giroscópio** | Em primeira pessoa, a visão acompanha o controle | Ligado |
| 👣 **Vibração fina** | Passos, quedas e golpes | Desligada |

## 🌈 O que a luz quer dizer

| Cor | Quando |
| --- | --- |
| 🟢 Verde | A vida está boa |
| 🟠 Laranja | A vida está baixando |
| 🔴 Vermelho, pulsando | Quase sem vida |
| 🔵 Azul | Debaixo d'água |
| 🟡 Dourado | Wonderwing, ou um Jiggy recém-encontrado |
| 🟣 Roxo | Uma Mumbo Token recém-encontrada |

Cada Jinjo pisca na sua própria cor.

## Bom saber

- Os sininhos são feitos pelo port, e não tirados do jogo, que continua com os sons dele na TV.
- Com a **mira de ovos** (*Melhorias > Banjo-Tooie*), o giroscópio também mira os ovos.
- A **vibração fina é experimental** e substitui a vibração do jogo enquanto está ligada.

## 🛟 Se o jogo fechar

Os gatilhos, o som, o giroscópio e a vibração fina deixam um arquivo em `/data/lighthouse/` enquanto são
iniciados pela primeira vez. Se o jogo fechar nessa hora, o recurso fica desligado dali em diante. Para tentar
de novo, apague o arquivo:

| Arquivo | Recurso |
| --- | --- |
| `.dualsense-triggers` | Gatilhos adaptáveis |
| `.dualsense-speaker` | Som no controle |
| `.dualsense-motion` | Giroscópio |
| `.dualsense-haptics` | Vibração fina |

# Computer Vision — Revisão de NumPy e OpenCV

Visão computacional com Python e OpenCV: detecção e análise de imagens.

## Objetivo

Revisar fundamentos de NumPy e OpenCV por meio de três exercícios em Python, trabalhando com matrizes, imagens sintéticas e a webcam.

## O que há neste repositório

A pasta `Revisão Numpy+OpenCV/` contém três scripts:

- `Exercicio1.py` — NumPy: cria um vetor de 0 a 9, uma matriz 3×3, seleciona linhas e colunas, calcula média e soma e cria uma matriz de zeros 5×5 com um quadrado central de uns.
- `Exercicio2.py` — OpenCV: gera uma imagem sintética 400×400 com um retângulo azul e um círculo vermelho, salva o resultado como `imagem_exercicio2.png` e o exibe em uma janela.
- `Exercicio3.py` — OpenCV com webcam: captura vídeo, converte cada frame para tons de cinza, aplica o detector de bordas Canny e mostra a imagem original e as bordas lado a lado até a tecla `q` ser pressionada.

## Ferramentas

- Python
- NumPy (`Exercicio1.py`)
- OpenCV — `cv2` (`Exercicio2.py` e `Exercicio3.py`)

## Como executar

1. Clone o repositório e instale as dependências: `pip install numpy opencv-python`.
2. Entre na pasta dos exercícios: `cd "Revisão Numpy+OpenCV"`.
3. Execute o script desejado, por exemplo: `python Exercicio1.py`, `python Exercicio2.py` ou `python Exercicio3.py`.

Observações: `Exercicio2.py` e `Exercicio3.py` abrem janelas gráficas; `Exercicio3.py` requer uma webcam disponível. Não há imagens de exemplo nem resultados versionados neste repositório.

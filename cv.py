import cv2 as cv
from matplotlib import pyplot as plt

# 1. Leitura da imagem
img_path = 'bono.jpeg'
img = cv.imread(img_path)
assert img is not None, "Erro: A imagem não pôde ser lida."

# Convertendo de BGR para RGB para exibir a original
img_rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)

# 2. Conversão para Tons de Cinza
img_gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# 3. Redução de Ruídos: Filtro Gaussiano 
blur = cv.GaussianBlur(img_gray, (11, 11), 0)

# 4. O PROBLEMA: Método de Otsu (Limiar Global)
_, img_otsu = cv.threshold(blur, 0, 255, cv.THRESH_BINARY + cv.THRESH_OTSU)

# 5. A SOLUÇÃO: Limiar Adaptativo (AGORA COM FINE-TUNING)
# Aumentamos o bloco para 81 e a constante para 15 para limpar a "sujeira" do fundo
img_adaptativo = cv.adaptiveThreshold(
    blur,                           
    255,                            
    cv.ADAPTIVE_THRESH_GAUSSIAN_C,  
    cv.THRESH_BINARY,               
    81,                             # <- Alterado de 21 para 81
    15                              # <- Alterado de 5 para 15
)

# --- Configuração do Painel de Exibição ---
plt.figure(figsize=(15, 8))
plt.suptitle('Pipeline de Visão Computacional: Resolvendo Sombras com Limiar Adaptativo', fontsize=16, fontweight='bold')

imagens = [img_rgb, img_gray, blur, img_otsu, img_adaptativo]
titulos = [
    '1. Original (Com Sombras)', 
    '2. Tons de Cinza', 
    '3. Suavização (Gaussiano)', 
    '4. Otsu GLOBAL (O Problema)', 
    '5. Limiar ADAPTATIVO (A Solução Limpa!)'
]
cmaps = [None, 'gray', 'gray', 'gray', 'gray']

for i in range(5):
    plt.subplot(2, 3, i+1)
    
    if cmaps[i] is None:
        plt.imshow(imagens[i])
    else:
        plt.imshow(imagens[i], cmap=cmaps[i])
        
    plt.title(titulos[i])
    plt.xticks([]), plt.yticks([])

plt.tight_layout()
plt.show()
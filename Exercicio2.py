import cv2

img  = cv2.imread("xadrez.jpg")

if img is None:
    print("Vazio")
    exit()
else:
    print("Imagem carregada com sucesso!")

print(img.shape)
img_cinza = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
print("Shape cinza:", img_cinza.shape)

#Salvar a imagem 
cv2.imwrite("xadrez_cinza.jpg",img_cinza)
print("Imagem salva com sucesso!")


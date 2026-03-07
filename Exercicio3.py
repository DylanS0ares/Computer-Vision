import cv2

img = cv2.imread("xadrez.jpg")
if img is None: exit()

h, w = img.shape[:2]

# Metade como inicio, +5 para frente
y1, y2 = h//2-5, h//2 + 5
x1, x2 = w//2-5, w//2 + 5

roi = img[y1:y2, x1:x2]
cv2.imwrite("centro_5x5.jpg", roi)

print(f"ROI: {roi.shape}")
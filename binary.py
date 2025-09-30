import cv2
import matplotlib.pyplot as plt

# --- Input gambar (ubah path sesuai file kamu) ---
img = cv2.imread(r"D:\pemrograman\py\pengolahan-citra\histogram\fitgirl-10px.png", cv2.IMREAD_GRAYSCALE)

# --- Binarisasi gambar (thresholding) ---
# Threshold = 128 (bisa disesuaikan)
_, binary = cv2.threshold(img, 128, 255, cv2.THRESH_BINARY)

# --- Hitung histogram ---
hist = cv2.calcHist([binary], [0], None, [256], [0, 256])

# --- Tampilkan hasil ---
plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.imshow(binary, cmap='gray')
plt.title("Citra Biner")
plt.axis("off")

plt.subplot(1,2,2)
plt.plot(hist, color='black')
plt.title("Histogram Biner")
plt.xlabel("Intensitas Pixel")
plt.ylabel("Jumlah Pixel")
plt.xlim([0, 256])

plt.show()

import cv2
import matplotlib.pyplot as plt

# --- Input gambar (ubah path sesuai file kamu) ---
img = cv2.imread(r"D:\pemrograman\py\pengolahan-citra\histogram\fitgirl-10px.png", cv2.IMREAD_GRAYSCALE)

# --- Hitung histogram ---
hist = cv2.calcHist([img], [0], None, [256], [0, 256])

# --- Tampilkan hasil ---
plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.imshow(img, cmap='gray')
plt.title("Citra Grayscale")
plt.axis("off")

plt.subplot(1,2,2)
plt.plot(hist, color='black')
plt.title("Histogram Grayscale")
plt.xlabel("Intensitas Pixel (0-255)")
plt.ylabel("Jumlah Pixel")
plt.xlim([0, 256])

plt.show()

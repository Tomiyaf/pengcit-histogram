import cv2
import matplotlib.pyplot as plt

# --- Input gambar (ubah path sesuai file kamu) ---
img = cv2.imread(r"D:\pemrograman\py\pengolahan-citra\histogram\fitgirl-10px.png")

# OpenCV default pakai format BGR, jadi ubah ke RGB biar lebih mudah dipahami
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# --- Hitung histogram untuk tiap channel ---
color = ('r', 'g', 'b')  # warna plot sesuai channel
plt.figure(figsize=(12,5))

plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Citra RGB (True Color)")
plt.axis("off")

plt.subplot(1,2,2)
for i, col in enumerate(color):
    hist = cv2.calcHist([img_rgb], [i], None, [256], [0, 256])
    plt.plot(hist, color=col)
    plt.xlim([0, 256])

plt.title("Histogram RGB")
plt.xlabel("Intensitas Pixel (0-255)")
plt.ylabel("Jumlah Pixel")

plt.show()

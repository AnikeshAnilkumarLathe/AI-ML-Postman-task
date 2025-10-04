from PIL import Image
import matplotlib.pyplot as plt
import numpy as np

image_path = "C:\Users\Anikesh\OneDrive\AIML\Postman Task\Chandrayaan 2 OHRC Lunar Crater Dataset.v1i.coco\valid\1_jpg.rf.115f80c681b75c81b7fadc3317dac5b8.jpg"
img = Image.open(image_path)

fig, ax = plt.subplots(figsize=(12, 6))
ax.imshow(img, cmap='gray')

landing_x, landing_y = 670, 370

ax.plot(landing_x, landing_y, marker='o', color='cyan', markersize=12, label="Landing Site")
ax.text(landing_x + 20, landing_y - 20, "Landing Site", color='cyan', fontsize=10, weight='bold')

x_vals = np.linspace(landing_x, landing_x + 580, 11)
y_vals = landing_y - 30 * np.sin(np.linspace(0, np.pi, 11))

ax.plot(x_vals, y_vals, color='orange', linewidth=2, label="Rover Path")

for i in range(1, len(x_vals)):
    ax.plot(x_vals[i], y_vals[i], marker='o', color='magenta', markersize=6)
    ax.text(x_vals[i] + 8, y_vals[i] - 10, f"Stop {i}", color='magenta', fontsize=8, weight='bold')

ax.legend(loc='upper right', fontsize=9, facecolor='white', framealpha=0.8)

ax.axis('off')

annotated_img_path_variant = "/mnt/data/annotated_lunar_route_variant.png"
plt.savefig(annotated_img_path_variant, dpi=300, bbox_inches='tight')
plt.close()

print("Variant annotated image saved to:", annotated_img_path_variant)

from PIL import Image
import numpy as np
from sklearn.cluster import KMeans
import colorsys

def extract_dominant_color_pil(image_path, resize=150, clusters=4):
    """
    Returns dominant (r,g,b) tuple for image_path using KMeans.
    """
    img = Image.open(image_path).convert("RGB")
    img = img.resize((resize, resize))
    arr = np.array(img).reshape((-1, 3)).astype(float)

    kmeans = KMeans(n_clusters=clusters, n_init=10, random_state=42)
    labels = kmeans.fit_predict(arr)
    counts = np.bincount(labels)
    dominant_idx = counts.argmax()
    dominant_rgb = tuple(map(int, kmeans.cluster_centers_[dominant_idx]))
    return dominant_rgb

def soften_color(rgb, saturation_factor=0.45, brightness_factor=1.15):
    """
    Reduce saturation, increase lightness to produce pastel/soft color.
    Returns (r,g,b).
    """
    r, g, b = rgb
    h, l, s = colorsys.rgb_to_hls(r/255.0, g/255.0, b/255.0)
    s *= saturation_factor
    l *= brightness_factor
    s = max(0.0, min(s, 1.0))
    l = max(0.0, min(l, 1.0))
    r2, g2, b2 = colorsys.hls_to_rgb(h, l, s)
    return (int(r2*255), int(g2*255), int(b2*255))

def rgba_string(rgb, alpha=0.9):
    r,g,b = rgb
    return f"rgba({r},{g},{b},{alpha})"

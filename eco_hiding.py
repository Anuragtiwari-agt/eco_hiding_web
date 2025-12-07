import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim

def preprocess(image_path, size=(256, 256)):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"Error: Unable to read image from {image_path}. Unsupported format or empty file.")
    img = cv2.resize(img, size)
    return img

def embed_watermark(cover, watermark):
    wm_rs = cv2.resize(watermark, cover.shape[::-1])
    watermarked = cover.copy()
    for i in range(cover.shape[0]):
        for j in range(cover.shape[1]):
            c_pix = cover[i, j]
            w_pix = wm_rs[i, j]
            if abs(int(c_pix) - int(w_pix)) < 10:
                watermarked[i, j] = (c_pix & ~1) | (w_pix & 1)
    return watermarked

def extract_watermark(watermarked):
    wm_extract = np.zeros_like(watermarked)
    for i in range(watermarked.shape[0]):
        for j in range(watermarked.shape[1]):
            wm_extract[i, j] = (watermarked[i, j] & 1) * 255
    return wm_extract

def compute_metrics(orig, watermarked):
    mse_val = np.mean((orig - watermarked) ** 2)
    psnr_val = 10 * np.log10(255 ** 2 / mse_val) if mse_val != 0 else 99.99
    ssim_val = ssim(orig, watermarked)
    return mse_val, psnr_val, ssim_val

def generate_text_watermark(text, size=(256,256), font_scale=2, thickness=2):
    img = np.zeros(size, dtype=np.uint8)
    text = str(text)[:30]
    font = cv2.FONT_HERSHEY_SIMPLEX
    (text_w, text_h), baseline = cv2.getTextSize(text, font, font_scale, thickness)
    x = (size[1] - text_w) // 2
    y = (size[0] + text_h) // 2
    cv2.putText(img, text, (x, y), font, font_scale, 255, thickness, cv2.LINE_AA)
    return img

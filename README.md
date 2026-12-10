# Eco-Hiding Watermarker

A Flask-based web application for grayscale Least Significant Bit (LSB) image watermarking with real-time imperceptibility metrics (**MSE**, **PSNR**, and **SSIM**). Users can embed either an image watermark or a generated text watermark into a cover image through a glassmorphism web interface.

---

## Features

- **Dual Watermarking Modes**
  - **Image-in-Image:** Embed a grayscale watermark image inside a cover image.
  - **Text-in-Image:** Render up to 30 characters of custom text onto a `256×256` binary canvas and embed it into a cover image.
- **Real-Time Steganalysis Metrics:** Computes and displays **MSE** (Mean Squared Error), **PSNR** (Peak Signal-to-Noise Ratio in dB), and **SSIM** (Structural Similarity Index).
- **Interactive Web UI:** Glassmorphism card layout with animated background blobs, interactive heading letters, and asynchronous form submission via the Fetch API.
- **Local Processing:** All image processing and metric calculations run locally in Python (`OpenCV`, `NumPy`, `scikit-image`).

---

## Tech Stack

- **Backend:** Python 3, Flask
- **Image Processing & Metrics:** OpenCV (`opencv-python`), NumPy (`numpy`), scikit-image (`scikit-image`)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript

---

## Project Structure

```text
eco_hiding_web/
├── app.py                        # Flask server & routes (/, /process, /uploads/<filename>)
├── eco_hiding.py                 # Watermark generation, embedding, extraction & metrics
├── requirements.txt              # Python dependencies
├── Eco-hiding watermarker.docx   # Project report / documentation
├── static/
│   └── style.css                 # Stylesheet
└── templates/
    └── index.html                # Web UI template
```

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Anuragtiwari-agt/eco_hiding_web.git
cd eco_hiding_web
```

### 2. Create a Virtual Environment (Recommended)

```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000/
```

---

## How It Works

1. **Preprocessing (`app.py` / `eco_hiding.py`):**
   - Uploaded cover and watermark images (`.png`, `.jpg`, `.jpeg`) are read in grayscale (`cv2.IMREAD_GRAYSCALE`) and resized to `256×256`.
   - For text mode, `generate_text_watermark()` creates a `256×256` grayscale canvas (`uint8`) and renders up to 30 characters centered in white (`255`) using `cv2.FONT_HERSHEY_SIMPLEX`.
2. **Embedding (`embed_watermark`):**
   - Iterates over pixels and embeds the watermark bit into the cover pixel's LSB when the intensity difference is below threshold `10`:
     ```python
     if abs(int(c_pix) - int(w_pix)) < 10:
         watermarked[i, j] = (c_pix & ~1) | (w_pix & 1)
     ```
3. **Extraction (`extract_watermark`):**
   - Isolates the LSB of each pixel in the watermarked image and scales it to `0` or `255`:
     ```python
     wm_extract[i, j] = (watermarked[i, j] & 1) * 255
     ```
4. **Quality Metrics (`compute_metrics`):**
   - **MSE:** Average squared pixel error between the original and watermarked grayscale images.
   - **PSNR:** $10 \log_{10}(255^2 / \text{MSE})$ (returns `99.99` when MSE is `0`).
   - **SSIM:** Structural similarity computed via `skimage.metrics.structural_similarity`.

---

## Endpoints

| Route | Method | Description |
| --- | --- | --- |
| `/` | `GET`, `POST` | Renders the web interface (`templates/index.html`). |
| `/process` | `POST` | Accepts `cover_image`, `wm_type` (`image` or `text`), and either `watermark_image` or `wm_text`. Returns JSON with image URLs and `mse`, `psnr`, `ssim`. |
| `/uploads/<filename>` | `GET` | Serves processed output images from `uploads/`. |

---

## Notes & Current Limitations

- **Grayscale & Fixed Resolution:** All images are converted to grayscale and resized to `256×256` during processing.
- **Single-User Local Output:** `app.py` writes outputs to fixed filenames inside `uploads/` (`cover.png`, `wm.png`, `cover_shown.png`, `watermarked.png`, `extracted.png`), which is intended for local single-user use.
- **Algorithm Behavior:** Because `embed_watermark` gates embedding on `abs(int(c_pix) - int(w_pix)) < 10` and reads `w_pix & 1`, unembedded pixels retain the cover image's natural LSBs upon extraction.
- **Development Mode:** `app.py` runs with `debug=True` when executed directly.

<a id="top"></a>

<div align="center">

  <img src="assets/banner.svg" alt="Eco-Hiding Watermarker Animated Banner" width="100%" />

  <br />

  <img src="assets/tagline.svg" alt="Animated Project Tagline" width="92%" />

  <br /><br />

  <p>
    <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
    <img src="https://img.shields.io/badge/Flask-Backend-111827?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
    <img src="https://img.shields.io/badge/OpenCV-cv2-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
    <img src="https://img.shields.io/badge/NumPy-Arrays-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
    <img src="https://img.shields.io/badge/scikit--image-SSIM-F7931E?style=for-the-badge" alt="scikit-image" />
  </p>

  <p>
    <a href="#-live-demo--project-video">Demo &amp; Video</a> •
    <a href="#-animated-architecture--lsb-pipeline">Pipeline</a> •
    <a href="#-features--live-metrics">Features</a> •
    <a href="#-tech-stack--project-structure">Structure</a> •
    <a href="#-quick-start">Quick Start</a> •
    <a href="#-api-endpoints--usage">API</a> •
    <a href="#-algorithm--limitations">Algorithm</a>
  </p>

</div>

<img src="assets/divider.svg" alt="" width="100%" />

## 🎬 Live Demo & Project Video

> Recorded directly from the running Flask application (`http://127.0.0.1:5000/`) demonstrating **Image-in-Image** and **Text-in-Image** watermarking with real-time metrics.

<div align="center">
  <img src="assets/demo.gif" alt="Eco-Hiding Watermarker Live Demo Animation" width="92%" />
  <br /><br />
  <a href="assets/demo.mp4">
    <img src="https://img.shields.io/badge/%E2%96%B6%20Watch%20Full%20Project%20Video%20(H.264%20MP4)-assets%2Fdemo.mp4-32e4fc?style=for-the-badge&labelColor=1e2749" alt="Watch Full Project Video (H.264 MP4)" />
  </a>
  <p>
    <sub>Click the button above to open <a href="assets/demo.mp4"><code>assets/demo.mp4</code></a> (960×540 H.264 walkthrough, 14.9 MB) in GitHub's video viewer.</sub>
  </p>
</div>

<img src="assets/divider.svg" alt="" width="100%" />

## ⚡ Animated Architecture & LSB Pipeline

<div align="center">
  <img src="assets/pipeline.svg" alt="Animated Eco-Hiding Watermarking Pipeline" width="100%" />
  <br /><br />
  <img src="assets/lsb_demo.svg" alt="Animated LSB Bit-Level Substitution Diagram" width="100%" />
</div>

<img src="assets/divider.svg" alt="" width="100%" />

## ✨ Features & Live Metrics

- **Dual Watermarking Modes**
  - **Image-in-Image:** Embed a grayscale secret image inside a cover image (`PNG`, `JPG`, `JPEG`).
  - **Text-in-Image:** Render up to 30 characters onto a `256×256` grayscale canvas and embed it invisibly.
- **Real-Time Steganalysis Metrics:** Computes **MSE** (Mean Squared Error), **PSNR** (Peak Signal-to-Noise Ratio in dB), and **SSIM** (Structural Similarity Index) on every request.
- **Animated Glassmorphism UI:** Floating neon background blobs, interactive letter-bounce header, ripple submit button, and asynchronous `fetch('/process')` preview cards.
- **100% Local Processing:** No external APIs — all encoding, decoding, and metric calculations run locally in Python.

### Observed Live Run Results

| Mode | Cover & Watermark Input | MSE | PSNR | SSIM |
| --- | --- | :---: | :---: | :---: |
| **Image-in-Image** | `cover_input.png` + `wm_input.png` | `0.09` | `58.80 dB` | `0.9998` |
| **Text-in-Image** | `cover_input.png` + `"ECO-2026"` | `0.00` | `72.32 dB` | `1.0000` |

<img src="assets/divider.svg" alt="" width="100%" />

## 📦 Tech Stack & Project Structure

| Layer | Technologies |
| --- | --- |
| **Web Server** | Python 3, Flask |
| **Image Processing** | OpenCV (`opencv-python`), NumPy |
| **Quality Metrics** | scikit-image (`structural_similarity`), NumPy |
| **Frontend** | HTML5, CSS3 (Glassmorphism & Keyframes), Vanilla JS (Fetch API) |

```text
eco_hiding_web/
├── assets/
│   ├── banner.svg                # Animated hero banner
│   ├── tagline.svg               # Animated cycling CLI-style tagline
│   ├── divider.svg               # Animated glowing section divider
│   ├── pipeline.svg              # Animated watermarking pipeline diagram
│   ├── lsb_demo.svg              # Animated bit-level LSB substitution explainer
│   ├── footer.svg                # Animated project footer banner
│   ├── demo.gif                  # Auto-playing README walkthrough animation
│   └── demo.mp4                  # Full H.264 MP4 project demo video
├── app.py                        # Flask server & routes (/, /process, /uploads/<filename>)
├── eco_hiding.py                 # Watermark generation, embedding, extraction & metrics
├── requirements.txt              # Python dependencies
├── Eco-hiding watermarker.docx   # Academic project report / documentation
├── static/
│   └── style.css                 # Stylesheet
└── templates/
    └── index.html                # Glassmorphism web UI template
```

<img src="assets/divider.svg" alt="" width="100%" />

## 🚀 Quick Start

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

### 3. Install Dependencies & Run

```bash
pip install -r requirements.txt
python app.py
```

Open **`http://127.0.0.1:5000/`** in your browser, upload a cover image, select **Image Watermark** or **Text Watermark**, and click **Embed Watermark**.

<img src="assets/divider.svg" alt="" width="100%" />

## 📡 API Endpoints & Usage

| Route | Method | Parameters / Payload | Response |
| --- | --- | --- | --- |
| `/` | `GET`, `POST` | — | Renders `templates/index.html`. |
| `/process` | `POST` | `multipart/form-data`: `cover_image` (`.png`/`.jpg`/`.jpeg`), `wm_type` (`image` \| `text`), `watermark_image` or `wm_text` | JSON containing image URLs and metrics (`mse`, `psnr`, `ssim`). |
| `/uploads/<filename>` | `GET` | `filename` (`cover_shown.png`, `watermarked.png`, `extracted.png`) | Serves the processed PNG image. |

<details>
<summary><strong>Sample <code>POST /process</code> JSON Response</strong> (click to expand)</summary>

```json
{
  "cover_url": "/uploads/cover_shown.png",
  "watermarked_url": "/uploads/watermarked.png",
  "extracted_url": "/uploads/extracted.png",
  "mse": "0.00",
  "psnr": "72.32",
  "ssim": "1.0000"
}
```

</details>

<img src="assets/divider.svg" alt="" width="100%" />

## 🔬 Algorithm & Limitations

<details>
<summary><strong>Step-by-Step Implementation Details</strong> (click to expand)</summary>

1. **Preprocessing (`app.py` / `eco_hiding.py`):**
   - Uploaded cover and watermark images are decoded as grayscale (`cv2.IMREAD_GRAYSCALE`) and resized to `256×256`.
   - In text mode, `generate_text_watermark()` creates a `256×256` black (`0`) canvas and renders up to 30 characters centered in white (`255`) using `cv2.FONT_HERSHEY_SIMPLEX`.
2. **Eco-Hiding LSB Embedding (`embed_watermark`):**
   - Modifies the cover pixel's LSB only when the 8-bit intensity difference is below threshold `10`:
     ```python
     if abs(int(c_pix) - int(w_pix)) < 10:
         watermarked[i, j] = (c_pix & ~1) | (w_pix & 1)
     ```
3. **Extraction (`extract_watermark`):**
   - Isolates bit `0` of each pixel and scales to 8-bit visibility: `(watermarked[i, j] & 1) * 255`.
4. **Metrics (`compute_metrics`):**
   - **MSE:** Mean squared difference between original and watermarked grayscale arrays.
   - **PSNR:** $10 \log_{10}(255^2 / \text{MSE})$ (returns `99.99` when MSE is `0`).
   - **SSIM:** Computed with `skimage.metrics.structural_similarity`.

</details>

- **Grayscale & Fixed Size:** All inputs are converted to `256×256` grayscale during processing.
- **Single-User Local Storage:** `app.py` writes outputs to fixed filenames inside `uploads/`, intended for local single-user runs.
- **Algorithm Behavior:** Because `embed_watermark` gates on `abs(int(c_pix) - int(w_pix)) < 10` and reads `w_pix & 1`, unembedded pixels retain the cover image's original LSBs upon extraction.
- **Development Server:** `app.py` launches with `debug=True` for local development.

<img src="assets/divider.svg" alt="" width="100%" />

<div align="center">

  <img src="assets/footer.svg" alt="Built by Anurag Tiwari — Eco-Hiding Watermarker" width="100%" />

  <br /><br />

  <p>
    <a href="https://github.com/Anuragtiwari-agt">
      <img src="https://img.shields.io/badge/Author-%40Anuragtiwari--agt-32e4fc?style=for-the-badge&logo=github&logoColor=white&labelColor=1b2344" alt="Author @Anuragtiwari-agt" />
    </a>
    <a href="https://github.com/Anuragtiwari-agt/eco_hiding_web">
      <img src="https://img.shields.io/badge/Repo-eco__hiding__web-7f55fb?style=for-the-badge&logo=github&logoColor=white&labelColor=1b2344" alt="Repository eco_hiding_web" />
    </a>
    <a href="assets/demo.mp4">
      <img src="https://img.shields.io/badge/Demo-Watch%20MP4-64dfdf?style=for-the-badge&labelColor=1b2344" alt="Watch MP4 Demo" />
    </a>
    <a href="#top">
      <img src="https://img.shields.io/badge/%E2%AC%86%20Back%20to%20Top-README-d0aaff?style=for-the-badge&labelColor=1b2344" alt="Back to Top" />
    </a>
  </p>

</div>

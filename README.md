<div align="center">

  <img src="assets/banner.svg" alt="Eco-Hiding Watermarker Animated Banner" width="100%" />

  <br /><br />

  <p>
    <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
    <img src="https://img.shields.io/badge/Flask-Web%20App-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
    <img src="https://img.shields.io/badge/OpenCV-Image%20Processing-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
    <img src="https://img.shields.io/badge/NumPy-Array%20Ops-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
    <img src="https://img.shields.io/badge/scikit--image-SSIM-F7931E?style=for-the-badge" alt="scikit-image" />
  </p>

  <p>
    <strong>A Flask-based steganography web app for grayscale Least Significant Bit (LSB) watermarking with real-time MSE, PSNR, and SSIM quality analysis.</strong>
  </p>

  <p>
    <a href="#-project-demo--video">Project Video</a> •
    <a href="#-animated-watermarking-pipeline">Pipeline</a> •
    <a href="#-features">Features</a> •
    <a href="#-quick-start">Quick Start</a> •
    <a href="#-api-endpoints">API</a>
  </p>

</div>

---

## 🎬 Project Demo & Video

> Live walkthrough recorded from the running Flask app (`http://127.0.0.1:5000/`) demonstrating both **Image-in-Image** and **Text-in-Image** watermarking.

<div align="center">
  <img src="assets/demo.gif" alt="Eco-Hiding Watermarker Live Demo Animation" width="88%" />
</div>

<br />

<div align="center">
  <video src="assets/demo.mp4" controls width="88%">
    Your viewer does not support inline MP4 playback — open the video file directly below.
  </video>
  <p>
    🎥 <strong>Project Video (H.264 MP4):</strong> <a href="assets/demo.mp4"><code>assets/demo.mp4</code></a>
  </p>
</div>

---

## ⚡ Animated Watermarking Pipeline

<div align="center">
  <img src="assets/pipeline.svg" alt="Animated Eco-Hiding Watermarking Pipeline" width="100%" />
</div>

---

## ✨ Features

- **Dual Watermarking Modes**
  - **Image-in-Image:** Embed a grayscale watermark image inside a cover image (`PNG` / `JPG` / `JPEG`).
  - **Text-in-Image:** Render up to 30 characters onto a `256×256` canvas and embed it invisibly.
- **Real-Time Steganalysis Metrics:** Automatically computes and displays **MSE**, **PSNR (dB)**, and **SSIM**.
- **Glassmorphism Web UI:** Animated floating background blobs, interactive letter-bounce heading, ripple submit button, and async `fetch('/process')` results preview.
- **100% Local Processing:** All image I/O, embedding, extraction, and metric calculations run locally in Python.

### Observed Live Run Results

| Mode | Input | MSE | PSNR | SSIM |
| --- | --- | --- | --- | --- |
| **Image-in-Image** | `cover_input.png` + `wm_input.png` | `0.09` | `58.80 dB` | `0.9998` |
| **Text-in-Image** | `cover_input.png` + `"ECO-2026"` | `0.00` | `72.32 dB` | `1.0000` |

---

## 🛠️ Tech Stack & Structure

```text
eco_hiding_web/
├── assets/
│   ├── banner.svg                # Animated hero SVG banner
│   ├── pipeline.svg              # Animated LSB pipeline SVG diagram
│   ├── demo.gif                  # Animated README walkthrough preview
│   └── demo.mp4                  # Full H.264 project demo video
├── app.py                        # Flask server & routes (/, /process, /uploads/<filename>)
├── eco_hiding.py                 # Watermark generation, embedding, extraction & metrics
├── requirements.txt              # Python dependencies
├── Eco-hiding watermarker.docx   # Project report / documentation
├── static/
│   └── style.css                 # Stylesheet
└── templates/
    └── index.html                # Glassmorphism web UI template
```

---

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

Open **`http://127.0.0.1:5000/`** in your browser.

---

<details>
<summary><strong>📡 API Endpoints</strong> (click to expand)</summary>

| Route | Method | Description |
| --- | --- | --- |
| `/` | `GET`, `POST` | Renders the web interface (`templates/index.html`). |
| `/process` | `POST` | Accepts `cover_image`, `wm_type` (`image` or `text`), and `watermark_image` or `wm_text`. Returns JSON with image URLs and `mse`, `psnr`, `ssim`. |
| `/uploads/<filename>` | `GET` | Serves processed output images from `uploads/`. |

</details>

<details>
<summary><strong>🔬 Algorithm & Implementation Notes</strong> (click to expand)</summary>

1. **Preprocessing (`app.py` / `eco_hiding.py`):**
   - Uploaded cover and watermark images (`.png`, `.jpg`, `.jpeg`) are read in grayscale (`cv2.IMREAD_GRAYSCALE`) and resized to `256×256`.
   - For text mode, `generate_text_watermark()` renders up to 30 characters in white (`255`) on a `256×256` black (`0`) canvas using `cv2.FONT_HERSHEY_SIMPLEX`.
2. **Embedding (`embed_watermark`):**
   - Writes the watermark LSB when the cover-to-watermark pixel intensity difference is below threshold `10`:
     ```python
     if abs(int(c_pix) - int(w_pix)) < 10:
         watermarked[i, j] = (c_pix & ~1) | (w_pix & 1)
     ```
3. **Extraction (`extract_watermark`):**
   - Extracts each pixel's LSB and scales it to `0` or `255`: `(watermarked[i, j] & 1) * 255`.
4. **Quality Metrics (`compute_metrics`):**
   - Computes **MSE**, **PSNR** ($10 \log_{10}(255^2 / \text{MSE})$, or `99.99` when MSE is `0`), and **SSIM** via `skimage.metrics.structural_similarity`.
5. **Current Limitations:**
   - Processes images as `256×256` grayscale and writes outputs to fixed filenames inside `uploads/` (single-user local workflow).
   - Because embedding gates on `abs(int(c_pix) - int(w_pix)) < 10` and uses `w_pix & 1`, unembedded pixels retain the cover image's natural LSBs upon extraction.

</details>

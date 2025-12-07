from flask import Flask, render_template, request, url_for, send_from_directory, jsonify
import os
import cv2
from eco_hiding import preprocess, embed_watermark, extract_watermark, compute_metrics, generate_text_watermark

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    try:
        if 'cover_image' not in request.files:
            return jsonify({'error': 'No cover image uploaded.'}), 400
        cover_file = request.files['cover_image']
        if cover_file.filename == '' or not allowed_file(cover_file.filename):
            return jsonify({'error': 'Invalid or missing cover image. Use PNG/JPG/JPEG.'}), 400

        cover_filename = os.path.join(app.config['UPLOAD_FOLDER'], 'cover.png')
        cover_file.save(cover_filename)
        cover_img = cv2.imread(cover_filename, cv2.IMREAD_GRAYSCALE)
        if cover_img is None:
            return jsonify({'error': 'Cover image not recognized/empty.'}), 400
        cover_img = cv2.resize(cover_img, (256, 256))

        wm_type = request.form.get('wm_type')
        if wm_type == 'image':
            if 'watermark_image' not in request.files:
                return jsonify({'error': 'No watermark image uploaded.'}), 400
            wm_file = request.files['watermark_image']
            if wm_file.filename == '' or not allowed_file(wm_file.filename):
                return jsonify({'error': 'Invalid or missing watermark image. Use PNG/JPG/JPEG.'}), 400
            wm_filename = os.path.join(app.config['UPLOAD_FOLDER'], 'wm.png')
            wm_file.save(wm_filename)
            watermark_img = cv2.imread(wm_filename, cv2.IMREAD_GRAYSCALE)
            if watermark_img is None:
                return jsonify({'error': 'Watermark image not recognized/empty.'}), 400
            watermark_img = cv2.resize(watermark_img, (256, 256))
        elif wm_type == 'text':
            wm_text = request.form.get('wm_text', '')
            watermark_img = generate_text_watermark(wm_text)
        else:
            return jsonify({'error': 'Invalid watermark type.'}), 400

        watermarked_img = embed_watermark(cover_img, watermark_img)
        extracted_wm = extract_watermark(watermarked_img)

        cv2.imwrite(os.path.join(app.config['UPLOAD_FOLDER'], 'cover_shown.png'), cover_img)
        cv2.imwrite(os.path.join(app.config['UPLOAD_FOLDER'], 'watermarked.png'), watermarked_img)
        cv2.imwrite(os.path.join(app.config['UPLOAD_FOLDER'], 'extracted.png'), extracted_wm)

        mse, psnr, ssim_val = compute_metrics(cover_img, watermarked_img)
        result = {
            "cover_url": url_for('uploaded_file', filename='cover_shown.png'),
            "watermarked_url": url_for('uploaded_file', filename='watermarked.png'),
            "extracted_url": url_for('uploaded_file', filename='extracted.png'),
            "mse": f"{mse:.2f}",
            "psnr": f"{psnr:.2f}",
            "ssim": f"{ssim_val:.4f}"
        }
        return jsonify(result)
    except Exception as e:
        # Print to terminal for debugging
        print("INTERNAL ERROR:", e)
        return jsonify({'error': str(e)}), 500

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)

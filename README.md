🔒 Eco-Hiding Watermarker
Eco-Hiding Watermarker is a web-based steganography application that allows users to invisibly embed watermarks (either images or text) into a cover image using the Least Significant Bit (LSB) technique.

The application features a modern, animated "Glassmorphism" UI and provides real-time steganalysis metrics (MSE, PSNR, SSIM) to evaluate the imperceptibility of the watermark.

✨ Features
+ Dual Watermarking Modes:

    + Image-in-Image: Hide a secret image inside a cover image.

    + Text-in-Image: Generate a text watermark on the fly and hide it inside a cover image.

+ Invisible Embedding: Uses LSB steganography to ensure the cover image looks virtually identical to the original.

+ Real-Time Metrics: Automatically calculates and displays:

    + MSE (Mean Squared Error): The average squared difference between estimated values and the actual value.

    + PSNR (Peak Signal-to-Noise Ratio): A measure of quality reconstruction.

    + SSIM (Structural Similarity Index): How similar the two images are perceptually (1.0 is identical).

+ Modern UI: Responsive design with animated blobs, glassmorphism panels, and interactive elements.

+ Secure: All processing is done locally via the Python backend; uploaded files are handled temporarily.

🛠️ Tech Stack
+ Frontend: HTML5, CSS3 (Animations, Flexbox), JavaScript (Fetch API).

+ Backend: Python 3, Flask.

+ Image Processing: OpenCV (cv2), NumPy, Scikit-image.

📂 Project Structure
To run this application successfully, you must organize the files into the specific Flask directory structure shown below:

<img width="700" height="286" alt="image" src="https://github.com/user-attachments/assets/3f7de9cb-8b17-4263-804e-351fb9835ef5" />


🚀 Installation & Setup
1. Clone or Download
Download the files and arrange them according to the Project Structure above.

2. Install Python
Ensure you have Python 3.x installed.

3. Create a Virtual Environment (Optional but Recommended)
----------------------------------------------------------
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
----------------------------------------------------------
4. Install Dependencies
Install the required libraries using the provided requirements.txt:
-------------------------------------------------------------------
pip install -r requirements.txt
-------------------------------------------------------------------
5. Run the Application
Start the Flask server:
-----------------------
python app.py
-----------------------
6. Access the App
Open your web browser and navigate to: http://127.0.0.1:5000/

📖 How It Works
The Algorithm (LSB Steganography)
The application uses the Least Significant Bit method.

+ Preprocessing: All images are resized to 256x256 pixels and converted to grayscale.

+ Embedding: The algorithm takes the pixel data of the watermark. It replaces the very last bit (the LSB) of the cover image's pixels with the bit information from the watermark.
    + Mathematical logic: new_pixel = (cover_pixel & ~1) | (watermark_pixel & 1)
+ Extraction: To retrieve the watermark, the algorithm isolates the last bit of every pixel in the watermarked image and scales it up to make it visible (0 becomes 0, 1 becomes 255).

+ The Metrics
    + High PSNR (>30dB) usually indicates that the watermarked image is of high quality and the changes are unnoticeable to the human eye.

    + High SSIM (~0.99) indicates the structure of the image is preserved.

⚠️ Notes
+ Grayscale: The current implementation converts all uploads to grayscale for processing.

+ File Formats: Supports .png, .jpg, and .jpeg.

+ Upload Folder: The uploads directory is created automatically. It stores the most recent processed images (cover.png, watermarked.png, extracted.png).

📜 License
This project is open-source. Feel free to modify and distribute.

# Free-open-source-image-background-remover
OmniTool AI: A modern Python desktop application featuring an AI-powered background remover, image processing filters, and a high-res QR code generator. Built with CustomTkinter.

========================================================================
                      OMNITOOL AI - VERSION 2.0
           Advanced Image Processing & QR Generation Utility
========================================================================

[ PROJECT OVERVIEW ]
OmniTool AI is a modern desktop application capable of performing advanced 
digital tasks. Built with Python and CustomTkinter, it features a sleek, 
Dark Mode interface similar to Windows 11/macOS apps.

It combines two powerful tools into one interface:
1. QR Code Studio (Generate high-quality QR codes).
2. Image Lab (Apply filters and remove backgrounds using Artificial Intelligence).

------------------------------------------------------------------------

[ KEY FEATURES ]

1. AI Background Remover:
   - Uses the 'rembg' library (U2-Net Model) to automatically detect 
     subjects and remove the background, creating transparent PNGs.
   - Multi-threaded processing ensures the app doesn't freeze during AI tasks.

2. QR Code Generator:
   - Instantly convert URLs, Text, or Wi-Fi passwords into QR codes.
   - Preview generated codes before saving.
   - Save directly to your computer as high-resolution PNG files.

3. Professional Image Filters:
   - Apply instant effects: Grayscale, Blur, Contour, and Color Inversion.
   - Non-destructive editing (original image is preserved in memory).

------------------------------------------------------------------------

[ PREREQUISITES ]

To run this application, you must have Python installed (version 3.10 or higher recommended).

You also need to install the required Python libraries.

------------------------------------------------------------------------

[ INSTALLATION INSTRUCTIONS ]

1. Open your Command Prompt (cmd) or Terminal.

2. Run the following command to install dependencies:
   
   pip install customtkinter Pillow qrcode rembg

   (Note: Installing 'rembg' will also install 'onnxruntime', 'numpy', 
   and 'scipy' automatically).

3. Download the 'main.py' file to a folder on your computer.

------------------------------------------------------------------------

[ HOW TO RUN ]

1. Navigate to the folder containing the script in your terminal.
2. Run the application:

   python main.py

------------------------------------------------------------------------

[ IMPORTANT USAGE NOTES ]

*** FIRST TIME USE OF AI REMOVER ***
When you use the "Remove Background (AI)" feature for the very first time, 
the application needs to download the U2-Net machine learning model 
(approx. 100MB-200MB). 

This may take 10-40 seconds depending on your internet speed. 
Please be patient. The application has NOT crashed. 
Subsequent uses will be instant.

------------------------------------------------------------------------

[ TROUBLESHOOTING ]

- Issue: "ModuleNotFoundError"
  Solution: Ensure you ran the pip install command listed above.

- Issue: App freezes when clicking "Apply"
  Solution: Wait a moment. If it is the first time running the AI, 
  it is downloading the model files. Check your internet connection.

------------------------------------------------------------------------

[ LICENSE ]
Open Source. Feel free to modify and distribute.
Developed with Python, CustomTkinter, and Rembg.

========================================================================

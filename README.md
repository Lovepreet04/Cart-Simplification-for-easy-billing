🚀 Barcode Scanner Application
This is a simple, console-based barcode scanner application built with Python. It utilizes your webcam to scan barcodes, identifies products from a local CSV database, displays product details (including price and discount), and maintains a running total of items added to a virtual shopping cart.

✨ Features
Real-time Barcode Scanning: Scans barcodes using your webcam in real-time.
Product Database Integration: Looks up scanned barcodes against a local data.csv file to retrieve product information.
Product Details Display: Shows product ID, name, original price, discounted price, and discount percentage for recognized items.
Shopping Cart Functionality:
Adds unique scanned products to a virtual cart.
Calculates and displays the current cart total.
Allows clearing the cart.
Audio Feedback: Plays a "beep" sound when a new product is successfully added to the cart.
User-Friendly Console UI: Simple keyboard controls for quitting and clearing the cart.
🛠️ Technologies Used
Python 3.x
OpenCV (cv2): For camera access and displaying the video feed.
Pyzbar (pyzbar): For decoding barcodes from images.
Playsound (playsound): For playing audio feedback.
CSV Module: For reading product data from a CSV file.
📂 Project Structure

Run
Copy code
.
├── MultipleFiles/
│   ├── app.py              # Main application entry point
│   ├── console_ui.py       # Handles user interface and cart logic
│   ├── config.py           # Application configuration settings
│   ├── data_handler.py     # Manages loading and accessing product data
│   ├── scanner_handler.py  # Manages webcam and barcode scanning
│   ├── data.csv            # Product database (CSV format)
│   ├── Sound.wav           # Audio file for scan feedback
│   └── main.c.py           # (Redundant - can be removed)
└── README.md               # This README file
🚀 Getting Started
Follow these instructions to get a copy of the project up and running on your local machine.

Prerequisites
Before you begin, ensure you have the following installed:

Python 3.x: Download from python.org.
Webcam: A functional webcam is required for barcode scanning.
Installation
Clone the repository:

bash

Run
Copy code
git clone https://github.com/your-username/barcode-scanner-app.git
cd barcode-scanner-app/MultipleFiles # Navigate to the directory containing the Python files
(Note: The current project structure places all Python files in MultipleFiles/. You might consider moving them to the root or a more conventional src/ directory for larger projects.)

Create a virtual environment (recommended):

bash

Run
Copy code
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
Install the required Python packages:

bash

Run
Copy code
pip install opencv-python pyzbar playsound
(Note: opencv-python might require additional system dependencies depending on your OS. Refer to the OpenCV documentation if you encounter issues.)

Running the Application
Ensure your webcam is connected and not in use by other applications.

Navigate to the MultipleFiles directory (if you haven't already):

bash

Run
Copy code
cd MultipleFiles
Run the main application script:

bash

Run
Copy code
python app.py
A new window titled 'Barcode Scanner' will appear, displaying your webcam feed.

🎮 Usage
Once the application is running:

Scan Barcodes: Hold a barcode in front of your webcam. If recognized, product details will be printed in the console, and a "beep" sound will play.
Quit Scanning: Press the 'q' key on your keyboard while the 'Barcode Scanner' window is active.
Clear Cart: Press the 'c' key on your keyboard while the 'Barcode Scanner' window is active to empty your shopping cart.
The application will display the final cart total when you quit.

📊 Product Data (data.csv)
The application uses data.csv as its product database. Each row represents a product with the following columns:

Product ID
Name
Brand
Price
DiscountedPrice
Category
SubCategory
Quantity
Description
BreadCrumbs
Barcode (Crucial for lookup)
You can modify this file to add, remove, or update products. Ensure that the Barcode column contains unique and correct barcode values for your products.

Important: Products with missing or invalid Price or DiscountedPrice values will be skipped during data loading. Products with missing Barcode values will also not be added to the internal database.

⚠️ Known Issues / Potential Improvements
Redundant main.c.py: The file MultipleFiles/main.c.py is a duplicate entry point and can be safely removed.
Sound File Path: The path to Sound.wav is hardcoded. It would be better to make this configurable in config.py.
Enhanced UI Feedback:
Currently, only console output indicates unrecognized barcodes. Visual cues (e.g., drawing a red box around unrecognized barcodes in the video feed) could be added.
Displaying the current cart total directly on the cv2.imshow window would improve user experience.
Centralized Cart Logic: For larger applications, centralizing cart management in a dedicated class or within BarcodeScannerApp rather than ConsoleUI could improve separation of concerns.
Logging: Implement Python's logging module for more robust error reporting and debugging.
🤝 Contributing
Contributions are welcome! If you have suggestions for improvements or find any bugs, please open an issue or submit a pull request.

📄 License
This project is open-source and available under the MIT License.

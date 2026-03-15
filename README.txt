
QR Food Coupon System

Steps to run:

1. Install Python packages
pip install -r requirements.txt

2. Generate QR codes
python generate_qr.py

This will create:
- qrcodes folder with unique QR codes
- food_data.csv database

3. Start scanner server
python app.py

4. Open browser
http://127.0.0.1:5000

Workflow:
Scan QR → Dinner 1 marked
Scan again → Dinner 2 marked
Scan again → Already used

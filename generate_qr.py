
import qrcode
import pandas as pd
import os
import socket

# CONFIGURATION
num_students = 1500

# Automatically find the local IP address
def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip

base_url = f"http://{get_ip()}:5000"

data = []

if not os.path.exists("qrcodes"):
    os.makedirs("qrcodes")

print(f"🔄 Generating QR Codes using URL: {base_url}/scan/STUDENT_ID")

for i in range(1, num_students + 1):
    student_id = f"EVT{i:03}"
    
    # CONTENT OF THE QR CODE (A direct link that the phone camera will follow)
    qr_content = f"{base_url}/scan/{student_id}"

    qr = qrcode.make(qr_content)
    qr.save(f"qrcodes/{student_id}.png")

    data.append({
        "id": student_id,
        "dinner1": 0,
        "dinner2": 0
    })

# Update the database to include new students without losing existing scan data
if os.path.exists("food_data.csv"):
    existing_df = pd.read_csv("food_data.csv")
    new_df = pd.DataFrame(data)
    
    # Merge existing data with new student IDs
    # This keeps existing 'dinner1' and 'dinner2' values for students who were already in the CSV
    updated_df = pd.merge(new_df[['id']], existing_df, on='id', how='left').fillna(0)
    
    # Ensure dinner columns are integers
    updated_df['dinner1'] = updated_df['dinner1'].astype(int)
    updated_df['dinner2'] = updated_df['dinner2'].astype(int)
    
    updated_df.to_csv("food_data.csv", index=False)
    print("✅ food_data.csv updated to 1500 students (existing progress preserved).")
else:
    df = pd.DataFrame(data)
    df.to_csv("food_data.csv", index=False)
    print("✅ food_data.csv created with 1500 students.")

print(f"✅ {num_students} QR Codes Generated Successfully!")
print("QR codes saved in /qrcodes folder")

import qrcode
from datetime import datetime

# Taking user details as input
upi_id = input("Enter your UPI ID: ")
name = input("Enter recipient name: ")
amount = input("Enter amount: ")
message = input("Enter payment message: ")

# Creating UPI payment URL
upi_url = (
    f"upi://pay?"
    f"pa={upi_id}&"
    f"pn={name}&"
    f"am={amount}&"
    f"cu=INR&"
    f"tn={message}"
)

# Generate QR Code
payment_qr = qrcode.make(upi_url)

# Create unique filename using date and time
time = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"payment_qr_{time}.png"

# Save QR Code
payment_qr.save(filename)

# Display QR Code
payment_qr.show()

print("\nPayment QR Code generated successfully!")
print(f"Saved as: {filename}")
# Smart UPI Payment QR Generator

A Python-based application that generates a UPI payment QR code using user-provided payment details.

## Features

- Accepts UPI ID as input
- Accepts recipient name
- Accepts payment amount
- Accepts payment message
- Generates a UPI payment QR code
- Saves the QR code as a PNG image
- Automatically adds a timestamp to the generated QR code filename

## Technologies Used

- Python
- QRCode Library

## Installation

Install the required library:

```bash
pip install qrcode[pil]

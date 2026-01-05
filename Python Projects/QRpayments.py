
import qrcode

# Your eSewa ID (phone or Gmail)
esewa_id = "9864674329"   # or "9864674329"

# Correct eSewa payment URL
esewa_url = f"https://my.esewa.com.np/?q=pay&to={esewa_id}"

# Create QR code
esewa_qr = qrcode.make(esewa_url)

# Save QR code image
esewa_qr.save("esewa_qr.png")

# Display the QR code
esewa_qr.show()


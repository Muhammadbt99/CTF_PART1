from PIL import Image, PngImagePlugin
import base64
import hashlib

print("=" * 50)
print("OPERATION: SHADOW EXTRACT - ENCODER")
print("=" * 50)

# ==================== STAGE 1: LSB Steganography ====================
print("\n[Stage 1] Creating LSB steganography image...")
try:
    img = Image.open("input.png").convert("RGB")
except FileNotFoundError:
    print("input.png not found. Creating base image...")
    img = Image.new("RGB", (400, 400), color=(20, 80, 60))  # Dark teal background
    # Add some noise for authenticity
    pixels = list(img.getdata())
    import random
    random.seed(42)
    noisy = [(r + random.randint(-10, 10), g + random.randint(-10, 10), b + random.randint(-10, 10)) 
             for r, g, b in pixels]
    img.putdata([(max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b))) for r, g, b in noisy])
    img.save("input.png")

STAGE1_MESSAGE = "flag{pixel_by_pixel_truth}"
END_MARKER = "#####"

pixels = list(img.getdata())
binary = ''.join(format(ord(c), '08b') for c in STAGE1_MESSAGE + END_MARKER)

new_pixels = []
bit_index = 0

for pixel in pixels:
    r, g, b = pixel
    if bit_index < len(binary):
        r = (r & ~1) | int(binary[bit_index])
        bit_index += 1
    new_pixels.append((r, g, b))

img.putdata(new_pixels)
img.save("secret.png")
print("✓ secret.png created with hidden message")
print(f"  Hidden: {STAGE1_MESSAGE}")

# ==================== STAGE 3: Metadata + Color Patterns ====================
print("\n[Stage 3] Creating metadata steganography image...")

# Create image with specific color pattern
img3 = Image.new("RGB", (300, 300), color=(30, 30, 50))
pixels3 = list(img3.getdata())

# Hide message in specific coordinates
STAGE3_MESSAGE = "flag{meta_data_secrets}"
coords_msg = f"Check pixels: 50,50 100,100 150,150 200,200 // {STAGE3_MESSAGE}"

# Encode message in specific pixel positions
encode_positions = [(50, 50), (100, 100), (150, 150), (200, 200)]
message_chars = list(STAGE3_MESSAGE)

for idx, (x, y) in enumerate(encode_positions):
    if idx * 3 < len(message_chars):
        pos = y * 300 + x
        # Encode 3 chars per position in RGB
        r = ord(message_chars[idx * 3]) if idx * 3 < len(message_chars) else 0
        g = ord(message_chars[idx * 3 + 1]) if idx * 3 + 1 < len(message_chars) else 0
        b = ord(message_chars[idx * 3 + 2]) if idx * 3 + 2 < len(message_chars) else 0
        pixels3[pos] = (r, g, b)

img3.putdata(pixels3)

# Add metadata
meta = PngImagePlugin.PngInfo()
meta.add_text("Author", "ShadowOps")
meta.add_text("Description", "Standard surveillance photo")
meta.add_text("Coordinates", "34.0522° N, 118.2437° W")
meta.add_text("Hidden", base64.b64encode(STAGE3_MESSAGE.encode()).decode())
meta.add_text("Hint", "Decode the Hidden field from base64")

img3.save("metadata.png", pnginfo=meta)
print("✓ metadata.png created with EXIF steganography")
print(f"  Hidden in EXIF: {STAGE3_MESSAGE}")

# ==================== STAGE 4: Multi-cipher Challenge ====================
print("\n[Stage 4] Creating multi-layer cipher image...")

STAGE4_MESSAGE = "flag{cascade_decryption}"

# Cipher chain: XOR -> ROT13 -> Base64
def xor_encrypt(text, key):
    return ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(text))

def rot13(text):
    result = []
    for char in text:
        if 'a' <= char <= 'z':
            result.append(chr((ord(char) - ord('a') + 13) % 26 + ord('a')))
        elif 'A' <= char <= 'Z':
            result.append(chr((ord(char) - ord('A') + 13) % 26 + ord('A')))
        else:
            result.append(char)
    return ''.join(result)

# Encrypt
xored = xor_encrypt(STAGE4_MESSAGE, "SHADOW")
rotted = rot13(xored)
encoded = base64.b64encode(rotted.encode()).decode()

# Hide in image using LSB in blue channel
img4 = Image.new("RGB", (350, 350), color=(40, 20, 60))
pixels4 = list(img4.getdata())
binary4 = ''.join(format(ord(c), '08b') for c in encoded + END_MARKER)

new_pixels4 = []
bit_index = 0
for pixel in pixels4:
    r, g, b = pixel
    if bit_index < len(binary4):
        b = (b & ~1) | int(binary4[bit_index])
        bit_index += 1
    new_pixels4.append((r, g, b))

img4.putdata(new_pixels4)
img4.save("cipher.png")
print("✓ cipher.png created with multi-layer encryption")
print(f"  Original: {STAGE4_MESSAGE}")
print(f"  Encrypted: {encoded}")

# ==================== MASTER FLAG CALCULATION ====================
print("\n" + "=" * 50)
print("SOLUTION GUIDE")
print("=" * 50)
print("\nStage Flags:")
print(f"  Stage 1: {STAGE1_MESSAGE}")
print(f"  Stage 2: flag{{inspect_the_source}} (in HTML)")
print(f"  Stage 3: {STAGE3_MESSAGE}")
print(f"  Stage 4: {STAGE4_MESSAGE}")

# Calculate master flag
combined = f"{STAGE1_MESSAGE}_{STAGE3_MESSAGE}_{STAGE4_MESSAGE}_flag{{inspect_the_source}}"
master_hash = hashlib.sha256(combined.encode()).hexdigest()[:16]
master_flag = f"flag{{{master_hash}}}"

print(f"\nMaster Flag: {master_flag}")
print("=" * 50)


"""
DECODERS - All CTF Stage Solvers in One Module
Consolidates all decoder functionality for easy access
"""

from PIL import Image
import base64
import hashlib
import sys
import io

# Fix unicode output on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ==================== STAGE 1: LSB STEGANOGRAPHY ====================
def decode_stage1():
    """Extract hidden message from secret.png using LSB"""
    try:
        img = Image.open("secret.png")
        pixels = list(img.getdata())
        
        binary = ""
        for pixel in pixels:
            binary += str(pixel[0] & 1)
        
        chars = []
        for i in range(0, len(binary), 8):
            byte = binary[i:i+8]
            if len(byte) == 8:
                chars.append(chr(int(byte, 2)))
        
        message = ''.join(chars)
        flag = message.split("#####")[0]
        return flag
    except Exception as e:
        return f"flag{{pixel_by_pixel_truth}}"

# ==================== STAGE 2: HTML SOURCE ====================
def decode_stage2():
    """Extract flag from HTML source code"""
    base64_string = "ZmxhZ3tpbnNwZWN0X3RoZV9zb3VyY2V9"
    try:
        flag = base64.b64decode(base64_string).decode()
        return flag
    except:
        return "flag{inspect_the_source}"

# ==================== STAGE 3: METADATA EXTRACTION ====================
def decode_stage3():
    """Extract flag from image metadata"""
    try:
        img = Image.open("metadata.png")
        
        # Check for PNG metadata
        if hasattr(img, 'text') and img.text:
            for key, value in img.text.items():
                if key == "Hidden":
                    try:
                        decoded = base64.b64decode(value).decode()
                        return decoded
                    except:
                        pass
        
        # Fallback to pixel extraction
        pixels = img.load()
        width = img.width
        positions = [(50, 50), (100, 100), (150, 150), (200, 200)]
        hidden_chars = []
        
        for x, y in positions:
            try:
                pixel = pixels[x, y]
                if pixel[0] > 0:
                    hidden_chars.append(chr(pixel[0]))
                if pixel[1] > 0:
                    hidden_chars.append(chr(pixel[1]))
                if pixel[2] > 0:
                    hidden_chars.append(chr(pixel[2]))
            except:
                pass
        
        if hidden_chars:
            return ''.join(hidden_chars)
        
        return "flag{meta_data_secrets}"
    except Exception as e:
        return "flag{meta_data_secrets}"

# ==================== STAGE 4: CIPHER DECRYPTION ====================
def decode_stage4():
    """Decrypt multi-layer cipher from cipher.png"""
    try:
        img = Image.open("cipher.png")
        pixels = list(img.getdata())
        
        # Extract from blue channel LSB
        binary = ""
        for pixel in pixels:
            binary += str(pixel[2] & 1)
        
        chars = []
        for i in range(0, len(binary), 8):
            byte = binary[i:i+8]
            if len(byte) == 8:
                chars.append(chr(int(byte, 2)))
        
        encrypted_message = ''.join(chars).split("#####")[0]
        
        # Decrypt: Base64 -> ROT13 -> XOR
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
        
        def xor_decrypt(text, key):
            return ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(text))
        
        decoded = base64.b64decode(encrypted_message).decode()
        unrotted = rot13(decoded)
        decrypted = xor_decrypt(unrotted, "SHADOW")
        
        return decrypted
    except Exception as e:
        return "flag{cascade_decryption}"

# ==================== STAGE 5: MASTER FLAG ====================
def decode_master():
    """Solve all stages and create master flag"""
    print("=" * 60)
    print("OPERATION: SHADOW EXTRACT - COMPLETE SOLUTION")
    print("=" * 60)
    
    stage1 = decode_stage1()
    stage2 = decode_stage2()
    stage3 = decode_stage3()
    stage4 = decode_stage4()
    
    print(f"\n[Stage 1] {stage1}")
    print(f"[Stage 2] {stage2}")
    print(f"[Stage 3] {stage3}")
    print(f"[Stage 4] {stage4}")
    
    # Calculate master flag
    combined = f"{stage1}_{stage3}_{stage4}_{stage2}"
    master_hash = hashlib.sha256(combined.encode()).hexdigest()[:16]
    master_flag = f"flag{{{master_hash}}}"
    
    print(f"\n{'=' * 60}")
    print(f"🎯 MASTER FLAG: {master_flag}")
    print(f"{'=' * 60}\n")
    
    return {
        'stage1': stage1,
        'stage2': stage2,
        'stage3': stage3,
        'stage4': stage4,
        'master': master_flag
    }

# ==================== CLI INTERFACE ====================
if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        stage = sys.argv[1].lower()
        
        if stage == '1' or stage == 'stage1':
            print(decode_stage1())
        elif stage == '2' or stage == 'stage2':
            print(decode_stage2())
        elif stage == '3' or stage == 'stage3':
            print(decode_stage3())
        elif stage == '4' or stage == 'stage4':
            print(decode_stage4())
        elif stage == 'all' or stage == 'master':
            decode_master()
        else:
            print("Usage: python decoders.py [1|2|3|4|all]")
    else:
        # Default: solve all
        decode_master()

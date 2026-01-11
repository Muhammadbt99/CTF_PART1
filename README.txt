# CTF Platform - Quick Reference

## 🚀 Launch
```bash
python app.py
# Go to http://localhost:5000
```

## 📋 Files (13 Essential)

**Web Interface:**
- index.html - Challenge page
- admin.html - Admin dashboard with decoders

**Backend:**
- app.py - Flask server with tool runner API

**Decoders:**
- decode.py - Stage 1 (LSB)
- decode_stage2.py - Stage 2 (HTML)
- metadata_extract.py - Stage 3 (Metadata)
- cipher_decode.py - Stage 4 (Cipher)
- solve_all.py - All stages

**Generator:**
- encode.py - Creates challenge images

**Config:**
- requirements.txt - Dependencies

**Challenges:**
- secret.png, metadata.png, cipher.png

## 🎯 Flags

- Stage 1: `flag{pixel_by_pixel_truth}`
- Stage 2: `flag{inspect_the_source}`
- Stage 3: `flag{meta_data_secrets}`
- Stage 4: `flag{cascade_decryption}`
- Master: `flag{5bdbe83c8ea4befe}`

## 🛠️ Admin Tools

In admin.html, click buttons to run decoders:
- ▶ Decode Stage 1
- ▶ Decode Stage 2
- ▶ Decode Stage 3
- ▶ Decode Stage 4
- ▶ Solve ALL Stages

Output appears in real-time, no server restart needed.

## 🎮 Player Flow

1. Go to http://localhost:5000
2. Read hints for each stage
3. Download challenge images
4. Use decoder tools or solve manually
5. Submit flags in HTML forms
6. Get instant feedback + points
7. Track progress on dashboard

## 📊 Scoring

- Stage 1: 100 pts
- Stage 2: 100 pts
- Stage 3: 150 pts
- Stage 4: 200 pts
- Master: 500 pts
- **Total: 1050 pts**

## ✅ Everything Works

All decoders tested and working with proper flag format.

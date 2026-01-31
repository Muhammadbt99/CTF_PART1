# Operation: Shadow Extract - CTF Challenge Platform

A browser-based Capture The Flag (CTF) challenge platform for learning cybersecurity concepts through practical steganography and cryptography challenges.

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Flask (`pip install flask`)
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation & Running

```bash
# Navigate to the project directory
cd d:\CTF_Mini

# Install dependencies (if not already installed)
pip install flask

# Start the server
python app.py
```

The server will start at: **http://localhost:5000**

## 📖 Website Navigation

The website is organized into 5 main pages:

### 1. **Home** (`/`)
Landing page introducing Operation: Shadow Extract. Learn about the mission, what you'll study, and why these cybersecurity skills matter.

**Contains:**
- Mission briefing and challenge overview
- Learning outcomes and competencies
- Feature highlights (6 progressive stages + master challenge)
- Call-to-action to start the challenges

### 2. **Challenges** (`/challenges`)
The main CTF interface where you solve all 6 stages and the master key challenge.

**Features:**
- Stage selection grid with difficulty levels
- Progress tracker (completion %, points earned)
- Stage-by-stage content with hints
- Embedded explanations of cryptographic/steganographic techniques
- Flag submission interface
- Real-time validation feedback
- Victory animation when all stages completed

**Stages:**
- Stage 0: Base64 Warmup (50 pts)
- Stage 1: LSB Steganography (100 pts)
- Stage 2: PNG Metadata (150 pts)
- Stage 3: EXIF Location Data (100 pts)
- Stage 4: Hidden Pattern Detection (100 pts)
- Stage 5: Caesar Cipher (100 pts)
- Master Key: Final Challenge (300 pts)

### 3. **Resources** (`/resources`)
Comprehensive tools and guides for solving the challenges.

**Contains:**
- **Online Tools** (no installation needed):
  - CyberChef - Multi-tool data converter
  - Stegsolve - Image steganography analyzer
  - Online EXIF viewer
  - Base64 decoder
  - Caesar cipher solver
  - Hex editor

- **Command-Line Tools** (optional, for advanced users):
  - Installation guides
  - Usage instructions
  - Examples

- **Stage-by-Stage Guidance:**
  - Specific hints for each challenge
  - Tool recommendations
  - Walkthrough tips
  - Common pitfalls to avoid

- **Learning Resources:**
  - OWASP Cheat Sheets
  - TryHackMe courses
  - HackTheBox challenges
  - PicoCTF beginner platform

### 4. **About** (`/about`)
Detailed information about the CTF platform and learning concepts.

**Contains:**
- Complete mission briefing and story
- Challenge overview and philosophy
- Scoring breakdown table
- Key features explanation
- Real-world applications (forensics, malware analysis, etc.)
- Frequently asked questions
- Technical specifications

### 5. **Leaderboard** (`/leaderboard`)
Track your personal progress, submission history, and statistics.

**Tabs:**
- **My Progress:** Current score, stages completed, progress bar
- **My Submissions:** View all flag attempts (correct/incorrect) with timestamps
- **Statistics:** Success rate, total attempts, completion percentage, stage breakdown

## 🎮 How to Solve Challenges

### General Process

1. **Read the Challenge** - Understand what technique is being tested
2. **Analyze the Hints** - Each challenge has helpful hints built-in
3. **Use Tools** - Open the Resources page to find recommended tools
4. **Experiment** - Try different approaches
5. **Submit Flag** - Type your answer in `flag{...}` format
6. **Get Feedback** - The system tells you if you're correct and offers hints if wrong

### Example: Stage 0 (Base64)

```
1. Read the hint: "Look for base64 encoded text in HTML comments"
2. Right-click page → "View Page Source"
3. Find encoded text: VGhlIGZsYWcgaXM6IHNlY3JldF9tZXNzYWdl
4. Visit CyberChef or online base64 decoder
5. Paste and decode
6. Format result as: flag{...}
7. Submit!
```

## 🔐 Flag Format

All flags follow this format:
```
flag{message_or_answer}
```

Examples:
- `flag{welcome_to_ctf}`
- `flag{pixel_by_pixel_truth}`
- `flag{agent_abeer_unlocked}`

**Important:** 
- Flags are case-sensitive
- Include the `flag{` prefix and `}` suffix
- No spaces before/after the braces
- All text inside is lowercase

## 💾 Progress Saving

Your progress is automatically saved in your browser's **LocalStorage**:
- Refresh the page anytime - your progress remains
- Each browser/device has separate progress
- Clear browser data will reset progress
- Use "Play Again" button to restart completely

## 📊 Scoring System

| Stage | Challenge | Points |
|-------|-----------|--------|
| 0 | Base64 Warmup | 50 |
| 1 | LSB Steganography | 100 |
| 2 | PNG Metadata | 150 |
| 3 | EXIF Location Data | 100 |
| 4 | Hidden Pattern Detection | 100 |
| 5 | Caesar Cipher | 100 |
| Master | Final Challenge - Agent Abeer | 300 |
| **TOTAL** | | **850** |

## 🛠️ Useful Tools & Commands

### Online Tools (Recommended for Beginners)
- **CyberChef:** https://gchq.github.io/CyberChef/
- **Stegsolve:** https://www.javawebstart.com/stegsolve/
- **ExifTool Online:** https://exif.regex.info/exif.cgi

### Command-Line Tools (Advanced)
```bash
# Extract EXIF data
exiftool image.jpg

# Analyze PNG structure
pngcheck -v image.png

# View image information
identify -verbose image.png

# Run Stegsolve
java -jar Stegsolve.jar
```

## ❓ Frequently Asked Questions

**Q: Do I need hacking experience?**
A: No! Stage 0 is an easy warmup. Resources guide you through each technique.

**Q: Can I get hints?**
A: Yes! Each challenge has built-in hints, plus the Resources page has detailed guides.

**Q: What if I get stuck?**
A: Check the Resources page for tool guides and stage-specific strategies. Try different approaches!

**Q: How long does it take?**
A: Most players complete the 6 main stages in 1-3 hours. The Master Key takes additional time.

**Q: Can I restart?**
A: Yes! Click "Play Again" or clear browser data to reset progress.

**Q: Is there a time limit?**
A: No! Work at your own pace. No time pressure.

## 🎓 What You'll Learn

### Cybersecurity Concepts
- **Steganography** - Hiding data in plain sight
- **Cryptography** - Encryption and decryption basics
- **Metadata Analysis** - Extracting hidden file information
- **Digital Forensics** - Investigating and analyzing data
- **Pattern Recognition** - Detecting anomalies in data

### Practical Skills
- Using professional security tools
- Analyzing images and files
- Decrypting encoded messages
- Thinking like a digital detective

### Real-World Applications
- Malware detection and analysis
- Criminal investigations
- Privacy protection (removing EXIF from photos)
- Secure communication design
- Data loss prevention

## 🔒 Privacy & Data

- All progress stored **locally in your browser**
- No personal data collected
- No login required
- Server stores submission attempts for analytics only
- No tracking or analytics

## 🐛 Troubleshooting

**Server won't start:**
- Ensure Python is installed: `python --version`
- Install Flask: `pip install flask`
- Check if port 5000 is available

**Page won't load:**
- Refresh the page (Ctrl+F5)
- Check browser console (F12) for errors
- Ensure server is running

**Progress not saving:**
- Check if LocalStorage is enabled
- Try a different browser
- Clear browser cache and reload

**Flag validation failing:**
- Ensure correct format: `flag{answer}`
- Check for extra spaces or special characters
- Try different case variations
- Re-read the challenge hint

## 📞 Support

For issues or questions:
1. Check the **About** page FAQ section
2. Review the **Resources** page guides
3. Check challenge-specific hints
4. Try a different tool from the resources

## 📝 System Requirements

- **Browser:** Any modern browser (Chrome, Firefox, Safari, Edge)
- **Python:** 3.7 or higher
- **RAM:** 100MB minimum
- **Disk Space:** 50MB
- **Network:** Localhost only (no internet required)

## 🏆 Challenge Complete!

When you complete all 7 challenges, you'll unlock the **AGENT ABEER** designation and see a victory screen with your total score out of 850 points.

Good luck, and happy hacking! 🕵️

---

**Operation: Shadow Extract** - A CTF Challenge Platform for Cybersecurity Learning

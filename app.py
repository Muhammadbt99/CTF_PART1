"""
OPERATION: SHADOW EXTRACT - Flag Validation Server
Flask backend for CTF challenge flag submission and validation
"""

from flask import Flask, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__, static_folder='.', static_url_path='')

# Correct flags
CORRECT_FLAGS = {
    'stage0': 'flag{welcome_to_ctf}',
    'stage1': 'flag{pixel_by_pixel_truth}',
    'stage2': 'flag{meta_data_secrets}',
    'stage3': 'flag{exif_location}',
    'stage4': 'flag{hidden_pattern}',
    'stage5': 'flag{caesar_shift}',
    'master': 'flag{agent_abeer_unlocked}'
}

STAGE_POINTS = {
    'stage0': 50,
    'stage1': 100,
    'stage2': 150,
    'stage3': 100,
    'stage4': 100,
    'stage5': 100,
    'master': 300
}

# Store submissions
SUBMISSIONS_FILE = 'submissions.json'

def load_submissions():
    """Load submissions from file"""
    default = {
        'stage0': [],
        'stage1': [],
        'stage2': [],
        'stage3': [],
        'stage4': [],
        'stage5': [],
        'master': []
    }
    
    if os.path.exists(SUBMISSIONS_FILE):
        try:
            with open(SUBMISSIONS_FILE, 'r') as f:
                data = json.load(f)
                # Ensure all stages exist
                for stage in default:
                    if stage not in data:
                        data[stage] = []
                return data
        except:
            return default
    return default

def save_submissions(submissions):
    """Save submissions to file"""
    with open(SUBMISSIONS_FILE, 'w') as f:
        json.dump(submissions, f, indent=2)

@app.route('/')
def index():
    """Serve the home page"""
    with open('home.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/home')
def home():
    """Serve the home page"""
    with open('home.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/challenges')
def challenges():
    """Serve the challenges page"""
    with open('challenges.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/resources')
def resources():
    """Serve the resources page"""
    with open('resources.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/about')
def about():
    """Serve the about page"""
    with open('about.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/leaderboard')
def leaderboard_page():
    """Serve the leaderboard page"""
    with open('leaderboard.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/api/validate', methods=['POST'])
def validate_flag():
    """
    Validate submitted flag
    Expects: {"stage": "stage1", "flag": "flag{...}"}
    Returns: {"correct": bool, "message": str, "points": int}
    """
    data = request.json
    stage = data.get('stage', '').lower()
    submitted_flag = data.get('flag', '').strip()
    
    # Validate input
    if not stage or not submitted_flag:
        return jsonify({
            'correct': False,
            'message': 'Invalid input'
        }), 400
    
    if stage not in CORRECT_FLAGS:
        return jsonify({
            'correct': False,
            'message': f'Unknown stage: {stage}'
        }), 400
    
    # Check flag
    is_correct = submitted_flag == CORRECT_FLAGS[stage]
    
    # Record submission
    submissions = load_submissions()
    if stage not in submissions:
        submissions[stage] = []
    
    submissions[stage].append({
        'timestamp': datetime.now().isoformat(),
        'flag': submitted_flag,
        'correct': is_correct
    })
    save_submissions(submissions)
    
    # Prepare response
    if is_correct:
        return jsonify({
            'correct': True,
            'message': f'✓ Correct! You earned {STAGE_POINTS[stage]} points.',
            'points': STAGE_POINTS[stage]
        })
    else:
        # Give hints on incorrect submissions
        if len(submitted_flag) < 5:
            hint = "Flag seems too short. Format: flag{...}"
        elif not submitted_flag.startswith('flag{'):
            hint = "Flag should start with 'flag{'"
        elif not submitted_flag.endswith('}'):
            hint = "Flag should end with '}'"
        else:
            hint = "Flag is incorrect. Keep analyzing!"
        
        return jsonify({
            'correct': False,
            'message': f'✗ Incorrect. {hint}',
            'points': 0
        })

@app.route('/api/submissions')
def get_submissions():
    """Get all submissions (for admin/monitoring)"""
    submissions = load_submissions()
    return jsonify(submissions)

@app.route('/api/leaderboard')
def get_leaderboard_api():
    """
    Get leaderboard stats (API endpoint for JSON)
    """
    submissions = load_submissions()
    
    # Calculate stats
    stats = {
        'total_attempts': sum(len(v) for v in submissions.values()),
        'correct_submissions': sum(sum(1 for s in v if s['correct']) for v in submissions.values()),
        'stages_solved': {stage: any(s['correct'] for s in subs) for stage, subs in submissions.items()},
        'points': sum(STAGE_POINTS[stage] for stage, subs in submissions.items() if subs and any(s['correct'] for s in subs))
    }
    
    return jsonify(stats)

@app.route('/api/hint/<stage>')
def get_hint(stage):
    """Get hint for a specific stage"""
    hints = {
        'stage1': 'Extract the LSB (Least Significant Bit) from the red channel of each pixel in secret.png. Use Python PIL or manual bit operations.',
        'stage2': 'View the HTML page source (Ctrl+U in browser). Look for base64 encoded text or hidden comments.',
        'stage3': 'Use metadata_extract.py or check PNG metadata tags. The flag is in base64 format in EXIF data.',
        'stage4': 'Extract LSB from blue channel → base64 decode → ROT13 → XOR with key "SHADOW"',
        'master': 'Combine all 4 stage flags in order. Hash with SHA256. Take first 16 characters. Format as flag{...}'
    }
    
    if stage.lower() in hints:
        return jsonify({'hint': hints[stage.lower()]})
    return jsonify({'hint': 'Unknown stage'}), 404

@app.route('/api/solution')
def get_solution():
    """Get the full solution (only show if all flags solved)"""
    submissions = load_submissions()
    
    # Check if all stages are solved
    all_solved = all(
        any(s['correct'] for s in submissions.get(stage, []))
        for stage in CORRECT_FLAGS.keys()
    )
    
    if not all_solved:
        return jsonify({'error': 'Not all challenges completed yet'}), 403
    
    return jsonify({
        'solutions': CORRECT_FLAGS,
        'message': 'Congratulations! You solved all stages!'
    })

# Error handlers
@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({'error': 'Server error'}), 500

if __name__ == '__main__':
    print("=" * 60)
    print("OPERATION: SHADOW EXTRACT - FLAG VALIDATION SERVER")
    print("=" * 60)
    print("\n🚀 Server starting on http://localhost:5000")
    print("\nAPI Endpoints:")
    print("  POST /api/validate - Submit and validate flags")
    print("  GET  /api/submissions - View all submissions")
    print("  GET  /api/leaderboard - View stats")
    print("  GET  /api/hint/<stage> - Get hint for stage")
    print("  GET  /api/solution - Get solution (if all solved)")
    print("\n" + "=" * 60)
    
    app.run(debug=False, host='localhost', port=5000)

"""
OPERATION: SHADOW EXTRACT - Flag Validation Server
Flask backend for CTF challenge flag submission and validation
"""

from flask import Flask, render_template, request, jsonify, send_file
import json
import os
from datetime import datetime
from pathlib import Path
from decoders import decode_stage1, decode_stage2, decode_stage3, decode_stage4, decode_master

app = Flask(__name__, static_folder='.', static_url_path='')

# Correct flags
CORRECT_FLAGS = {
    'stage1': 'flag{pixel_by_pixel_truth}',
    'stage2': 'flag{inspect_the_source}',
    'stage3': 'flag{meta_data_secrets}',
    'stage4': 'flag{cascade_decryption}',
    'master': 'flag{5bdbe83c8ea4befe}'
}

STAGE_POINTS = {
    'stage1': 100,
    'stage2': 100,
    'stage3': 150,
    'stage4': 200,
    'master': 500
}

# Store submissions
SUBMISSIONS_FILE = 'submissions.json'

def load_submissions():
    """Load submissions from file"""
    default = {
        'stage1': [],
        'stage2': [],
        'stage3': [],
        'stage4': [],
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
    """Serve the main challenge page"""
    return send_file('index.html')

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
def get_leaderboard():
    """
    Get leaderboard (in a real CTF, would track users)
    For now, shows current session stats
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

@app.route('/api/run-tool', methods=['POST'])
def run_tool():
    """Run decoder tools and return output"""
    data = request.json
    tool = data.get('tool', '').lower()
    
    try:
        if tool == 'stage1':
            flag = decode_stage1()
            return jsonify({'output': f'✓ Stage 1 Flag Extracted:\n\n{flag}', 'flag': flag})
        
        elif tool == 'stage2':
            flag = decode_stage2()
            return jsonify({'output': f'✓ Stage 2 Flag Extracted:\n\n{flag}', 'flag': flag})
        
        elif tool == 'stage3':
            flag = decode_stage3()
            return jsonify({'output': f'✓ Stage 3 Flag Extracted:\n\n{flag}', 'flag': flag})
        
        elif tool == 'stage4':
            flag = decode_stage4()
            return jsonify({'output': f'✓ Stage 4 Flag Extracted:\n\n{flag}', 'flag': flag})
        
        elif tool == 'all':
            result = decode_master()
            output = f"""
Stage 1: {result['stage1']}
Stage 2: {result['stage2']}
Stage 3: {result['stage3']}
Stage 4: {result['stage4']}

{'═' * 40}
MASTER FLAG: {result['master']}
{'═' * 40}
"""
            return jsonify({'output': output})
        
        else:
            return jsonify({'error': f'Unknown tool: {tool}'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/static/<path:filename>')
def serve_static(filename):
    """Serve static files (images, etc)"""
    return send_file(filename)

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

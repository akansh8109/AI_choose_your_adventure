from flask import Flask, render_template, request, jsonify
from utils import generate_story_segment, generate_choices
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start_story', methods=['POST'])
def start_story():
    try:
        data = request.get_json()
        
        genre = data.get('genre', '').strip()
        protagonist = data.get('protagonist', '').strip()
        setting = data.get('setting', '').strip()
        theme = data.get('theme', '').strip()
        
        # Validate required fields
        if not all([genre, protagonist, setting, theme]):
            return jsonify({
                'success': False,
                'error': 'All fields are required'
            }), 400
        
        # Generate initial story segment
        story_segment = generate_story_segment(genre, protagonist, setting, theme, is_beginning=True)
        
        # Generate choices for the first segment
        choices = generate_choices(story_segment, genre)
        
        return jsonify({
            'success': True,
            'story_segment': story_segment,
            'choices': choices,
            'story_id': f"story_{genre}_{protagonist.replace(' ', '_')}"
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/continue_story', methods=['POST'])
def continue_story():
    try:
        data = request.get_json()
        
        current_story = data.get('current_story', '').strip()
        selected_choice = data.get('selected_choice', '').strip()
        genre = data.get('genre', '').strip()
        protagonist = data.get('protagonist', '').strip()
        
        # Validate required fields
        if not all([current_story, selected_choice, genre, protagonist]):
            return jsonify({
                'success': False,
                'error': 'All fields are required'
            }), 400
        
        # Generate next story segment based on the choice
        next_segment = generate_story_segment(genre, protagonist, "", "", is_beginning=False, 
                                            current_story=current_story, choice=selected_choice)
        
        # Generate new choices for the next segment
        new_choices = generate_choices(next_segment, genre)
        
        return jsonify({
            'success': True,
            'story_segment': next_segment,
            'choices': new_choices
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/end_story', methods=['POST'])
def end_story():
    try:
        data = request.get_json()
        
        full_story = data.get('full_story', '').strip()
        genre = data.get('genre', '').strip()
        protagonist = data.get('protagonist', '').strip()
        
        # Generate a conclusion based on the full story
        conclusion = generate_story_segment(genre, protagonist, "", "", is_beginning=False, 
                                          current_story=full_story, is_ending=True)
        
        return jsonify({
            'success': True,
            'conclusion': conclusion,
            'filename': f"adventure_story_{protagonist.replace(' ', '_')}.txt"
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)

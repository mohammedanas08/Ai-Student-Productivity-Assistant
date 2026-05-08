"""
AI Module
Handles AI-powered suggestions using OpenAI API or simulated responses
"""

import random

def call_openai_api(api_key, prompt):
    """
    Call OpenAI API for AI-generated suggestions
    """
    try:
        import requests
        
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        
        data = {
            'model': 'gpt-3.5-turbo',
            'messages': [
                {
                    'role': 'system',
                    'content': 'You are a helpful study assistant that provides concise, motivational advice for students.'
                },
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
            'max_tokens': 200,
            'temperature': 0.7
        }
        
        response = requests.post(
            'https://api.openai.com/v1/chat/completions',
            headers=headers,
            json=data,
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            return result['choices'][0]['message']['content'].strip()
        else:
            print(f"⚠️ API Error: {response.status_code}. Using simulated AI.")
            return None
    
    except ImportError:
        print("⚠️ 'requests' library not found. Using simulated AI.")
        return None
    except Exception as e:
        print(f"⚠️ API call failed: {e}. Using simulated AI.")
        return None

def generate_simulated_suggestions(user_data, study_plan):
    """
    Generate AI-like suggestions using templates and logic
    """
    subjects = user_data['subjects']
    total_time = user_data['available_time']
    
    # Study tips based on time available
    time_tips = {
        'short': [
            "Focus on high-priority topics first to maximize your limited time.",
            "Use active recall techniques - test yourself instead of just reading.",
            "Take brief breaks to maintain focus during your study session."
        ],
        'medium': [
            "Balance your time between understanding concepts and practicing problems.",
            "Start with the most challenging subject when your mind is fresh.",
            "Use the Pomodoro technique to maintain consistent productivity."
        ],
        'long': [
            "You have good study time - pace yourself and take regular breaks.",
            "Review previous topics before starting new ones for better retention.",
            "Mix different subjects to keep your mind engaged and avoid fatigue."
        ]
    }
    
    # Determine time category
    if total_time < 3:
        time_category = 'short'
    elif total_time < 6:
        time_category = 'medium'
    else:
        time_category = 'long'
    
    # Priority-based tips
    high_priority_subjects = [s['name'] for s in subjects if s['priority'] == 'high']
    
    priority_tip = ""
    if high_priority_subjects:
        priority_tip = f"Focus extra attention on {', '.join(high_priority_subjects)} - your high-priority subject(s)."
    
    # Motivational quotes
    motivational_quotes = [
        "Consistency beats intensity. Small daily progress leads to big results!",
        "Every expert was once a beginner. Keep pushing forward!",
        "Success is the sum of small efforts repeated day in and day out.",
        "Don't watch the clock; do what it does. Keep going!",
        "The secret to getting ahead is getting started. You've got this!",
        "Study smart, not just hard. Quality over quantity!",
        "Your future self will thank you for the effort you put in today.",
        "Believe in yourself and all that you are capable of achieving!"
    ]
    
    # Study optimization tips
    optimization_tips = [
        "Start with high-priority subjects when your energy is highest.",
        "Use active learning: summarize concepts in your own words.",
        "Practice spaced repetition - review material at increasing intervals.",
        "Eliminate distractions: put your phone away during study sessions.",
        "Stay hydrated and take short walks during breaks.",
        "Teach concepts to someone else - it's the best way to learn.",
        "Create mind maps or diagrams to visualize connections.",
        "Set specific goals for each study session."
    ]
    
    # Topic-specific suggestions
    topic_suggestions = []
    for subject in subjects:
        topics_str = ', '.join(subject['topics'][:2])  # First 2 topics
        if len(subject['topics']) > 2:
            topics_str += f", and {len(subject['topics']) - 2} more"
        
        topic_suggestions.append(
            f"For {subject['name']}: Focus on {topics_str}. "
            f"{'This is high priority - allocate your best focus time here.' if subject['priority'] == 'high' else ''}"
        )
    
    return {
        'study_tip': random.choice(time_tips[time_category]),
        'priority_advice': priority_tip if priority_tip else random.choice(optimization_tips),
        'motivation': random.choice(motivational_quotes),
        'optimization': random.choice(optimization_tips),
        'topic_suggestions': topic_suggestions[:3]  # Limit to 3
    }

def generate_ai_suggestions(user_data, study_plan):
    """
    Main function to generate AI suggestions
    Uses OpenAI API if key provided, otherwise simulates AI
    """
    api_key = user_data.get('api_key')
    
    if api_key:
        # Try to use OpenAI API
        subjects_list = ', '.join([s['name'] for s in user_data['subjects']])
        total_time = user_data['available_time']
        
        prompt = f"""I'm a student planning to study these subjects: {subjects_list}. 
I have {total_time} hours available. 
Provide 3 concise tips:
1. A study strategy tip
2. Time management advice
3. A motivational message

Keep each tip to one sentence."""
        
        api_response = call_openai_api(api_key, prompt)
        
        if api_response:
            # Parse API response
            lines = [line.strip() for line in api_response.split('\n') if line.strip()]
            
            return {
                'study_tip': lines[0] if len(lines) > 0 else "Focus on understanding, not memorizing.",
                'priority_advice': lines[1] if len(lines) > 1 else "Start with high-priority subjects.",
                'motivation': lines[2] if len(lines) > 2 else "You've got this!",
                'optimization': "Use active recall and spaced repetition for better retention.",
                'topic_suggestions': [],
                'source': 'OpenAI API'
            }
    
    # Use simulated AI
    suggestions = generate_simulated_suggestions(user_data, study_plan)
    suggestions['source'] = 'Simulated AI'
    return suggestions

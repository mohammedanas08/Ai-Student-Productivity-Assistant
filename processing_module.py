"""
Processing Module
Contains logic for organizing tasks and creating study plans
"""

from datetime import datetime, timedelta

def calculate_time_allocation(subjects, total_time):
    """
    Distribute study time across subjects based on priority
    High priority: 50% more time
    Medium priority: normal time
    Low priority: 50% less time
    """
    # Calculate priority weights
    priority_weights = {
        'high': 1.5,
        'medium': 1.0,
        'low': 0.5
    }
    
    # Calculate total weight
    total_weight = sum(priority_weights[s['priority']] for s in subjects)
    
    # Allocate time proportionally
    time_allocation = []
    
    for subject in subjects:
        weight = priority_weights[subject['priority']]
        allocated_time = (weight / total_weight) * total_time
        
        time_allocation.append({
            'subject': subject['name'],
            'priority': subject['priority'],
            'topics': subject['topics'],
            'allocated_time': round(allocated_time, 2)
        })
    
    return time_allocation

def create_pomodoro_sessions(allocated_time, topics):
    """
    Break study time into Pomodoro sessions (25 min study + 5 min break)
    """
    sessions = []
    total_minutes = allocated_time * 60
    
    # Distribute time across topics
    time_per_topic = total_minutes / len(topics)
    
    for topic in topics:
        topic_minutes = time_per_topic
        topic_sessions = []
        
        while topic_minutes > 0:
            if topic_minutes >= 25:
                # Full Pomodoro session
                topic_sessions.append({
                    'duration': 25,
                    'type': 'study',
                    'break': 5 if topic_minutes > 25 else 0
                })
                topic_minutes -= 30  # 25 min study + 5 min break
            else:
                # Partial session
                topic_sessions.append({
                    'duration': int(topic_minutes),
                    'type': 'study',
                    'break': 0
                })
                topic_minutes = 0
        
        sessions.append({
            'topic': topic,
            'sessions': topic_sessions,
            'total_time': round(time_per_topic / 60, 2)
        })
    
    return sessions

def generate_schedule(time_allocation):
    """
    Generate a time-based schedule starting from current time
    """
    schedule = []
    current_time = datetime.now()
    
    # Sort by priority (high first)
    priority_order = {'high': 0, 'medium': 1, 'low': 2}
    sorted_allocation = sorted(time_allocation, key=lambda x: priority_order[x['priority']])
    
    for item in sorted_allocation:
        subject_schedule = {
            'subject': item['subject'],
            'priority': item['priority'],
            'start_time': current_time.strftime('%I:%M %p'),
            'sessions': []
        }
        
        # Create Pomodoro sessions
        pomodoro_sessions = create_pomodoro_sessions(item['allocated_time'], item['topics'])
        
        for session_group in pomodoro_sessions:
            topic_start = current_time
            
            for session in session_group['sessions']:
                session_info = {
                    'topic': session_group['topic'],
                    'start': current_time.strftime('%I:%M %p'),
                    'duration': session['duration'],
                    'type': session['type']
                }
                
                current_time += timedelta(minutes=session['duration'])
                session_info['end'] = current_time.strftime('%I:%M %p')
                
                subject_schedule['sessions'].append(session_info)
                
                # Add break if applicable
                if session['break'] > 0:
                    current_time += timedelta(minutes=session['break'])
        
        subject_schedule['end_time'] = current_time.strftime('%I:%M %p')
        schedule.append(subject_schedule)
    
    return schedule

def create_study_plan(user_data):
    """
    Main function to create complete study plan
    """
    subjects = user_data['subjects']
    available_time = user_data['available_time']
    
    # Calculate time allocation
    time_allocation = calculate_time_allocation(subjects, available_time)
    
    # Generate schedule
    schedule = generate_schedule(time_allocation)
    
    # Create summary
    plan = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %I:%M %p'),
        'total_time': available_time,
        'subjects': time_allocation,
        'schedule': schedule,
        'total_subjects': len(subjects),
        'priority_breakdown': {
            'high': len([s for s in subjects if s['priority'] == 'high']),
            'medium': len([s for s in subjects if s['priority'] == 'medium']),
            'low': len([s for s in subjects if s['priority'] == 'low'])
        }
    }
    
    return plan

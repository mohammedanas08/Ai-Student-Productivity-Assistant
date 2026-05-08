"""
Output Module
Handles displaying and saving study plans
"""

import json
import csv
import os
from datetime import datetime

def display_plan(study_plan, ai_suggestions):
    """
    Display the study plan in a formatted way
    """
    print("\n" + "="*60)
    print("📅 YOUR PERSONALIZED DAILY STUDY PLAN")
    print("="*60)
    print(f"Created: {study_plan['timestamp']}")
    print(f"Total Study Time: {study_plan['total_time']} hours")
    print(f"Subjects: {study_plan['total_subjects']}")
    
    # Priority breakdown
    pb = study_plan['priority_breakdown']
    print(f"Priority: {pb['high']} High | {pb['medium']} Medium | {pb['low']} Low")
    
    print("\n" + "-"*60)
    print("⏰ DETAILED SCHEDULE")
    print("-"*60)
    
    # Display schedule
    for subject_schedule in study_plan['schedule']:
        print(f"\n📚 {subject_schedule['subject'].upper()} ({subject_schedule['priority']} priority)")
        print(f"   Time: {subject_schedule['start_time']} - {subject_schedule['end_time']}")
        
        # Group sessions by topic
        current_topic = None
        for session in subject_schedule['sessions']:
            if session['topic'] != current_topic:
                print(f"\n   📖 {session['topic']}")
                current_topic = session['topic']
            
            print(f"      • {session['start']} - {session['end']} ({session['duration']} min)")
    
    # Display AI suggestions
    print("\n" + "="*60)
    print("🤖 AI-POWERED SUGGESTIONS")
    print("="*60)
    
    print(f"\n💡 Study Strategy:")
    print(f"   {ai_suggestions['study_tip']}")
    
    print(f"\n⏰ Time Management:")
    print(f"   {ai_suggestions['priority_advice']}")
    
    print(f"\n🎯 Optimization Tip:")
    print(f"   {ai_suggestions['optimization']}")
    
    if ai_suggestions.get('topic_suggestions'):
        print(f"\n📝 Topic-Specific Advice:")
        for suggestion in ai_suggestions['topic_suggestions']:
            print(f"   • {suggestion}")
    
    print(f"\n🔥 Motivation:")
    print(f"   {ai_suggestions['motivation']}")
    
    print(f"\n   (Source: {ai_suggestions.get('source', 'AI')})")
    
    print("\n" + "="*60)

def save_plan_json(study_plan, ai_suggestions, user_data, filename):
    """
    Save study plan to JSON file
    """
    # Create directory if it doesn't exist
    os.makedirs('saved_plans', exist_ok=True)
    
    # Combine all data
    full_data = {
        'study_plan': study_plan,
        'ai_suggestions': ai_suggestions,
        'user_input': {
            'subjects': user_data['subjects'],
            'available_time': user_data['available_time']
        }
    }
    
    filepath = os.path.join('saved_plans', filename)
    
    with open(filepath, 'w') as f:
        json.dump(full_data, f, indent=2)
    
    return filepath

def save_plan_csv(study_plan, filename):
    """
    Save study plan schedule to CSV file
    """
    # Create directory if it doesn't exist
    os.makedirs('saved_plans', exist_ok=True)
    
    filepath = os.path.join('saved_plans', filename)
    
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        
        # Write header
        writer.writerow(['Subject', 'Priority', 'Topic', 'Start Time', 'End Time', 'Duration (min)'])
        
        # Write schedule data
        for subject_schedule in study_plan['schedule']:
            for session in subject_schedule['sessions']:
                writer.writerow([
                    subject_schedule['subject'],
                    subject_schedule['priority'],
                    session['topic'],
                    session['start'],
                    session['end'],
                    session['duration']
                ])
    
    return filepath

def save_plan(study_plan, ai_suggestions, user_data):
    """
    Save study plan in both JSON and CSV formats
    """
    # Generate filename with timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    # Save JSON
    json_filename = f"study_plan_{timestamp}.json"
    json_path = save_plan_json(study_plan, ai_suggestions, user_data, json_filename)
    print(f"   📄 JSON saved: {json_path}")
    
    # Save CSV
    csv_filename = f"study_plan_{timestamp}.csv"
    csv_path = save_plan_csv(study_plan, csv_filename)
    print(f"   📊 CSV saved: {csv_path}")
    
    return json_path, csv_path

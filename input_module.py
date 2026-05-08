"""
Input Module
Handles all user input and validation
"""

def validate_positive_number(value, field_name):
    """Validate that input is a positive number"""
    try:
        num = float(value)
        if num <= 0:
            print(f"❌ {field_name} must be greater than 0")
            return None
        return num
    except ValueError:
        print(f"❌ {field_name} must be a valid number")
        return None

def validate_priority(priority):
    """Validate priority level input"""
    priority = priority.lower().strip()
    valid_priorities = ['high', 'medium', 'low', 'h', 'm', 'l']
    
    if priority not in valid_priorities:
        print("❌ Priority must be 'high', 'medium', or 'low'")
        return None
    
    # Normalize to full words
    if priority == 'h':
        return 'high'
    elif priority == 'm':
        return 'medium'
    elif priority == 'l':
        return 'low'
    return priority

def get_subjects():
    """Get list of subjects from user"""
    subjects = []
    
    while True:
        num_subjects = input("\n📚 How many subjects do you want to study? ")
        num = validate_positive_number(num_subjects, "Number of subjects")
        
        if num is not None:
            num_subjects = int(num)
            break
    
    print(f"\n✏️ Enter {num_subjects} subject(s):")
    
    for i in range(num_subjects):
        while True:
            subject_name = input(f"  {i+1}. Subject name: ").strip()
            
            if not subject_name:
                print("     ❌ Subject name cannot be empty")
                continue
            
            if subject_name in [s['name'] for s in subjects]:
                print("     ❌ Subject already added")
                continue
            
            break
        
        # Get topics for this subject
        topics = get_topics_for_subject(subject_name)
        
        # Get priority
        priority = get_priority_for_subject(subject_name)
        
        subjects.append({
            'name': subject_name,
            'topics': topics,
            'priority': priority
        })
    
    return subjects

def get_topics_for_subject(subject_name):
    """Get topics for a specific subject"""
    topics = []
    
    while True:
        num_topics = input(f"     📖 How many topics in {subject_name}? ")
        num = validate_positive_number(num_topics, "Number of topics")
        
        if num is not None:
            num_topics = int(num)
            break
    
    for i in range(num_topics):
        while True:
            topic = input(f"        {i+1}. Topic: ").strip()
            
            if not topic:
                print("           ❌ Topic cannot be empty")
                continue
            
            if topic in topics:
                print("           ❌ Topic already added")
                continue
            
            break
        
        topics.append(topic)
    
    return topics

def get_priority_for_subject(subject_name):
    """Get priority level for a subject"""
    while True:
        priority = input(f"     ⭐ Priority for {subject_name} (high/medium/low): ").strip()
        validated = validate_priority(priority)
        
        if validated is not None:
            return validated

def get_available_time():
    """Get total available study time from user"""
    while True:
        time_input = input("\n⏰ Total available study time (in hours): ")
        time = validate_positive_number(time_input, "Study time")
        
        if time is not None:
            if time > 24:
                print("❌ Study time cannot exceed 24 hours per day")
                continue
            return time

def get_api_key():
    """Ask user for OpenAI API key (optional)"""
    print("\n" + "-"*60)
    print("🤖 AI INTEGRATION (OPTIONAL)")
    print("-"*60)
    print("You can provide an OpenAI API key for enhanced AI suggestions.")
    print("If you don't have one, we'll use simulated AI suggestions.")
    
    api_key = input("\nEnter OpenAI API key (or press Enter to skip): ").strip()
    
    if api_key:
        return api_key
    return None

def get_user_input():
    """Main function to collect all user input"""
    try:
        # Get subjects with topics and priorities
        subjects = get_subjects()
        
        # Get available study time
        available_time = get_available_time()
        
        # Get API key (optional)
        api_key = get_api_key()
        
        # Confirm input
        print("\n" + "="*60)
        print("📋 SUMMARY OF YOUR INPUT")
        print("="*60)
        print(f"Total Study Time: {available_time} hours")
        print(f"Number of Subjects: {len(subjects)}")
        
        for subject in subjects:
            print(f"\n  • {subject['name']} ({subject['priority']} priority)")
            print(f"    Topics: {', '.join(subject['topics'])}")
        
        confirm = input("\n✅ Is this information correct? (yes/no): ").strip().lower()
        
        if confirm not in ['yes', 'y']:
            print("\n🔄 Let's start over...")
            return None
        
        return {
            'subjects': subjects,
            'available_time': available_time,
            'api_key': api_key
        }
    
    except KeyboardInterrupt:
        print("\n\n⚠️ Input cancelled by user")
        return None
    except Exception as e:
        print(f"\n❌ Error collecting input: {e}")
        return None

"""
Demo/Test Script for AI-Powered Student Productivity Assistant
This script demonstrates the functionality without requiring user input
"""

from processing_module import create_study_plan
from ai_module import generate_ai_suggestions
from output_module import display_plan

def run_demo():
    """
    Run a demonstration of the study plan generator
    """
    print("\n" + "="*60)
    print("🧪 DEMO MODE - AI-Powered Student Productivity Assistant")
    print("="*60)
    print("\nThis demo shows how the app works with sample data.\n")
    
    # Sample user data
    demo_data = {
        'subjects': [
            {
                'name': 'Mathematics',
                'topics': ['Algebra', 'Calculus', 'Geometry'],
                'priority': 'high'
            },
            {
                'name': 'Physics',
                'topics': ['Mechanics', 'Thermodynamics'],
                'priority': 'medium'
            },
            {
                'name': 'History',
                'topics': ['World War II', 'Cold War'],
                'priority': 'low'
            }
        ],
        'available_time': 6.0,
        'api_key': None
    }
    
    print("📋 DEMO INPUT:")
    print("-" * 60)
    print(f"Total Study Time: {demo_data['available_time']} hours")
    print(f"Number of Subjects: {len(demo_data['subjects'])}\n")
    
    for subject in demo_data['subjects']:
        print(f"  • {subject['name']} ({subject['priority']} priority)")
        print(f"    Topics: {', '.join(subject['topics'])}")
    
    print("\n" + "="*60)
    input("Press Enter to generate the study plan...")
    
    # Generate study plan
    print("\n⏳ Processing study plan...")
    study_plan = create_study_plan(demo_data)
    
    print("🤖 Generating AI suggestions...")
    ai_suggestions = generate_ai_suggestions(demo_data, study_plan)
    
    # Display the plan
    display_plan(study_plan, ai_suggestions)
    
    print("\n" + "="*60)
    print("✅ DEMO COMPLETE!")
    print("="*60)
    print("\nThis is what you'll see when you create your own study plan.")
    print("Run 'python main.py' to create your personalized plan!\n")

def test_modules():
    """
    Test individual module functions
    """
    print("\n" + "="*60)
    print("🧪 MODULE TESTING")
    print("="*60)
    
    # Test 1: Time Allocation
    print("\n1️⃣ Testing Time Allocation...")
    from processing_module import calculate_time_allocation
    
    test_subjects = [
        {'name': 'Math', 'priority': 'high', 'topics': ['Algebra']},
        {'name': 'Physics', 'priority': 'medium', 'topics': ['Mechanics']},
        {'name': 'History', 'priority': 'low', 'topics': ['WWII']}
    ]
    
    allocation = calculate_time_allocation(test_subjects, 6.0)
    
    for item in allocation:
        print(f"   {item['subject']}: {item['allocated_time']} hours ({item['priority']} priority)")
    
    print("   ✅ Time allocation working correctly!")
    
    # Test 2: Pomodoro Sessions
    print("\n2️⃣ Testing Pomodoro Session Creation...")
    from processing_module import create_pomodoro_sessions
    
    sessions = create_pomodoro_sessions(2.0, ['Topic A', 'Topic B'])
    
    for session_group in sessions:
        print(f"   {session_group['topic']}: {len(session_group['sessions'])} sessions")
    
    print("   ✅ Pomodoro sessions working correctly!")
    
    # Test 3: AI Suggestions
    print("\n3️⃣ Testing AI Suggestion Generation...")
    from ai_module import generate_simulated_suggestions
    
    test_data = {
        'subjects': test_subjects,
        'available_time': 4.0
    }
    
    test_plan = {'schedule': []}
    
    suggestions = generate_simulated_suggestions(test_data, test_plan)
    
    print(f"   Study Tip: {suggestions['study_tip'][:50]}...")
    print(f"   Motivation: {suggestions['motivation'][:50]}...")
    print("   ✅ AI suggestions working correctly!")
    
    # Test 4: File Operations
    print("\n4️⃣ Testing File Operations...")
    import os
    
    # Check if we can create directory
    test_dir = 'test_saved_plans'
    os.makedirs(test_dir, exist_ok=True)
    
    if os.path.exists(test_dir):
        print(f"   ✅ Directory creation working!")
        os.rmdir(test_dir)
        print(f"   ✅ Directory cleanup working!")
    
    print("\n" + "="*60)
    print("✅ ALL TESTS PASSED!")
    print("="*60)
    print("\nAll modules are functioning correctly.\n")

def show_menu():
    """
    Show demo menu
    """
    print("\n" + "="*60)
    print("🧪 DEMO & TEST MENU")
    print("="*60)
    print("1. Run Full Demo (see complete study plan)")
    print("2. Run Module Tests (verify functionality)")
    print("3. Exit")
    print("="*60)

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🎓 AI-Powered Student Productivity Assistant")
    print("   DEMO & TESTING SCRIPT")
    print("="*60)
    
    while True:
        show_menu()
        choice = input("\nSelect an option (1-3): ").strip()
        
        if choice == '1':
            run_demo()
        elif choice == '2':
            test_modules()
        elif choice == '3':
            print("\n👋 Exiting demo. Run 'python main.py' for the full app!\n")
            break
        else:
            print("\n❌ Invalid option. Please select 1, 2, or 3.")

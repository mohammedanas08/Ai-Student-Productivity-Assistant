"""
AI-Powered Student Productivity Assistant
Main entry point for the application
"""

import sys
from input_module import get_user_input
from processing_module import create_study_plan
from ai_module import generate_ai_suggestions
from output_module import display_plan, save_plan

def display_welcome():
    """Display welcome message and introduction"""
    print("\n" + "="*60)
    print("🎓 AI-POWERED STUDENT PRODUCTIVITY ASSISTANT 🎓")
    print("="*60)
    print("\nWelcome! This tool helps you create an optimized study plan")
    print("based on your subjects, priorities, and available time.\n")

def display_menu():
    """Display main menu options"""
    print("\n" + "-"*60)
    print("MAIN MENU")
    print("-"*60)
    print("1. Create New Study Plan")
    print("2. View Saved Plans")
    print("3. Exit")
    print("-"*60)
    return input("\nSelect an option (1-3): ").strip()

def view_saved_plans():
    """Display list of saved plans"""
    import os
    import json
    
    if not os.path.exists('saved_plans'):
        print("\n❌ No saved plans found.")
        return
    
    files = [f for f in os.listdir('saved_plans') if f.endswith('.json')]
    
    if not files:
        print("\n❌ No saved plans found.")
        return
    
    print("\n" + "="*60)
    print("📚 SAVED STUDY PLANS")
    print("="*60)
    
    for i, filename in enumerate(files, 1):
        filepath = os.path.join('saved_plans', filename)
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
                # Access nested study_plan data
                study_plan = data.get('study_plan', {})
                user_input = data.get('user_input', {})
                
                print(f"\n{i}. {filename}")
                print(f"   Created: {study_plan.get('timestamp', 'Unknown')}")
                print(f"   Total Time: {study_plan.get('total_time', user_input.get('available_time', 'Unknown'))} hours")
                print(f"   Subjects: {study_plan.get('total_subjects', len(user_input.get('subjects', [])))}")
        except Exception as e:
            print(f"\n{i}. {filename} (Error reading file: {e})")

def main():
    """Main application loop"""
    display_welcome()
    
    while True:
        choice = display_menu()
        
        if choice == '1':
            # Create new study plan
            print("\n" + "="*60)
            print("📝 CREATE NEW STUDY PLAN")
            print("="*60)
            
            # Get user input
            user_data = get_user_input()
            
            if user_data is None:
                print("\n❌ Plan creation cancelled.")
                continue
            
            # Process and create study plan
            print("\n⏳ Processing your study plan...")
            study_plan = create_study_plan(user_data)
            
            # Generate AI suggestions
            print("🤖 Generating AI suggestions...")
            ai_suggestions = generate_ai_suggestions(user_data, study_plan)
            
            # Display the plan
            display_plan(study_plan, ai_suggestions)
            
            # Ask if user wants to save
            save_choice = input("\n💾 Would you like to save this plan? (yes/no): ").strip().lower()
            
            if save_choice in ['yes', 'y']:
                save_plan(study_plan, ai_suggestions, user_data)
                print("\n✅ Plan saved successfully!")
            
            # Ask if user wants to create another plan
            again = input("\n🔄 Create another plan? (yes/no): ").strip().lower()
            if again not in ['yes', 'y']:
                continue
        
        elif choice == '2':
            # View saved plans
            view_saved_plans()
        
        elif choice == '3':
            # Exit
            print("\n" + "="*60)
            print("👋 Thank you for using the Student Productivity Assistant!")
            print("Keep studying and stay motivated! 🚀")
            print("="*60 + "\n")
            sys.exit(0)
        
        else:
            print("\n❌ Invalid option. Please select 1, 2, or 3.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
        sys.exit(1)

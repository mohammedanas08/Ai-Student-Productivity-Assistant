# 🎓 AI-Powered Student Productivity Assistant

A Python command-line application that helps students create optimized study schedules using AI-powered suggestions and the Pomodoro technique.

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)

## ✨ Features

- **Smart Time Allocation**: Automatically distributes study time based on subject priorities (high/medium/low)
- **Pomodoro Technique**: Breaks study sessions into 25-minute focused intervals with 5-minute breaks
- **AI-Powered Suggestions**: Get personalized study tips, motivation, and optimization advice
- **Multiple Output Formats**: Save your study plans as JSON and CSV files
- **Offline Capable**: Works perfectly without an API key using simulated AI
- **User-Friendly Interface**: Clean terminal interface with emoji indicators and input validation

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Optional: `requests` library for OpenAI API integration

### Installation

1. Clone the repository:
```bash
git clone https://github.com/affan-imr/ai-student-productivity-assistant.git
cd ai-student-productivity-assistant
```

2. (Optional) Install dependencies for OpenAI API:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python main.py
```

## 📖 Usage

### Creating Your First Study Plan

1. Run the application:
```bash
python main.py
```

2. Select option 1 (Create New Study Plan)

3. Enter your information:
   - Number of subjects
   - For each subject: name, topics, and priority (high/medium/low)
   - Total available study time in hours
   - Optional: OpenAI API key (press Enter to skip)

4. Review your personalized study plan with AI suggestions

5. Save your plan for future reference

### Example

```
Input:
- Mathematics (high priority): Algebra, Calculus
- Physics (medium priority): Mechanics
- History (low priority): World War II
- Available time: 4 hours

Output:
- Mathematics: 2 hours (8 Pomodoro sessions)
- Physics: 1.3 hours (5 Pomodoro sessions)
- History: 0.7 hours (3 Pomodoro sessions)
+ AI suggestions and motivation
```

## 📁 Project Structure

```
ai-student-productivity-assistant/
├── main.py                 # Entry point and menu system
├── input_module.py         # User input collection and validation
├── processing_module.py    # Study plan logic and time allocation
├── ai_module.py           # AI suggestions (OpenAI API + simulated)
├── output_module.py       # Display formatting and file saving
├── test_demo.py           # Demo script with sample data
├── requirements.txt       # Python dependencies
├── example_output.txt     # Sample output
├── README.md             # This file
├── LICENSE               # MIT License
├── CONTRIBUTING.md       # Contribution guidelines
└── .gitignore           # Git ignore rules
```

## 🎯 How It Works

### Priority-Based Time Allocation
- **High priority**: Gets 50% more time (weight: 1.5)
- **Medium priority**: Gets standard time (weight: 1.0)
- **Low priority**: Gets 50% less time (weight: 0.5)

Formula: `Time = (weight / total_weight) × available_time`

### Pomodoro Sessions
- 25-minute focused study sessions
- 5-minute breaks between sessions
- Helps maintain concentration and prevent burnout

### AI Suggestions
- Uses OpenAI API if key is provided
- Falls back to intelligent simulated AI (works offline)
- Provides study tips, time management advice, and motivation

## 🧪 Testing

Run the demo script to see the application in action:
```bash
python test_demo.py
```

This demonstrates the functionality with sample data without requiring user input.

## 📊 Output Formats

### Terminal Display
Beautiful formatted output with:
- Time-based schedule
- Pomodoro sessions breakdown
- AI-powered suggestions
- Motivational messages

### JSON File
Complete data structure including:
- Full study plan
- AI suggestions
- User input data
- Timestamps

### CSV File
Simplified schedule table with:
- Subject, Priority, Topic
- Start/End times
- Duration

Files are saved in the `saved_plans/` directory with timestamps.

## 🔧 Configuration

### Using OpenAI API (Optional)

1. Get an API key from [OpenAI](https://platform.openai.com/)
2. Enter the key when prompted during plan creation
3. The app will use GPT-3.5-turbo for enhanced suggestions

If no API key is provided, the app uses intelligent simulated AI that still provides helpful suggestions.

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🎓 Use Cases

Perfect for:
- Students managing multiple subjects
- Anyone preparing for exams
- Self-learners who need structure
- People who struggle with time management
- Study groups planning sessions

## 💡 Future Enhancements

Potential features for future versions:
- [ ] Progress tracking for completed tasks
- [ ] Weekly/monthly planning
- [ ] Calendar integration
- [ ] Study statistics and analytics
- [ ] GUI version
- [ ] Mobile app

## 🆘 Troubleshooting

### Common Issues

**"python: command not found"**
- Try `python3` instead of `python`

**"No module named 'requests'"**
- This is optional. The app works without it!
- Or install: `pip install requests`

**Invalid input errors**
- Follow the prompts carefully
- Enter numbers for time/quantity fields
- Use 'high', 'medium', or 'low' for priorities

## 📧 Contact

Have questions or suggestions? Open an issue on GitHub!

## ⭐ Show Your Support

If this project helped you, please give it a star! ⭐

---

**Happy Studying! 🚀📚**

*Remember: Consistency is key to academic success. Use this tool regularly to build effective study habits!*

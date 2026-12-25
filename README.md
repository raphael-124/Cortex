# Cortex - IQ Quiz Application

## Description
Cortex is an interactive intelligence quotient (IQ) quiz application that assesses users' cognitive abilities through a curated set of logic puzzles, pattern recognition, and reasoning questions. The quiz features multiple difficulty levels (easy, intermediate, hard, and advanced) and provides detailed performance metrics including estimated IQ scores, letter grades, and leaderboard tracking.

## Features
- **Multiple Difficulty Levels**: Choose from easy, intermediate, hard, and advanced question sets
- **IQ Score Estimation**: Automatic calculation of estimated IQ scores based on performance
- **Performance Grading**: Letter grades (A+ through D) with descriptive labels (Genius, Very Intelligent, etc.)
- **Results Tracking**: Persistent leaderboard stored in CSV format with timestamps
- **Detailed Logging**: Human-readable logs of quiz sessions and results
- **Timing Metrics**: Automatic tracking of quiz completion time
- **Case-Insensitive Answers**: Flexible answer checking with numeric equivalence support

## Project Structure
- `brainspark.py` - Main application entry point with quiz flow control, grading system, and result tracking
- `quiz_brain.py` - Core quiz logic and question management engine
- `question_model.py` - Question data structure and metadata
- `data.py` - Database of 60+ IQ questions across all difficulty levels
- `Cortex_results.txt` - Leaderboard data (created automatically when you play)
- `Cortex_log.txt` - Detailed session logs (created automatically when you play)

## How to Run
```bash
python brainspark.py
```

## Tests
Run the scoring/grading unit tests with Python's built-in test runner:

```bash
python -m unittest -v test_scoring.py
```

## Usage
1. Launch the application
2. Select a difficulty level (easy, intermediate, hard, or advanced)
3. Answer each question when prompted
4. View your results including IQ estimate, grade, and performance summary
5. Check the leaderboard to see how you compare to other attempts

## Question Categories
- **Easy**: 20 basic logic riddles and wordplay questions
- **Intermediate**: 20 moderate difficulty pattern and reasoning questions
- **Hard**: 20 challenging logic puzzles and advanced reasoning
- **Advanced**: Comprehensive multi-level difficulty progression

## Scoring
- **Percentage to IQ Conversion**: Scores range from 70-145 estimated IQ
  - 90-100%: Genius (138-145)
  - 75-89%: Very Intelligent (126-137)
  - 60-74%: Above Average (115-125)
  - 40-59%: Average (100-114)
  - 0-39%: Needs Improvement (70-99)

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to get started. Feel free to open an issue for bugs, ideas, or questions.

## Support

If you find this project useful, consider giving it a ⭐ on GitHub — it helps others discover it.

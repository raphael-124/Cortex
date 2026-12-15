# brainspark.py

import csv
import random
import os
from datetime import datetime # Added for timestamps
from question_model import Question
from quiz_brain import QuizBrain
from data import iq_questions

# File for CSV data (for the leaderboard)
RESULTS_FILE = "Cortex_results.txt"
# File for human-readable log
LOG_FILE = "Cortex_log.txt"

# --- Function to clear screen ---
def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

# Build levels dictionary from iq_questions (safe parsing)
levels = {"easy": [], "intermediate": [], "hard": [], "advanced": []}
for item in iq_questions:
    lvl = item.get("level", "easy").lower()
    if lvl not in levels:
        lvl = "easy"
    levels[lvl].append(item)

def determine_grade_and_label(score, total):
    pct = (score / total) * 100 if total else 0
    iq_score = round(70 + (pct / 100) * 75)
   
    if pct >= 90:
        return "A+", "Genius", iq_score
    if pct >= 75:
        return "A", "Very Intelligent", iq_score
    if pct >= 60:
        return "B", "Above Average", iq_score
    if pct >= 40:
        return "C", "Average", iq_score
    return "D", "Needs Improvement", iq_score

def show_scoring_table():
    """Prints the IQ scoring scale for the user."""
    print("\n--- IQ Scoring Scale ---")
    border = "+" + "-"*15 + "+" + "-"*15 + "+" + "-"*20 + "+"
    print(border)
    print(f"| {'Score %':<15} | {'Est. IQ Range':<15} | {'Category':<20} |")
    print(border)
    print(f"| {'90% - 100%':<15} | {'138 - 145':<15} | {'Genius':<20} |")
    print(f"| {'75% - 89%':<15} | {'126 - 137':<15} | {'Very Intelligent':<20} |")
    print(f"| {'60% - 74%':<15} | {'115 - 125':<15} | {'Above Average':<20} |")
    print(f"| {'40% - 59%':<15} | {'100 - 114':<15} | {'Average':<20} |")
    print(f"| {'0% - 39%':<15} | {'70 - 99':<15} | {'Needs Improvement':<20} |")
    print(border)


def save_leaderboard_data(name, level, score, total, grade, label, iq_score):
    """Saves the CSV data for the leaderboard."""
    try:
        with open(RESULTS_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([name, level, score, total, grade, label, iq_score])
    except Exception as e:
        print(f"Could not save leaderboard data: {e}")

# --- NEW FUNCTION ---
def save_log_entry(name, level, score, total, pct, elapsed, iq_score, grade, label, remark_lines):
    """Saves a human-readable table and remark to the log file."""
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            # Add a timestamp
            f.write(f"\n--- Log Entry: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---\n")
           
            # --- Save the IQ Scale ---
            f.write("\n--- IQ Scoring Scale ---\n")
            border_scale = "+" + "-"*15 + "+" + "-"*15 + "+" + "-"*20 + "+\n"
            f.write(border_scale)
            f.write(f"| {'Score %':<15} | {'Est. IQ Range':<15} | {'Category':<20} |\n")
            f.write(border_scale)
            f.write(f"| {'90% - 100%':<15} | {'138 - 145':<15} | {'Genius':<20} |\n")
            f.write(f"| {'75% - 89%':<15} | {'126 - 137':<15} | {'Very Intelligent':<20} |\n")
            f.write(f"| {'60% - 74%':<15} | {'115 - 125':<15} | {'Above Average':<20} |\n")
            f.write(f"| {'40% - 59%':<15} | {'100 - 114':<15} | {'Average':<20} |\n")
            f.write(f"| {'0% - 39%':<15} | {'70 - 99':<15} | {'Needs Improvement':<20} |\n")
            f.write(border_scale)

            # --- Save the Final Results Table ---
            f.write("\n--- YOUR FINAL RESULTS ---\n")
            border_results = "+" + "-"*22 + "+" + "-"*22 + "+\n"
            f.write(border_results)
            f.write(f"| {'Metric':<22} | {'Value':<22} |\n")
            f.write(border_results)
            f.write(f"| {'Player':<22} | {name:<22} |\n")
            f.write(f"| {'Level':<22} | {level.title():<22} |\n")
            f.write(f"| {'Score':<22} | {f'{score}/{total}':<22} |\n")
            f.write(f"| {'Percentage':<22} | {f'{pct:.1f}%':<22} |\n")
            f.write(f"| {'Time Taken':<22} | {f'{elapsed:.1f} sec':<22} |\n")
            f.write(border_results)
            f.write(f"| {'Estimated IQ Score':<22} | {iq_score:<22} |\n")
            f.write(f"| {'Grade':<22} | {grade:<22} |\n")
            f.write(f"| {'IQ Category':<22} | {label:<22} |\n")
            f.write(border_results)

            # --- Save the Remark ---
            for line in remark_lines:
                f.write(f"{line}\n")
            f.write("-" * 40 + "\n")

    except Exception as e:
        print(f"Could not save log entry: {e}")

def load_results():
    """Loads leaderboard data from the CSV file."""
    if not os.path.exists(RESULTS_FILE):
        return []
    lines = []
    try:
        with open(RESULTS_FILE, "r", newline="", encoding="utf-8") as f:
            for parts in csv.reader(f):
                if len(parts) >= 7:
                    name, level, score, total, grade, label, iq_s = parts[:7]
                    try:
                        score_i = int(score)
                        total_i = int(total)
                    except ValueError:
                        continue
                    lines.append((name, level, score_i, total_i, grade, label, iq_s))
    except Exception as e:
        print(f"Error reading leaderboard file: {e}")
    return lines

def show_leaderboard(current_user=None):
    """Displays the leaderboard from the CSV data."""
    results = load_results()
    if not results:
        print("No leaderboard results found yet.")
        return
   
    sorted_results = sorted(results, key=lambda r: (r[2]/r[3] if r[3] else 0, r[2]), reverse=True)
    print("\n--- Leaderboard (Top 10) ---")
    print(f"{'Rank':<5}{'Name':<15}{'Level':<12}{'Score':<8}{'Percent':<9}{'IQ':<5}{'Grade':<6}{'Label'}")
   
    for i, (name, level, score, total, grade, label, iq) in enumerate(sorted_results[:10], start=1):
        pct = (score/total*100) if total else 0
        mark = " (*)" if current_user and name == current_user else ""
        print(f"{i:<5}{name:<15}{level.title():<12}{score:<8}{pct:6.1f}%  {iq:<5}{grade:<6}{label}{mark}")

    if current_user:
        for i, rec in enumerate(sorted_results, start=1):
            if rec[0] == current_user:
                print(f"\n{current_user}, your global rank is #{i} of {len(sorted_results)} players.")
                break
   
    print("\nKeep training your brain! Come back soon to improve your score.")

# --- MODIFIED FUNCTION ---
def show_congrats_message(grade, name, iq_score):
    """Prints and returns a custom message based on the user's grade."""
    remark_lines = [] # To store lines for saving
   
    line_1 = "\n" + "="*30
    remark_lines.append(line_1)
    print(line_1)
   
    if grade == "A+":
        line_2 = f"Absolutely incredible, {name}! An IQ score of {iq_score} is outstanding."
        line_3 = "You are in the top tier of thinkers."
        remark_lines.extend([line_2, line_3])
        print(line_2)
        print(line_3)
    elif grade == "A":
        line_2 = f"Excellent work, {name}! An IQ of {iq_score} shows remarkable intelligence."
        line_3 = "You clearly have a sharp mind!"
        remark_lines.extend([line_2, line_3])
        print(line_2)
        print(line_3)
    elif grade == "B":
        line_2 = f"Great job, {name}! Scoring {iq_score} shows you are well above average."
        line_3 = "Keep challenging yourself!"
        remark_lines.extend([line_2, line_3])
        print(line_2)
        print(line_3)
    elif grade == "C":
        line_2 = f"Solid effort, {name}! A score of {iq_score} is a great foundation."
        line_3 = "Practice makes perfect."
        remark_lines.extend([line_2, line_3])
        print(line_2)
        print(line_3)
    else:
        line_2 = f"Good try, {name}! The first step to genius is trying."
        line_3 = "Every puzzle you solve makes you sharper."
        remark_lines.extend([line_2, line_3])
        print(line_2)
        print(line_3)
   
    line_last = "="*30
    remark_lines.append(line_last)
    print(line_last)
   
    return remark_lines # Return the lines to be saved


def main():
    while True:
        Question.question_count = 0
       
        clear_screen()
        print("="*40)
        print("Welcome to Cortex (Peak Performance)")
        print("="*40)
           
        name = input("\nEnter your name: ").strip().title() or "Player"

        print("\nChoose difficulty level:")
        print("1) Easy\n2) Intermediate\n3) Hard\n4) Advanced")
        choice = input("Select (1-4): ").strip()

        map_choice = {"1":"easy", "2":"intermediate", "3":"hard", "4":"advanced"}
        if choice not in map_choice:
            print(f"Invalid choice '{choice}', defaulting to easy.")
        level = map_choice.get(choice, "easy")
        pool = levels.get(level, [])
        if not pool:
            print(f"No questions available for level '{level}'. Defaulting to easy.")
            pool = levels["easy"]

        num_questions = len(pool)
        selected = random.sample(pool, num_questions)
        question_bank = [Question(q["question"], q["answer"], q.get("level")) for q in selected]

        quiz = QuizBrain(question_bank)
        quiz.run_quiz()

        score = quiz.score
        total = len(question_bank)
        grade, label, iq_score = determine_grade_and_label(score, total)
        pct = (score/total*100) if total else 0

        show_scoring_table()

        print("\n--- YOUR FINAL RESULTS ---")
        border = "+" + "-"*22 + "+" + "-"*22 + "+"
        print(border)
        print(f"| {'Metric':<22} | {'Value':<22} |")
        print(border)
        print(f"| {'Player':<22} | {name:<22} |")
        print(f"| {'Level':<22} | {level.title():<22} |")
        print(f"| {'Score':<22} | {f'{score}/{total}':<22} |")
        print(f"| {'Percentage':<22} | {f'{pct:.1f}%':<22} |")
        print(f"| {'Time Taken':<22} | {f'{quiz.total_time:.1f} sec':<22} |")
        print(border)
        print(f"| {'Estimated IQ Score':<22} | {iq_score:<22} |")
        print(f"| {'Grade':<22} | {grade:<22} |")
        print(f"| {'IQ Category':<22} | {label:<22} |")
        print(border)

        # Call congrats message (it prints and returns the remark)
        remark_lines = show_congrats_message(grade, name, iq_score)
       
        # --- MODIFICATION: Save to both files ---
       
        # 1. Save CSV data for leaderboard
        save_leaderboard_data(name, level, score, total, grade, label, iq_score)
       
        # 2. Save human-readable log entry
        save_log_entry(name, level, score, total, pct, quiz.total_time,
                       iq_score, grade, label, remark_lines)
       
        # Show leaderboard (reads from the CSV file)
        show_leaderboard(current_user=name)
       
        print("-" * 40)
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again.startswith('n'):
            print("\nThanks for playing Cortex! Goodbye.")
            break
       
if __name__ == "__main__":
    main()
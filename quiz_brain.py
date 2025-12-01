# quiz_brain.py

import time
import re

class QuizBrain:
    def __init__(self, q_list):
        # q_list is expected to be a list of Question objects
        self.question_number = 0
        self.score = 0
        self.question_list = q_list
        self.total_time = 0.0

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        # display without revealing the stored answer
        user_answer = input(f"{current_question.code}: {current_question.text}\nYour answer: ").strip()
        # Compare answers case-insensitively and allow numeric-equivalent comparisons
        if self._answers_equal(user_answer, current_question.answer):
            print("Correct!\n")
            self.score += 1
        else:
            print(f"Wrong! The correct answer was: {current_question.answer}\n")

    def run_quiz(self):
        if not self.question_list:
            print("No questions to ask (question list is empty).")
            return

        start = time.time()
        while self.still_has_questions():
            self.next_question()
        end = time.time()
        self.total_time = end - start
        print(f"You've completed the quiz in {self.total_time:.1f} seconds. Score: {self.score}/{len(self.question_list)}")

    @staticmethod
    def _answers_equal(given, correct):
        # normalize strings
        try:
            g = str(given).strip().lower()
            c = str(correct).strip().lower()
        except Exception:
            return False

        # handle numeric answers entered without symbols
        if g == c:
            return True

        # allow numeric comparisons (e.g., "5" == "5 minutes" handled below)
        def numeric_part(s):
            m = re.search(r"-?\d+(\.\d+)?", s)
            return m.group(0) if m else None

        gn = numeric_part(g)
        cn = numeric_part(c)
        if gn and cn:
            try:
                return float(gn) == float(cn)
            except Exception:
                pass

        # also accept ordinal variations and common synonyms (second/2nd)
        replacements = {
            "second": "2",
            "second.": "2",
            "first": "1",
            "third": "3",
            "minute": "minute",
            "minutes": "minute",
        }
        if g in replacements and replacements.get(c) == replacements[g]:
            return True
       
        # Handle answers like "$0.05" or "7.5 degrees"
        if gn and cn and (gn in g and cn in c):
             try:
                return float(gn) == float(cn)
             except Exception:
                pass

        return False
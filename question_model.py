# question_model.py

class Question:
    question_count = 0

    def __init__(self, question_text, question_answer, level=None):
        Question.question_count += 1
        self.code = f"Q{Question.question_count:03}"
        self.text = question_text
        self.answer = question_answer
        self.level = level

    def __str__(self):
        return f"{self.code}: {self.text}"

import re


QUESTION_BANK = {
    "python": [
        "What are the main features of Python?",
        "What is the difference between a list and a tuple?",
        "Explain the difference between == and is.",
        "What are functions and why are they useful?",
        "Explain inheritance in Python with an example.",
        "What is exception handling? Explain try and except.",
        "What is the difference between a class and an object?",
        "What are Python decorators?",
        "What is the difference between shallow copy and deep copy?",
        "How does file handling work in Python?"
    ],
    "sql": [
        "What is the difference between SQL and MySQL?",
        "Explain primary key and foreign key.",
        "What is the difference between WHERE and HAVING?",
        "Explain INNER JOIN and LEFT JOIN.",
        "What are aggregate functions in SQL?",
        "What is database normalization?",
        "What is the difference between DELETE, DROP and TRUNCATE?",
        "What is a subquery?",
        "What are database constraints?",
        "What is the difference between DDL and DML?"
    ],
    "java": [
        "What are the main features of Java?",
        "Explain the difference between JDK, JRE and JVM.",
        "What is object-oriented programming?",
        "Explain inheritance and polymorphism.",
        "What is the difference between an interface and an abstract class?",
        "What are constructors in Java?",
        "Explain exception handling.",
        "What is method overloading?",
        "What is the difference between == and equals()?",
        "What is multithreading?"
    ],
    "javascript": [
        "What are the main features of JavaScript?",
        "What is the difference between var, let and const?",
        "What is the difference between == and ===?",
        "What are JavaScript functions?",
        "Explain promises and async/await.",
        "What is the DOM?",
        "What are arrow functions?",
        "What is event bubbling?",
        "What is the difference between null and undefined?",
        "What is a callback function?"
    ]
}


def generate_interview_questions(topic, difficulty, count=5):
    if not topic or not topic.strip():
        raise ValueError("Please provide an interview topic.")

    count = max(1, min(int(count), 10))
    topic_key = topic.strip().lower()

    questions = QUESTION_BANK.get(topic_key)

    if not questions:
        questions = [
            f"What are the fundamental concepts of {topic}?",
            f"Why is {topic} used in software development?",
            f"Explain the important features of {topic}.",
            f"What are the advantages and limitations of {topic}?",
            f"Give a practical example of using {topic}.",
            f"What are common challenges when working with {topic}?",
            f"How would you troubleshoot a problem involving {topic}?",
            f"What are the best practices when working with {topic}?",
            f"Explain an intermediate concept in {topic}.",
            f"Describe a real-world application of {topic}."
        ]

    selected = questions[:count]

    result = [
        f"Interview Questions: {topic.title()}",
        f"Difficulty: {difficulty}",
        "",
    ]

    for index, question in enumerate(selected, start=1):
        result.append(f"{index}. {question}")

    return "\n".join(result)


def evaluate_answer(question, answer):
    if not question or not question.strip():
        raise ValueError("Please provide an interview question.")

    if not answer or not answer.strip():
        raise ValueError("Please provide your answer.")

    words = re.findall(r"\b[a-zA-Z0-9_]+\b", answer.lower())
    question_words = re.findall(r"\b[a-zA-Z0-9_]+\b", question.lower())

    stop_words = {
        "what", "is", "are", "the", "a", "an", "and", "or",
        "in", "of", "to", "for", "with", "how", "why",
        "explain", "difference", "between", "does", "do"
    }

    keywords = {
        word for word in question_words
        if word not in stop_words and len(word) > 2
    }

    matched = keywords.intersection(set(words))

    score = 0

    if len(words) >= 10:
        score += 3
    elif len(words) >= 5:
        score += 2
    elif len(words) >= 2:
        score += 1

    if keywords:
        score += round(5 * len(matched) / len(keywords))

    if any(word in answer.lower() for word in
           ["example", "because", "therefore", "such as"]):
        score += 1

    if len(words) >= 25:
        score += 1

    score = min(score, 10)

    if score >= 8:
        feedback = "Good answer. It has relevant details and a reasonable explanation."
    elif score >= 5:
        feedback = "Average answer. Add more relevant concepts and practical examples."
    else:
        feedback = "Your answer needs improvement. Explain the main concepts more clearly."

    return f"""
INTERVIEW ANSWER EVALUATION

Question:
{question}

Your Answer:
{answer}

Score: {score}/10

Assessment:
{feedback}

What was explained well:
- Your response contains {len(words)} words.
- Relevant terms identified: {len(matched)}.

Missing points:
- Include more technical details related to the question.
- Explain the concepts with a practical example.
- Structure your answer with a definition, explanation and example.

Suggested answer structure:
1. Start with a clear definition.
2. Explain the important concepts.
3. Give a practical example.
4. Mention where the concept is used.

Note: This is a local rule-based evaluation, not a Gemini-generated assessment.
"""

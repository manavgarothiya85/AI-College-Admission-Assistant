import json
import random
import nltk

from nltk.stem import WordNetLemmatizer
from nltk.tokenize import wordpunct_tokenize

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# 1. NLTK Setup
nltk.download("wordnet", quiet=True)

lemmatizer = WordNetLemmatizer()


# 2. Load Intents Database
with open("intents.json", "r", encoding="utf-8") as file:
    intents = json.load(file)


# 3. Load College Database
with open("college_data.json", "r", encoding="utf-8") as file:
    college = json.load(file)


# 4. Text Preprocessing
def preprocess(text):
    words = wordpunct_tokenize(text.lower())

    return [
        lemmatizer.lemmatize(word)
        for word in words
    ]


# 5. Prepare AI Training Data
training_questions = []
training_tags = []

for intent in intents["intents"]:
    for pattern in intent["patterns"]:
        training_questions.append(pattern)
        training_tags.append(intent["tag"])


# 6. TF-IDF Vectorization
vectorizer = TfidfVectorizer(
    tokenizer=preprocess,
    token_pattern=None
)

tfidf_matrix = vectorizer.fit_transform(training_questions)


# 7. AI Intent Prediction
def predict_intent(message):

    user_vector = vectorizer.transform([message])

    similarity = cosine_similarity(
        user_vector,
        tfidf_matrix
    )[0]

    best_match = similarity.argmax()

    if similarity[best_match] < 0.25:
        return None

    return training_tags[best_match]

# Student Eligibility Calculator
def check_eligibility(course, percentage):

    course_data = college["courses"].get(course)

    if not course_data:
        return "Course information not available."

    minimum = course_data.get("minimum_percentage")

    if minimum is None:
        return "Percentage criteria is not configured for this course."

    if percentage >= minimum:
        return (
            f"Congratulations! Your percentage is {percentage}%.\n"
            f"Minimum required: {minimum}%.\n"
            f"You meet the demo percentage requirement for {course}."
        )

    return (
        f"Your percentage is {percentage}%.\n"
        f"Minimum required: {minimum}%.\n"
        f"You do not meet the demo percentage requirement for {course}."
    )

# 8. Main Chatbot Response Function
def get_response(message):

    message = message.lower().strip()
        # Eligibility Calculator
    
    # Course Eligibility Checker
    if any(word in message for word in [
        "eligibility", "eligible", "qualify"
    ]):

        for course, details in college["courses"].items():

            if course.lower() in message:

                return (
                    f"Eligibility for {course}:\n"
                    f"{details['eligibility']}\n\n"
                    "Please verify the requirements "
                    "with the official admission office."
                )

        return (
            "Please mention the course name.\n"
            "Example: Am I eligible for B.Tech?"
        )

    # Admission Document Checklist
    if any(word in message for word in [
        "document", "documents", "checklist"
    ]):

        result = "ADMISSION DOCUMENT CHECKLIST\n\n"

        for document in college["documents"]:
            result += f"☐ {document}\n"

        return result

    # Course Information
    if any(word in message for word in [
        "course", "courses", "program", "degree"
    ]):

        result = "AVAILABLE COURSES:\n"

        for course, details in college["courses"].items():

            result += (
                f"\n{course} - {details['duration']}"
            )

        return result

    # Course-Specific Information
    for course, details in college["courses"].items():

        if course.lower() in message:

            return (
                f"Course: {course}\n"
                f"Duration: {details['duration']}\n"
                f"Eligibility: {details['eligibility']}\n"
                f"Fees: {details['fees']}"
            )

    # Admission Process
        # Entrance Exam Information
    if any(word in message for word in [
        "entrance", "entrance exam", "exam"
    ]):
        return college["entrance_exam"]

        # Payment Methods
    if any(word in message for word in [
        "payment", "pay", "fees", "fee", "transaction"
    ]):
        methods = college["payment_methods"]

        return "AVAILABLE PAYMENT METHODS:\n\n" + "\n".join(
            f"- {method}" for method in methods
        )
        methods = college["payment_methods"]

        return "AVAILABLE PAYMENT METHODS:\n\n" + "\n".join(
            f"- {method}" for method in methods
        )

    # Refund Policy
    if any(word in message for word in [
        "refund", "fee return", "money back"
    ]):
        return college["refund_policy"]

    # Admission Deadline
    if any(word in message for word in [
        "deadline", "last date", "admission date"
    ]):
        return college["admission_deadline"]
    if "admission" in message or "apply" in message:

        result = "ADMISSION PROCESS:\n\n"

        for index, step in enumerate(
            college["admission_process"], start=1
        ):
            result += f"{index}. {step}\n"

        return result

    # Scholarship Information
    if "scholarship" in message:

        return college["scholarships"]

    # Hostel Information
    if "hostel" in message:

        return college["hostel"]

    # Placement Information
    if "placement" in message or "job" in message:

        return college["placements"]

    # Contact Information
    if any(word in message for word in [
        "contact", "email", "phone"
    ]):

        return (
            f"Email: {college['contact']['email']}\n"
            f"Phone: {college['contact']['phone']}"
        )

    # AI-Based Intent Recognition
    predicted_tag = predict_intent(message)

    if predicted_tag:

        for intent in intents["intents"]:

            if intent["tag"] == predicted_tag:

                return random.choice(intent["responses"])

    # Default Response
    return (
        "Sorry, I didn't understand your question.\n"
        "You can ask me about:\n"
        "- Courses\n"
        "- Eligibility\n"
        "- Admission Process\n"
        "- Documents\n"
        "- Scholarships\n"
        "- Hostel\n"
        "- Placements\n"
        "- Contact Information"
    )


# 9. Run Chatbot
if __name__ == "__main__":

    print("\n====================================")
    print("   AI COLLEGE ADMISSION ASSISTANT")
    print("====================================")

    print("\nWelcome! How can I help you?")
    print("Type 'exit' to stop.\n")

    while True:

        user_input = input("You: ").strip()

        if user_input.lower() == "exit":

            print(
                "Bot: Goodbye! Best wishes for your admission."
            )
            break

        if not user_input:

            print("Bot: Please enter a question.")
            continue

        response = get_response(user_input)

        print("\nBot:", response)
        print()
# Exercise 8 — Text Sentiment & Vowel Pattern Analyzer

def analyze_text_sentiment(text):
    # Positive and negative word lists
    positive_words = {
        "good", "great", "happy", "excellent", "love",
        "amazing", "wonderful", "fantastic", "awesome", "success"
    }

    negative_words = {
        "bad", "sad", "terrible", "hate", "awful",
        "poor", "angry", "failure", "horrible", "worst"
    }

    # Convert text to lowercase and split into words
    words = text.lower().split()

    positive_count = 0
    negative_count = 0

    # Count positive and negative words
    for word in words:
        cleaned_word = word.strip(".,!?;:'\"()")

        if cleaned_word in positive_words:
            positive_count += 1
        elif cleaned_word in negative_words:
            negative_count += 1

    vowels = "aeiou"
    vowel_count = 0
    consonant_count = 0

    # Count vowels and consonants
    for char in text.lower():
        if char.isalpha():
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    # Detect vowel runs (3 or more vowels in a row)
    vowel_run_found = False
    current_run = 0

    for char in text.lower():
        if char in vowels:
            current_run += 1
            if current_run >= 3:
                vowel_run_found = True
        else:
            current_run = 0

    # Calculate sentiment score
    sentiment_score = positive_count - negative_count

    # Determine sentiment remark
    if sentiment_score > 0:
        sentiment = "Positive"
    elif sentiment_score < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return {
        "Positive Words": positive_count,
        "Negative Words": negative_count,
        "Sentiment Score": sentiment_score,
        "Sentiment": sentiment,
        "Vowels": vowel_count,
        "Consonants": consonant_count,
        "Vowel Run Found": vowel_run_found
    }


def compare_texts(text1, text2):
    result1 = analyze_text_sentiment(text1)
    result2 = analyze_text_sentiment(text2)

    print("\n--- Text Comparison ---")

    print(f"Text 1 Score: {result1['Sentiment Score']}")
    print(f"Text 2 Score: {result2['Sentiment Score']}")

    if result1["Sentiment Score"] > result2["Sentiment Score"]:
        print("Text 1 is more positive.")
    elif result1["Sentiment Score"] < result2["Sentiment Score"]:
        print("Text 2 is more positive.")
    else:
        print("Both texts are equally positive.")


# ==========================
# TEST CASES
# ==========================

# Favourite song lyric
song_lyric = """
I love the way you smile,
you make me feel so happy and wonderful.
"""

# Motivational quote
motivational_quote = """
Success comes to those who work hard.
Believe in yourself and achieve great things.
"""

# Complaint message
complaint_message = """
This service was terrible and awful.
I am very angry and unhappy with the poor support.
"""

# Analyze each text
print("SONG LYRIC ANALYSIS")
print(analyze_text_sentiment(song_lyric))

print("\nMOTIVATIONAL QUOTE ANALYSIS")
print(analyze_text_sentiment(motivational_quote))

print("\nCOMPLAINT MESSAGE ANALYSIS")
print(analyze_text_sentiment(complaint_message))

# Compare texts
compare_texts(song_lyric, motivational_quote)
compare_texts(motivational_quote, complaint_message)
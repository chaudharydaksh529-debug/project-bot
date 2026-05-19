import re

positive_words = {
    "good", "great", "excellent", "awesome", "happy", "love", "nice",
    "fantastic", "amazing", "positive", "enjoy", "wonderful", "best",
}
negative_words = {
    "bad", "terrible", "awful", "sad", "hate", "poor", "worst",
    "angry", "negative", "pain", "problem", "ugly", "disappoint",
}


def analyze_sentiment(text):
    words = re.findall(r"\b\w+\b", text.lower())
    pos_count = sum(1 for word in words if word in positive_words)
    neg_count = sum(1 for word in words if word in negative_words)

    if pos_count > neg_count:
        sentiment = "positive"
    elif neg_count > pos_count:
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return sentiment, pos_count, neg_count


def print_summary(history):
    total = len(history)
    positive = sum(1 for item in history if item["sentiment"] == "positive")
    negative = sum(1 for item in history if item["sentiment"] == "negative")
    neutral = sum(1 for item in history if item["sentiment"] == "neutral")

    print("\nSpeech Summary")
    print("--------------")
    print(f"Total sentences analyzed: {total}")
    print(f"Positive: {positive}")
    print(f"Negative: {negative}")
    print(f"Neutral: {neutral}")

    if total:
        print("\nSentence history:")
        for index, item in enumerate(history, start=1):
            print(f"{index}. [{item['sentiment']}] {item['text']}")


if __name__ == "__main__":
    history = []

    print("Sentiment Spy AI")
    print("Enter one sentence at a time. Type 'exit' or press Enter on an empty line to finish.")

    while True:
        sentence = input("Sentence: ").strip()
        if sentence == "" or sentence.lower() == "exit":
            break

        sentiment, pos_count, neg_count = analyze_sentiment(sentence)
        print(f"Detected sentiment: {sentiment}")

        history.append({
            "text": sentence,
            "sentiment": sentiment,
            "positive_matches": pos_count,
            "negative_matches": neg_count,
        })

    print_summary(history)

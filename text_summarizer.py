from transformers import pipeline

# Initialize summarization pipeline once
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def generate_summary(text, max_length=130, min_length=30):
    if not text.strip():
        return "⚠️ Input text is empty."

    # Hugging Face BART model max input length ~1024 tokens (approx. words)
    max_input_length = 1024
    words = text.split()
    if len(words) > max_input_length:
        text = ' '.join(words[:max_input_length])

    try:
        summary = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
        return summary[0]['summary_text']
    except Exception as e:
        return f"⚠️ Error generating summary: {e}"



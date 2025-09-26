from transformers import pipeline
import torch
import math
from transformers import AutoTokenizer

# Use GPU if available
device = 0 if torch.cuda.is_available() else -1
summarizer_pipeline = pipeline("summarization", model="facebook/bart-large-cnn", device=device)

tokenizer = AutoTokenizer.from_pretrained("facebook/bart-large-cnn")

def count_tokens(text):
    tokens = tokenizer.encode(text, truncation=False)
    return len(tokens)

def split_text(text, max_words=500):
    words = text.split()
    return [" ".join(words[i:i + max_words]) for i in range(0, len(words), max_words)]

def summarize_text(text, max_length=130, min_length=30):
    cleaned_text = text.strip()

    if not cleaned_text:
        raise ValueError("Input text is empty.")
    if len(cleaned_text.split()) < 50:
        raise ValueError("Text too short for summarization (minimum 50 words).")

    words = cleaned_text.split()
    if len(words) > 2000:
        words = words[:2000]
        cleaned_text = " ".join(words)

    chunks = split_text(cleaned_text, max_words=500)

    summaries = []
    for i, chunk in enumerate(chunks):
        try:
            summary = summarizer_pipeline(chunk, max_length=max_length, min_length=min_length, do_sample=False)
            summaries.append(summary[0]['summary_text'])
        except Exception as e:
            summaries.append(f"[Chunk {i+1} failed: {e}]")

    return "\n\n".join(summaries)

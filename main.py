from extractor import extract_article_text
from summarizer import summarize_text

def main():
    url = input("Enter the URL of the article: ")
    print("Extracting article content...")
    article_text = extract_article_text(url)

    print("\nSummarizing...")
    summary = summarize_text(article_text)

    print("\n--- Summary ---\n")
    print(summary)

if __name__ == "__main__":
    main()

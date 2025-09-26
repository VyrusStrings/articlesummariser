import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import filedialog, messagebox, scrolledtext, Canvas
from extractor import extract_article_text, extract_pdf_text, extract_docx_text
from summarizer import summarize_text, count_tokens
import os

def summarize():
    output.delete("1.0", "end")
    url = url_entry.get().strip()
    article_text = ""

    if url:
        try:
            output.insert("end", "📥 Extracting from URL...\n")
            root.update()
            article_text = extract_article_text(url)
        except Exception as e:
            messagebox.showerror("URL Error", f"Failed to extract from URL:\n{e}")
            return
    elif file_path.get():
        path = file_path.get()
        ext = os.path.splitext(path)[1].lower()
        try:
            if ext == ".pdf":
                output.insert("end", "📄 Extracting from PDF...\n")
                article_text = extract_pdf_text(path)
            elif ext == ".docx":
                output.insert("end", "📝 Extracting from Word file...\n")
                article_text = extract_docx_text(path)
            else:
                messagebox.showwarning("Unsupported File", "Only PDF and Word files are supported.")
                return
        except Exception as e:
            messagebox.showerror("File Error", f"Failed to extract from file:\n{e}")
            return
    else:
        messagebox.showwarning("Missing Input", "Please enter a URL or upload a file.")
        return

    cleaned_text = article_text.strip()

    if len(cleaned_text.split()) < 50:
        messagebox.showwarning("Too Short", "The text is too short to summarize.")
        return

    token_count = count_tokens(cleaned_text)
    output.insert("end", f"🧮 Token count: {token_count}\n\n")

    try:
        output.insert("end", "🤖 Summarizing...\n")
        root.update()
        summary = summarize_text(cleaned_text, max_length=length.get())
        output.delete("1.0", "end")
        output.insert("end", summary)
    except Exception as e:
        messagebox.showerror("Summarization Error", f"Failed to summarize:\n{e}")

def browse_file():
    path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf"), ("Word files", "*.docx")])
    file_path.set(path)
    
def export_summary():
    content = output.get("1.0", "end").strip()
    if not content:
        messagebox.showwarning("No Summary", "There is no summary to export.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")],
        title="Save Summary As"
    )

    if file_path:
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            messagebox.showinfo("Success", f"Summary saved to:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file:\n{e}")

def on_enter(e):
    e.widget.config(bootstyle="warning")

def on_leave(e):
    e.widget.config(bootstyle="warning-gradient")

# Start GUI
root = tb.Window(themename="darkly")
root.title("🧠 AI Article Summarizer")
root.geometry("950x720")

# Gradient background using Canvas
canvas = Canvas(root, width=950, height=720)
canvas.pack(fill="both", expand=True)
canvas.create_rectangle(0, 0, 950, 720, fill="#1b1d2c", outline="")  # base
canvas.create_rectangle(0, 0, 950, 250, fill="#22314d", outline="")  # gradient top overlay

style = tb.Style()
style.configure("TLabel", font=("Segoe UI", 10))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=10, borderwidth=2)
style.configure("TEntry", font=("Segoe UI", 10), padding=6)
style.configure("TScale", troughcolor="#003e66", background="#f0f0f0")  # blue + gray slider

file_path = tb.StringVar()

# Container frame inside canvas
frame = tb.Frame(canvas, padding=20)
frame.place(relx=0.5, rely=0.5, anchor="center")

# URL Input
tb.Label(frame, text="Enter Article URL (or leave blank if uploading a file):", bootstyle="info").pack(anchor="w")
url_entry = tb.Entry(frame, width=100)
url_entry.pack(pady=10, fill=X)

# File Upload
upload_button = tb.Button(frame, text="📁 Upload PDF or Word File", bootstyle="warning-gradient", command=browse_file)
upload_button.pack(pady=(0, 5))
upload_button.bind("<Enter>", on_enter)
upload_button.bind("<Leave>", on_leave)
tb.Label(frame, textvariable=file_path, bootstyle="info").pack(anchor="w", pady=3)

# Summary Length
tb.Label(frame, text="Summary Length:", bootstyle="info").pack(anchor="w", pady=(15, 0))
length = tb.IntVar(value=130)
slider = tb.Scale(frame, from_=30, to=300, orient="horizontal", variable=length, length=600, bootstyle="info")
slider.pack()
tb.Label(frame, textvariable=length, bootstyle="info").pack()

# Summarize Button
summarize_button = tb.Button(frame, text="🔍 Summarize", bootstyle="warning-gradient", command=summarize, width=20)
summarize_button.pack(pady=20)
summarize_button.bind("<Enter>", on_enter)
summarize_button.bind("<Leave>", on_leave)

# Output Area
tb.Label(frame, text="Summary:", bootstyle="info").pack(anchor="w")
output = scrolledtext.ScrolledText(frame, wrap="word", font=("Segoe UI", 10), width=110, height=20, bg="#2a2a3d", fg="white", insertbackground="white")
output.pack(pady=10)

# Export Button
export_button = tb.Button(frame, text="💾 Export Summary", bootstyle="info", command=export_summary, width=20)
export_button.pack(pady=(0, 20))

# Optional hover animation
export_button.bind("<Enter>", lambda e: export_button.config(bootstyle="info-outline"))
export_button.bind("<Leave>", lambda e: export_button.config(bootstyle="info"))

root.mainloop()

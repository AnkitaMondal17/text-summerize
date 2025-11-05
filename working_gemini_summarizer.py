# ----------------------------------------------
# ✅ 100% Working Gemini AI Text Summarizer
# Author: Ankita Mondal
# ----------------------------------------------

import google.generativeai as genai

# 🔑 Configure API key (paste your keylatest here)
genai.configure(api_key="AIzaSyAiwjrUOmgeatgd3C3nluCD2J0L-_A48bU")  

# ✅ Use correct model name
model = genai.GenerativeModel("gemini-1.5-flash")

print("✨ Gemini AI Text Summarizer ✨")
print("Type 'exit' anytime to quit.\n")

while True:
    text = input("Enter a paragraph to summarize:\n")
    if text.lower() == "exit":
        print("👋 Exiting... Goodbye!")
        break

    try:
        # Generate summary
        prompt = f"Summarize this text clearly in 2-3 sentences:\n{text}"
        response = model.generate_content(prompt)
        print("\n🧩 Summary:\n", response.text)
        print("-" * 60)

    except Exception as e:
        print("⚠️ Error:", e)
        print("Check your API key or internet connection.")
        print("-" * 60)

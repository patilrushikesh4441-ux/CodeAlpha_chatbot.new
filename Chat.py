# 1. Import modules
import tkinter as tk
from tkinter import scrolledtext

# 2. Chatbot logic (unchanged from before)
def simple_chatbot(user):
    user_inp = user.lower()

    greetings = ['hi', 'hello', 'hey', 'hola']
    questions_patterns = ['how are you', 'how was your day']
    name_patterns = ['what is your name']
    goodbye_patterns = ['bye', 'adios']
    thanks_patterns = ['thank you', 'thanks', 'thx']

    if any(greeting in user_inp for greeting in greetings):
        return "Hello! How may I help you?"

    elif any(pattern in user_inp for pattern in questions_patterns):
        return "I'm doing good. My day was great. Thank you for asking!"

    elif any(pattern in user_inp for pattern in name_patterns):
        return "My name is Maya. I'm an AI based Chatbot."

    elif any(pattern in user_inp for pattern in goodbye_patterns):
        return "Goodbye! Have a good day!"

    elif any(pattern in user_inp for pattern in thanks_patterns):
        return "You're Welcome!"

    else:
        return "I'm sorry, I didn't understand that. Please ask another question."

# 3. Function to handle sending message
def send_message(event=None):  # Added event for Enter key binding
    try:
        user_text = user_entry.get().strip()  # Strip whitespace
        if user_text == "":
            return

        # Temporarily enable chat area for inserting
        chat_area.config(state=tk.NORMAL)
        # Insert user message in blue
        chat_area.insert(tk.END, "You: ", "user")
        chat_area.insert(tk.END, user_text + "\n", "user")
        response = simple_chatbot(user_text)
        # Insert bot message in green
        chat_area.insert(tk.END, "Chatbot: ", "bot")
        chat_area.insert(tk.END, response + "\n\n", "bot")
        # Disable chat area to prevent editing
        chat_area.config(state=tk.DISABLED)

        user_entry.delete(0, tk.END)
        chat_area.yview(tk.END)  # Scroll to the end
    except Exception as e:
        # Basic error handling
        chat_area.config(state=tk.NORMAL)
        chat_area.insert(tk.END, f"Error: {str(e)}\n\n", "error")
        chat_area.config(state=tk.DISABLED)

# 4. Create GUI window
window = tk.Tk()
window.title("AI Chatbot - Enhanced Edition")
window.geometry("500x600")
window.resizable(True, True)
window.minsize(400, 500)  # Minimum size
window.configure(bg="#f0f0f0")  # Light gray background

# 5. Title label
title_label = tk.Label(window, text="AI Chatbot", font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#333")
title_label.pack(pady=10)

# 6. Chat display area
chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, state=tk.DISABLED, 
                                      bg="white", fg="black", font=("Arial", 12),
                                      relief=tk.FLAT, borderwidth=2)
chat_area.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
# Configure tags for colored text
chat_area.tag_configure("user", foreground="blue", font=("Arial", 12, "bold"))
chat_area.tag_configure("bot", foreground="green", font=("Arial", 12))
chat_area.tag_configure("error", foreground="red", font=("Arial", 12, "italic"))
# Insert initial message
chat_area.config(state=tk.NORMAL)
chat_area.insert(tk.END, "Chatbot: Hola! I'm an AI based chatbot.\n\n", "bot")
chat_area.config(state=tk.DISABLED)

# 7. User input box
user_entry = tk.Entry(window, font=("Arial", 14), bg="white", fg="black", 
                      relief=tk.FLAT, borderwidth=2)
user_entry.pack(padx=20, pady=5, fill=tk.X)
user_entry.focus()  # Set focus to entry box

# 8. Send button
send_btn = tk.Button(window, text="Send", command=send_message, font=("Arial", 12, "bold"),
                     bg="#4CAF50", fg="white", relief=tk.RAISED, borderwidth=2)
send_btn.pack(pady=10)

# 9. Bind Enter key to send message
window.bind('<Return>', send_message)

# 10. Run application
window.mainloop()

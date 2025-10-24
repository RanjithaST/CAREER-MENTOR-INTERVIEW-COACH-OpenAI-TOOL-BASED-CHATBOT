import tkinter as tk
from tkinter import scrolledtext
import cbackend
# A simple function to handle bot responses
def get_bot_response(user_input):
    # Here, you can add any logic for your chatbot's response
    # For demonstration, we'll use a simple response
    return "You said: " + user_input

# Function to handle sending message
def send_message():
    user_input = user_entry.get()
    if user_input.strip() != "":
        # Display user's question
        chat_area.config(state=tk.NORMAL)
        chat_area.insert(tk.END, f"You: {user_input}\n", "user")
        user_entry.delete(0, tk.END)

        # Get bot response and display
        bot_response = cbackend.GenerateResponse(user_input)
        chat_area.insert(tk.END, f"Bot: {bot_response}\n", "bot")
        chat_area.config(state=tk.DISABLED)
        
        # Auto-scroll to the bottom
        chat_area.yview(tk.END)

# Initialize main window
root = tk.Tk()
root.title("Career Mentor and Interview Coach")
root.geometry("500x600")
root.resizable(False, False)

# Scrollable chat area
chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state=tk.DISABLED, font=("Arial", 12))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Tag configuration for different colors
chat_area.tag_config("user", foreground="blue")
chat_area.tag_config("bot", foreground="green")

# Entry box for user input
user_entry = tk.Entry(root, font=("Arial", 14))
user_entry.pack(padx=10, pady=10, fill=tk.X)

# Send button
send_button = tk.Button(root, text="Send", command=send_message, font=("Arial", 12))
send_button.pack(padx=10, pady=10)

# Bind Enter key to send message
root.bind('<Return>', lambda event: send_message())

# Start the Tkinter event loop
root.mainloop()
import socket
import threading
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

HOST = input("Enter server IP: ")
PORT = 5000
name = input("Enter your name: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))


# ================= GUI =================
app = ctk.CTk()
app.title("Chat App")
app.geometry("500x500")

chat_box = ctk.CTkTextbox(app, width=480, height=400)
chat_box.pack(pady=10)
chat_box.configure(state="disabled")

entry = ctk.CTkEntry(app, width=380)
entry.pack(side="left", padx=10, pady=10)

def send_message():
    msg = entry.get()
    if msg:
        message = f"{name}: {msg}"
        client.send(message.encode())
        entry.delete(0, "end")

send_btn = ctk.CTkButton(app, text="Send", command=send_message)
send_btn.pack(side="left", padx=5)


# ================= Networking =================
def receive():
    while True:
        try:
            message = client.recv(1024).decode()

            if message == "NAME":
                client.send(name.encode())
            else:
                chat_box.configure(state="normal")
                chat_box.insert("end", message + "\n")
                chat_box.configure(state="disabled")
                chat_box.see("end")
        except:
            break

threading.Thread(target=receive, daemon=True).start()


# enter key to send
def on_enter(event):
    send_message()

entry.bind("<Return>", on_enter)

app.mainloop()
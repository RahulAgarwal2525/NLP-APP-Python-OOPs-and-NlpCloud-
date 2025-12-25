from http.client import responses
from tkinter import *
from tkinter import messagebox

from mydb import Database
from myapi import API

class NLPApp:

    def __init__(self):
        # Database object
        self.dbo = Database()
        self.apio = API()

        # UI Configuration Constants
        self.primary_bg = "#2C3E50"  # Dark Slate Blue
        self.secondary_bg = "#34495E"  # Lighter Slate
        self.accent_color = "#1ABC9C"  # Teal/Green for actions
        self.text_color = "#ECF0F1"  # Off-white
        self.font_header = ("Verdana", 20, "bold")
        self.font_body = ("Verdana", 10)
        self.font_btn = ("Verdana", 10, "bold")

        # Login GUI
        self.root = Tk()
        self.root.title("NLP Cloud App")
        # specific icon path handled here
        try:
            self.root.iconbitmap("resources/favicon.ico")
        except:
            pass  # Handle case where icon is missing

        self.root.geometry("350x600")  # Made slightly taller and narrower for a "mobile/card" look
        self.root.configure(background=self.primary_bg)

        self.login_gui()

        self.root.mainloop()

    def clear(self):
        # clear the existing gui
        for i in self.root.pack_slaves():
            i.destroy()

    def login_gui(self):
        self.clear()

        heading = Label(self.root, text="NLP App", fg=self.text_color, bg=self.primary_bg)
        heading.pack(pady=(50, 20))
        heading.configure(font=self.font_header)

        lab1 = Label(self.root, text="Enter your Email", fg=self.text_color, bg=self.primary_bg, font=self.font_body)
        lab1.pack(pady=(10, 5))

        self.email_ip = Entry(self.root, width=30, fg="#2C3E50", bg="white", font=self.font_body, relief="flat")
        self.email_ip.pack(pady=(0, 10), ipady=5)

        lab2 = Label(self.root, text="Enter Password", fg=self.text_color, bg=self.primary_bg, font=self.font_body)
        lab2.pack(pady=(10, 5))

        self.pass_ip = Entry(self.root, width=30, fg="#2C3E50", bg="white", show="*", font=self.font_body,
                             relief="flat")
        self.pass_ip.pack(pady=(0, 20), ipady=5)

        login_btn = Button(self.root, text="Login", width=20, height=2,
                           bg=self.accent_color, fg="white", font=self.font_btn,
                           relief="flat", cursor="hand2", command=self.perform_login)
        login_btn.pack(pady=(10, 10))

        lab3 = Label(self.root, text="Not a Member?", fg=self.text_color, bg=self.primary_bg, font=("Verdana", 9))
        lab3.pack(pady=(20, 5))

        redirect_btn = Button(self.root, text="Register Now", width=15,
                              bg=self.secondary_bg, fg=self.text_color, font=("Verdana", 8),
                              relief="flat", cursor="hand2", command=self.register_gui)
        redirect_btn.pack(pady=(0, 10))

    def register_gui(self):
        self.clear()

        heading = Label(self.root, text="Register", fg=self.text_color, bg=self.primary_bg)
        heading.pack(pady=(40, 20))
        heading.configure(font=self.font_header)

        lab0 = Label(self.root, text="Enter your Name", fg=self.text_color, bg=self.primary_bg, font=self.font_body)
        lab0.pack(pady=(10, 5))
        self.name_ip = Entry(self.root, width=30, fg="#2C3E50", bg="white", font=self.font_body, relief="flat")
        self.name_ip.pack(pady=(0, 10), ipady=5)

        lab1 = Label(self.root, text="Enter your Email", fg=self.text_color, bg=self.primary_bg, font=self.font_body)
        lab1.pack(pady=(10, 5))
        self.email_ip = Entry(self.root, width=30, fg="#2C3E50", bg="white", font=self.font_body, relief="flat")
        self.email_ip.pack(pady=(0, 10), ipady=5)

        lab2 = Label(self.root, text="Choose Password", fg=self.text_color, bg=self.primary_bg, font=self.font_body)
        lab2.pack(pady=(10, 5))
        self.pass_ip = Entry(self.root, width=30, fg="#2C3E50", bg="white", show="*", font=self.font_body,
                             relief="flat")
        self.pass_ip.pack(pady=(0, 20), ipady=5)

        register_btn = Button(self.root, text="Create Account", width=20, height=2,
                              bg=self.accent_color, fg="white", font=self.font_btn,
                              relief="flat", cursor="hand2", command=self.perform_registration)
        register_btn.pack(pady=(10, 10))

        lab3 = Label(self.root, text="Already a Member?", fg=self.text_color, bg=self.primary_bg, font=("Verdana", 9))
        lab3.pack(pady=(20, 5))

        redirect_btn = Button(self.root, text="Login Here", width=15,
                              bg=self.secondary_bg, fg=self.text_color, font=("Verdana", 8),
                              relief="flat", cursor="hand2", command=self.login_gui)
        redirect_btn.pack(pady=(0, 10))

    def perform_registration(self):
        # fetch data from the GUI
        name = self.name_ip.get()
        email = self.email_ip.get()
        password = self.pass_ip.get()

        # Basic validation
        if not name or not email or not password:
            messagebox.showerror("Error", "All fields are required")
            return

        response = self.dbo.add_data(name, email, password)

        if response == 0:
            messagebox.showerror("Registration Failed", "Email already registered")
        else:
            messagebox.showinfo("Registration Successful", "Thank you for registering")
            self.login_gui()  # Auto redirect to login

    def perform_login(self):
        email = self.email_ip.get()
        password = self.pass_ip.get()

        response = self.dbo.search(email, password)
        if response == 0:
            messagebox.showerror("Failure", "Wrong Credentials")
        else:
            self.home_gui()

    def home_gui(self):
        self.clear()

        heading = Label(self.root, text="Dashboard", fg=self.text_color, bg=self.primary_bg)
        heading.pack(pady=(40, 30))
        heading.configure(font=self.font_header)

        sentiment_btn = Button(self.root, text="Sentiment Analysis", width=25, height=3,
                               bg=self.secondary_bg, fg=self.text_color, font=self.font_btn,
                               relief="flat", cursor="hand2", command=self.sentiment_gui)
        sentiment_btn.pack(pady=(10, 10))

        ner_btn = Button(self.root, text="Entity Recognition", width=25, height=3,
                         bg=self.secondary_bg, fg=self.text_color, font=self.font_btn,
                         relief="flat", cursor="hand2", command=self.ner_gui)
        ner_btn.pack(pady=(10, 30))

        logout_btn = Button(self.root, text="Logout", width=15, height=1,
                            bg="#e74c3c", fg="white", font=("Verdana", 9),  # Red for logout
                            relief="flat", cursor="hand2", command=self.login_gui)
        logout_btn.pack(pady=(20, 10))

    def sentiment_gui(self):
        self.clear()

        heading = Label(self.root, text="Sentiment Analysis", fg=self.text_color, bg=self.primary_bg)
        heading.pack(pady=(40, 20))
        heading.configure(font=self.font_header)

        label1 = Label(self.root, text="Enter text to analyze:", fg=self.text_color, bg=self.primary_bg,
                       font=self.font_body)
        label1.pack(pady=(10, 10))

        self.sent_ip = Entry(self.root, width=30, fg="#2C3E50", bg="white", font=self.font_body, relief="flat")
        self.sent_ip.pack(pady=(5, 20), ipady=5)

        sent_btn = Button(self.root, text="Analyze", width=20, height=2,
                          bg=self.accent_color, fg="white", font=self.font_btn,
                          relief="flat", cursor="hand2", command=self.do_sent_analysis)
        sent_btn.pack(pady=(10, 10))

        self.sent_result = Label(self.root, text="", fg=self.text_color, bg=self.primary_bg,
                                 font=("Verdana", 11, "italic"), wraplength=300)
        self.sent_result.pack(pady=(20, 10))

        back_btn = Button(self.root, text="< Back", width=10,
                          bg=self.secondary_bg, fg=self.text_color, font=("Verdana", 8),
                          relief="flat", cursor="hand2", command=self.home_gui)
        back_btn.pack(pady=(30, 10))

    def ner_gui(self):
        self.clear()

        heading = Label(self.root, text="Entity Recognition", fg=self.text_color, bg=self.primary_bg)
        heading.pack(pady=(40, 20))
        heading.configure(font=self.font_header)

        label1 = Label(self.root, text="Enter the text:", fg=self.text_color, bg=self.primary_bg, font=self.font_body)
        label1.pack(pady=(10, 5))

        self.ner_ip = Entry(self.root, width=30, fg="#2C3E50", bg="white", font=self.font_body, relief="flat")
        self.ner_ip.pack(pady=(0, 10), ipady=5)

        label2 = Label(self.root, text="Target Entity:", fg=self.text_color, bg=self.primary_bg, font=self.font_body)
        label2.pack(pady=(10, 5))

        self.ner_et = Entry(self.root, width=30, fg="#2C3E50", bg="white", font=self.font_body, relief="flat")
        self.ner_et.pack(pady=(0, 20), ipady=5)

        ner_btn = Button(self.root, text="Analyze", width=20, height=2,
                         bg=self.accent_color, fg="white", font=self.font_btn,
                         relief="flat", cursor="hand2", command=self.do_ner)
        ner_btn.pack(pady=(10, 10))

        self.ner_result = Label(self.root, text="", fg=self.text_color, bg=self.primary_bg,
                                font=("Verdana", 11, "italic"), wraplength=300)
        self.ner_result.pack(pady=(20, 10))

        back_btn = Button(self.root, text="< Back", width=10,
                          bg=self.secondary_bg, fg=self.text_color, font=("Verdana", 8),
                          relief="flat", cursor="hand2", command=self.home_gui)
        back_btn.pack(pady=(30, 10))

    def do_sent_analysis(self):
        text = self.sent_ip.get()
        if not text:
            self.sent_result.configure(text="Please enter text first.")
            return

        # Using the clean f-string approach we discussed earlier
        try:
            response = self.apio.sent_analysis(text)
            txt = ""
            for i in response['scored_labels']:
                txt = txt + f"{i['label']} -> {i['score']}\n"

            self.sent_result.configure(text=txt)
        except Exception as e:
            self.sent_result.configure(text="Analysis failed.")

    def do_ner(self):
        text = self.ner_ip.get()
        entity = self.ner_et.get()
        if not text or not entity:
            self.ner_result.configure(text="Please fill both fields.")
            return

        try:
            response = self.apio.ner(text, entity)
            entities_list = response.get('entities', [])
            extracted_texts = [item['text'] for item in entities_list]
            if extracted_texts:
                result_text = ", ".join(extracted_texts)
            else:
                result_text = "No entities found."
            self.ner_result.configure(text=result_text)
        except:
            self.ner_result.configure(text="NER failed.")


nlp = NLPApp()
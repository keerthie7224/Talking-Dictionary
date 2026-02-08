from tkinter import *
from tkinter import messagebox
import pyttsx3
import speech_recognition as sr
from difflib import get_close_matches
import nltk
from nltk.corpus import wordnet as wn
from PIL import Image, ImageTk

# Initialize TTS engine
engine = pyttsx3.init()

# Download WordNet if not already downloaded
nltk.download('wordnet')

def wordaudio():
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # Female voice
    engine.say(enterwordentry.get())
    engine.runAndWait()

def meaningaudio():
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)  # Male voice
    engine.say(textarea.get(1.0, END))
    engine.runAndWait()

def iexit():
    res = messagebox.askyesno('Confirm', 'Do you want to exit?')
    if res:
        root.destroy()

def clear():
    textarea.config(state=NORMAL)
    enterwordentry.delete(0, END)
    textarea.delete(1.0, END)
    textarea.config(state=DISABLED)

def search():
    word = enterwordentry.get().lower()
    synsets = wn.synsets(word)
    if synsets:
        meaning = ""
        for syn in synsets:
            meaning += f"• {syn.definition()}\n\n"
        textarea.config(state=NORMAL)
        textarea.delete(1.0, END)
        textarea.insert(END, meaning)
        textarea.config(state=DISABLED)
    else:
        close_matches = get_close_matches(word, [w.name() for w in wn.all_synsets()])
        if close_matches:
            close_match = close_matches[0]
            res = messagebox.askyesno('Confirm', f'Did you mean "{close_match}" instead?')
            if res:
                synsets = wn.synsets(close_match)
                meaning = ""
                for syn in synsets:
                    meaning += f"• {syn.definition()}\n\n"
                textarea.config(state=NORMAL)
                textarea.delete(1.0, END)
                textarea.insert(END, meaning)
                textarea.config(state=DISABLED)
            else:
                textarea.config(state=NORMAL)
                textarea.delete(1.0, END)
                textarea.config(state=DISABLED)
                messagebox.showinfo('Information', 'Please type a correct word')
                enterwordentry.delete(0, END)
        else:
            messagebox.showerror('Error', 'The word does not exist. Please double-check it.')
            enterwordentry.delete(0, END)

def listen_word():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        print("Listening for word...")
        audio = r.listen(source)
    try:
        word = r.recognize_google(audio)
        print(f"Recognized: {word}")
        enterwordentry.delete(0, END)
        enterwordentry.insert(0, word)
        recognized_word_label.config(text=f"Recognized Word: {word}")
        search()
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
    except sr.RequestError:
        print("Could not request results; check your network connection.")

# ---------------- GUI ----------------

root = Tk()
root.geometry('1000x626+100+50')
root.title('Talking Dictionary')
root.resizable(0, 0)

# 🔽 Background image
bgimage = PhotoImage(file='bg.png')
bgLabel = Label(root, image=bgimage)
bgLabel.place(x=0, y=0, relwidth=1, relheight=1)

# 🔽 Load and resize images using Pillow with correct resampling for Pillow >=10
searchimg = Image.open('search.png').resize((50, 50), Image.Resampling.LANCZOS)
searchimage = ImageTk.PhotoImage(searchimg)

micimg = Image.open('mic.png').resize((40, 40), Image.Resampling.LANCZOS)
micimage = ImageTk.PhotoImage(micimg)

audioimg = Image.open('mic.png').resize((40, 40), Image.Resampling.LANCZOS)
audioimage = ImageTk.PhotoImage(audioimg)

clearimg = Image.open('cancel.png').resize((50, 50), Image.Resampling.LANCZOS)
clearimage = ImageTk.PhotoImage(clearimg)

exitimg = Image.open('exit.png').resize((50, 50), Image.Resampling.LANCZOS)
exitimage = ImageTk.PhotoImage(exitimg)

# 🔽 Word input
enterwordLabel = Label(root, text='Enter Word', font=('castellar', 29, 'bold'),
                       fg='whitesmoke', bg='#f48a6f')
enterwordLabel.place(x=530, y=20)

enterwordentry = Entry(root, font=('arial', 23, 'bold'), bd=8, relief=GROOVE, justify=CENTER)
enterwordentry.place(x=510, y=80)
enterwordentry.focus_set()

# 🔽 Recognized word display
recognized_word_label = Label(root, text="Recognized Word: ", font=('arial', 16))
recognized_word_label.place(x=510, y=120)

# 🔽 Buttons
searchButton = Button(root, image=searchimage, bd=0, bg='whitesmoke',
                      activebackground='whitesmoke', cursor='hand2', command=search)
searchButton.place(x=620, y=150)

micButton = Button(root, image=micimage, bd=0, bg='whitesmoke',
                   activebackground='whitesmoke', cursor='hand2', command=listen_word)
micButton.place(x=710, y=153)

# 🔽 Meaning display
meaninglabel = Label(root, text='Meaning', font=('castellar', 29, 'bold'),
                     fg='whitesmoke', bg='#f48a6f')
meaninglabel.place(x=580, y=240)

textarea = Text(root, font=('arial', 18, 'bold'), height=8, width=34,
                bd=8, relief=GROOVE, wrap='word', state=DISABLED)
textarea.place(x=460, y=300)

# 🔽 Bottom buttons
audioButton = Button(root, image=audioimage, cursor='hand2', command=meaningaudio)
audioButton.place(x=530, y=555)

clearButton = Button(root, image=clearimage, bd=0, bg='whitesmoke',
                     activebackground='whitesmoke', cursor='hand2', command=clear)
clearButton.place(x=660, y=555)

exitButton = Button(root, image=exitimage, bd=0, bg='whitesmoke',
                    activebackground='whitesmoke', cursor='hand2', command=iexit)
exitButton.place(x=790, y=555)

root.mainloop()

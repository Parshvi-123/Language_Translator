from tkinter import *
from tkinter import ttk
from googletrans import LANGUAGES,Translator

root=Tk()   # to create the screen
root.geometry("1100x600")
root.title("Language Translator")
root["bg"]="light blue"

a=Label(root,text="Language Translator", font="arial 20 bold", foreground="black", background="yellow" )
a.pack()

#to add functionality
'''
Src is used for taking input into combo box that user select.
Dest is used for giving output in another conbo box that user select in output language. 
'''
def translatee():
    trans = Translator()
    translate_text=trans.translate(text = b_text_box.get(1.0,END), src=input_lang.get(), dest=output_lang.get())
    c_text_box.delete(1.0,END)
    c_text_box.insert(END,translate_text.text)

Languages =list(LANGUAGES.values())  # list of languages

b=Frame(root,width=450, height=480, background="pink", border=30, highlightbackground="black", highlightthickness=4 )
b.place(x=200,y=100)

# create drop down list here drop down list is also known as Combobox
input_lang = ttk.Combobox(root,values=Languages)
input_lang.set("Select Language")
input_lang.place(x=470,y=153, height=35)

b_label=Label(root,text="Input language",foreground="black",background="orange",font="arial 20 bold")
b_label.place(x=220,y=150)


b_text_box=Text(root,width=42,height=15, borderwidth=5)
b_text_box.place(x=250,y=250)

c=Frame(root,width=450, height=480, background="pink", border=30, highlightbackground="black", highlightthickness=4 )
c.place(x=700,y=100)

# create drop down list here drop down list is also known as Combobox
output_lang = ttk.Combobox(root,values=Languages)
output_lang.set("Select Language")
output_lang.place(x=980,y=153,height=35)

c_label=Label(root,text="Output language",foreground="black",background="orange",font="arial 20 bold")
c_label.place(x=720,y=150)

c_text_box=Text(root,width=42,height=15, borderwidth=5)
c_text_box.place(x=750,y=250)

btn=Button(root,text="Translate",width=10,bd=6,padx=10,pady=15,font="arial 15 bold", command=translatee)
btn.place(x=600,y=600)

mainloop()  #To hold the screen
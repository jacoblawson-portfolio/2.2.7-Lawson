# p227_starter_one_button_shell.py
# Note this will not run in the code editor and must be downloaded

import subprocess
import tkinter as tk
import tkinter.scrolledtext as tksc
from tkinter import filedialog
from tkinter.filedialog import asksaveasfilename


#create functions

def do_command(command):
        global command_textbox
        # If url_entry is blank, use localhost IP address 
        url_val = url_entry.get()
        if (len(url_val) == 0):
            url_val = "127.0.0.1"
        command_textbox.delete(1.0, tk.END)
        command_textbox.insert(tk.END, command + " working....\n")
        command_textbox.update()

        with subprocess.Popen(command + ' ' + url_val, stdout=subprocess.PIPE, bufsize=1, universal_newlines=True) as p:
            for line in p.stdout:
                command_textbox.insert(tk.END,line)
                command_textbox.update()

def mSave():
  filename = asksaveasfilename(defaultextension='.txt',filetypes = (('Text files', '*.txt'),('Python files', '*.py *.pyw'),('All files', '*.*')))
  if filename is None:
    return
  file = open (filename, mode = 'w')
  text_to_save = command_textbox.get("1.0", tk.END)
  
  file.write(text_to_save)
  file.close()


def silly_button():
    global command_textbox
    command_textbox.insert(tk.END, "YUUUUUUUUUUUUUUUUUUUUUUJIIIIIIIIIIIIIIIIIIIII \n")
    command_textbox.update()
    
root = tk.Tk()
frame = tk.Frame(root)
frame.pack()

# set up button to run the do_command function
ping_btn = tk.Button(frame, text="Check to see if a URL is up and active", 
    command=lambda:do_command("ping"),
    bd = "5",
    cursor= "hand2",
    relief = "raised",
    activebackground= "darkgrey")

tracert_btn = tk.Button(frame, text="Find Packet Path",
    command = lambda:do_command("tracert"),
    bd = "5",
    cursor= "hand2",
    relief = "raised",
    activebackground= "darkgrey")

NsLookup_btn = tk.Button(frame, text="URL Information",
    command = lambda:do_command("NsLookup"),
    bd = "5",
    cursor= "hand2",
    relief = "raised",
    activebackground= "darkgrey")

ping_btn.pack(side = tk.LEFT,padx = 10) 
tracert_btn.pack(side = tk.LEFT, padx = 10)
NsLookup_btn.pack(side = tk.LEFT, padx = 10)



# creates the frame with label for the text box
frame_URL = tk.Frame(root, pady=10) # change frame color
frame_URL.pack()

# decorative label
url_label = tk.Label(frame_URL, text="Enter a URL of interest: ", 
    compound="center",
    font=("comic sans", 14),
    bd=0, 
    relief=tk.FLAT, 
    cursor="X_cursor")
url_label.pack(side=tk.LEFT)
url_entry= tk.Entry(frame_URL,  font=("Papyrus", 14)) # change font
url_entry.pack(side=tk.LEFT)

frame = tk.Frame(root) # change frame color
frame.pack()

# Adds an output box to GUI.
command_textbox = tksc.ScrolledText(frame, height=20, width=100, 
    background = "black", 
    fg = "limegreen",
    cursor = "X_cursor")
command_textbox.pack()

# add save button and cool button :p
save_btn = tk.Button(frame, text = "Save Output", 
    command = mSave, 
    bd = "5",
    cursor= "hand2",
    relief = "raised",
    activebackground= "darkgrey")
save_btn.pack()

bt_image = tk.PhotoImage(file="button.gif") 
bt_image = bt_image.subsample(1,6)

frame_him = tk.Frame(root, bg = "black")
frame_him.pack()


ran_btn = tk.Button(frame, text = ":P" ,
    image = bt_image,
    command= silly_button,
    cursor= "heart",
    overrelief= "raised")
ran_btn.pack(pady= 50 )

root.mainloop()

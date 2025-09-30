from tkinter import *
from tkinter import filedialog
import tkinter as tkinter
from tkinter.font import Font

# from numpy import WRAP, pad
import main


class Home:
    def __init__(self, root):
        self.root = root
        self.gui_function()

    def gui_function(self):
        self.design_gui()

    def encrypt(self):
        root.wm_state('iconic')
        top_level = Toplevel()
        top_level.geometry("850x300")

        def open_file():
            global filepath
            filepath = filedialog.askopenfile(initialdir="/C", title="Select", filetypes=(("png files", "*.*"),
                                                                                          ("all files", ".")))

        def set_dir():
            global outpath
            outpath = filedialog.askdirectory()

        def get_encrypt():
            msg = message_entry.get()
            key = key_entry.get()
            in_img = filepath.name
            out_img = outpath
            print(msg)
            print(key)
            print(filepath.name)
            print(outpath)
            main.encrpt_crypteg(msg, key, in_img, out_img)
            text2.set("Successfully encrypted and stored @ {}".format(outpath))

        message_lbl = Label(top_level, text="Message", font='Montserrat 10 bold', padx=100, pady=10)
        message_lbl.grid(row=0, column=1, columnspan=2)
        message_entry = Entry(top_level)
        message_entry.grid(row=0, column=3, columnspan=5, padx=0, pady=10)

        key_lbl = Label(top_level, text="Key", font='Montserrat 10 bold', padx=100, pady=10)
        key_lbl.grid(row=1, column=1, columnspan=2)
        key_entry = Entry(top_level)
        key_entry.grid(row=1, column=3, columnspan=5, padx=0, pady=10)

        input_path = Label(top_level, text="Input Path", font='Montserrat 10 bold', padx=200, pady=10)
        input_path.grid(row=2, column=1, columnspan=2)
        browse_input = Button(top_level, text="Browse", command=open_file, font='Montserrat 10 bold')
        browse_input.grid(row=2, column=3, columnspan=2)

        output_path = Label(top_level, text="Output Path", font='Montserrat 10 bold', padx=100, pady=10)
        output_path.grid(row=3, column=1, columnspan=2)
        browse_output = Button(top_level, text="Browse", command=set_dir, font='Montserrat 10 bold')
        browse_output.grid(row=3, column=3, columnspan=2)
        btn4 = Button(top_level, text="Submit", width=30, command=get_encrypt, font='Montserrat 10 bold')
        btn4.grid(row=4, column=2, columnspan=3, padx=300, pady=10)
        text2 = tkinter.StringVar()
        text2.set(" ")
        status = Label(top_level, anchor="center", textvariable=text2, font='Montserrat 10 bold')
        status.grid(row=5, columnspan=6)

    def encrypt2(self):
        root.wm_state('iconic')
        top_level = Toplevel()
        top_level.geometry("850x300")

        def open_file():
            global filepath
            filepath = filedialog.askopenfile(initialdir="/C", title="Select", filetypes=(("png files", "*.*"),
                                                                                      ("all files", ".")))

        def open_file2():
            global text
            text = filedialog.askopenfile(initialdir="/C", title="Select", filetypes=(("png files", "*.*"),
                                                                                      ("all files", ".")))

        def set_dir():
            global outpath
            outpath = filedialog.askdirectory()

        def get_encrypt():
            msg_path = text.name
            f = open(msg_path,'r')
            msg = f.read()
            key = key_entry.get()
            in_img = filepath.name
            out_img = outpath
            #print(msg)
            print(key)
            print(filepath.name)
            print(outpath)
            main.encrpt_crypteg(msg, key, in_img, out_img)
            text2.set("Successfully encrypted and stored @ {}".format(outpath))

        message_lbl = Label(top_level, text="Message File", font='Montserrat 10 bold', padx=100, pady=10)
        message_lbl.grid(row=0, column=1, columnspan=2)
        message_entry = Button(top_level, text="Browse", command=open_file2, font='Montserrat 10 bold')
        message_entry.grid(row=0, column=3, columnspan=5, padx=10, pady=10)

        key_lbl = Label(top_level, text="Key", font='Montserrat 10 bold', padx=100, pady=10)
        key_lbl.grid(row=1, column=1, columnspan=2)
        key_entry = Entry(top_level)
        key_entry.grid(row=1, column=3, columnspan=5, padx=10, pady=10)

        input_path = Label(top_level, text="Input Path", font='Montserrat 10 bold', padx=200, pady=10)
        input_path.grid(row=2, column=1, columnspan=2)
        browse_input = Button(top_level, text="Browse", command=open_file, font='Montserrat 10 bold')
        browse_input.grid(row=2, column=3, columnspan=2)

        output_path = Label(top_level, text="Output Path", font='Montserrat 10 bold', padx=100, pady=10)
        output_path.grid(row=3, column=1, columnspan=2)
        browse_output = Button(top_level, text="Browse", command=set_dir, font='Montserrat 10 bold')
        browse_output.grid(row=3, column=3, columnspan=2)
        btn4 = Button(top_level, text="Submit",width=30, command=get_encrypt, font='Montserrat 10 bold')
        btn4.grid(row=4, column=2, columnspan=3, padx=300, pady=10)
        text2 = tkinter.StringVar()
        text2.set(" ")
        status = Label(top_level, textvariable=text2, font='Montserrat 10 bold')
        status.grid(row=5, columnspan=6)

    def decrypt(self):
        root.wm_state('iconic')
        top_level = Toplevel()
        top_level.geometry("250x200")

        def open_file():
            global filepath
            filepath = filedialog.askopenfile(initialdir="/C", title="Select", filetypes=(("png files", "*.*"),
                                                                                          ("all files", ".")))

        def get_decrypt():
            key = key_entry.get()
            in_img = filepath.name
            out_file = ""
            print(key)
            print(filepath.name)
            msg = main.decrpt_crypteg(key, in_img, out_file)
            print(msg)
            text.set("Decrypted Message: {}".format(msg))

        key_lbl = Label(top_level, text="Key", font='Montserrat 10 bold', padx=30, pady=20)
        key_lbl.grid(row=1, column=0)
        key_entry = Entry(top_level)
        key_entry.grid(row=1, column=1)

        input_path = Label(top_level, text="Input Path", font='Montserrat 10 bold')
        input_path.grid(row=2, column=0, padx=10, pady=10)
        browse_input = Button(top_level, text="Browse", command=open_file, font='Montserrat 10 bold')
        browse_input.grid(row=2, column=1)
        btn5 = Button(top_level, text="Submit", command=get_decrypt, font='Montserrat 10 bold')
        btn5.grid(row=3, column=1, padx=10, pady=10)
        text = tkinter.StringVar()
        text.set("Decrypted Message: ")
        msg_output = Label(top_level, textvariable=text, font='Montserrat 10 bold')
        msg_output.grid(row=4, columnspan=4)

    def decrypt2(self):
        root.wm_state('iconic')
        top_level = Toplevel()
        top_level.geometry("850x300")
        

        def open_file():
            global filepath
            filepath = filedialog.askopenfile(initialdir="/C", title="Select", filetypes=(("png files", "*.*"),
                                                                                          ("all files", ".")))
        def set_dir():
            global outpath
            outpath = filedialog.askdirectory()

        def get_decrypt():
            key = key_entry.get()
            in_img = filepath.name
            out_file = outpath
            print(key)
            print(filepath.name)
            print(out_file)
            msg = main.decrpt_crypteg(key, in_img, out_file)
            text.set("Decrypted Message and stored @ : {}".format(msg))

        key_lbl = Label(top_level, text="Key", font='Montserrat 10 bold', padx=100, pady=20)
        key_lbl.grid(row=1, column=1, columnspan=2, padx=10, pady=10)
        key_entry = Entry(top_level)
        key_entry.grid(row=1, column=3, columnspan=5, padx=0,pady=10)

        input_path = Label(top_level, text="Input Path", font='Montserrat 10 bold',padx=200,pady=10)
        input_path.grid(row=2, column=1, columnspan=2, padx=10, pady=10)
        browse_input = Button(top_level, text="Browse", command=open_file, font='Montserrat 10 bold')
        browse_input.grid(row=2, column=3,columnspan=5)

        output_path = Label(top_level, text="Output Path", font='Montserrat 10 bold')
        output_path.grid(row=3, column=1,columnspan=2, padx=10, pady=10)
        browse_output = Button(top_level, text="Browse", command=set_dir, font='Montserrat 10 bold')
        browse_output.grid(row=3, column=3,columnspan=5)
        
        btn5 = Button(top_level, text="Submit", width=30, command=get_decrypt, font='Montserrat 10 bold')
        btn5.grid(row=4, column=2, columnspan=3, padx=10, pady=10)
        text = tkinter.StringVar()
        text.set("")
        msg_output = Label(top_level, textvariable=text, font='Montserrat 10 bold')
        msg_output.grid(row=5, columnspan=4)

    def design_gui(self):
        lbl1 = Label(root, text="Welcome to GeneCipher", font='Verdana 20 bold', fg="green",bg="black", padx=30, pady=30)
        lbl1.grid(row=0, columnspan=10)
        lbl2 = Label(root, text="This is a DNA Steganography Tool to encrypt and decrypt secret messages",
                     font='Montserrat 14 bold',fg="red",bg="black", padx=30, pady=30)
        lbl2.grid(row=1, columnspan=10)
        btn1 = Button(root, text="Encrypt Text", command=self.encrypt,fg="green",bg="white", font='Montserrat 10 bold')
        btn1.grid(row=3, column = 0, columnspan=6, padx=10, pady=10, ipadx=10, ipady=10)
        btn1 = Button(root, text="Decrypt Text", command=self.decrypt,fg="green",bg="white", font='Montserrat 10 bold')
        btn1.grid(row=4, column = 0, columnspan=6, padx=10, pady=10, ipadx=10, ipady=10)
        btn1 = Button(root, text="Encrypt Text File", command=self.encrypt2,fg="green",bg="white", font='Montserrat 10 bold')
        btn1.grid(row=3, column=6, columnspan=2, padx=10, pady=10, ipadx=10, ipady=10)
        btn1 = Button(root, text="Decrypt Text File", command=self.decrypt2,fg="green",bg="white", font='Montserrat 10 bold')
        btn1.grid(row=4, column=6, columnspan=2, padx=10, pady=10, ipadx=10, ipady=10)


if __name__ == '__main__':
    root = Tk()
    root.title("ZARONE")
    root.geometry("750x350")
    root['bg'] = 'black'
    root.eval('tk::PlaceWindow . center')
    app = Home(root)
    root.mainloop()

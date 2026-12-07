import sys
import io, pyAesCrypt
import os
from tkinter.messagebox import showinfo
from tkinter import Tk, Entry, StringVar, END
from tkinter import ttk

bufferSize = 64 * 1024

root = Tk()
root.title("FenrirCrypt")
root.resizable(False, False)
root.config(bg = "#10141c")
root.attributes("-toolwindow", True)
 

value_var = StringVar(value="SELECT")
event_bar = ["Encrypt", "Decrypt"]


def password_get():
    a = entry.get()
    return a

def main():
    try:
        print(qua)
        password = password_get()
        if password == 'password:':
            showinfo(title="FenrirCrypt", message="☢️ВВЕДИТЕ ПАРОЛЬ☢️\n🟢Ошибка!!!🟢")


        elif len(password) > 5:
            if qua == 'Encrypt':
                method = (qua == 'Encrypt')
                if not test_crypt(file_path, method):
                    return
                try:
                    MemoryCrypter(file_path, method, password)
                    root.destroy()
                except Exception as e:
                    showinfo(title="FenrirCrypt", message=f"☢️ОШИБКА: {e}☢️")
            else:
                method = (qua == 'Encrypt')
                if not test_crypt(file_path, method):
                    return
                try:
                    MemoryCrypter(file_path, method, password)
                    root.destroy()
                except Exception as e:
                     showinfo(title="FenrirCrypt", message=f"☢️ОШИБКА: {e}☢️")
        else:
            showinfo(title="FenrirCrypt", message="☢️ПАРОЛЬ ДОЛЖЕН БЫТЬ НЕ МЕНЕЕ 6 СИМВОЛОВ☢️\n🟢Ошибка!!!🟢")
    except NameError:
        showinfo(title="FenrirCrypt", message="☢️ВЫБЕРИТЕ ШИФРОВАТЬ ИЛИ ДЕШИФРОВАТЬ☢️\n🟢Ошибка!!!🟢")

def selected_func(event):
    global qua
    qua = func.get()



def test_crypt(path, cry):
    ext = path.rsplit('.', 1)[-1]
    if cry:
        if ext == 'fr':
            showinfo(title="FenrirCrypt",
                     message="☢️ФАЙЛ УЖЕ ЗАШИФРОВАН☢️\n🟢Ошибка!!!🟢")
            root.destroy()
            return False
        return True
    else:
        if ext != 'fr':
            showinfo(title="FenrirCrypt",
                     message="☢️ФАЙЛ ЕЩЕ НЕ БЫЛ ЗАШИФРОВАН☢️\n🟢Ошибка!!!🟢")
            root.destroy()
            return False
        return True

def MemoryCrypter(path, cry, password):
    sequence_bytes = io.BytesIO()
    with open(path, "rb") as f:
        file_content = io.BytesIO(f.read())

    with open(path, "wb") as f:
        if cry:
            pyAesCrypt.encryptStream(
                file_content,
                sequence_bytes,
                password,
                bufferSize
                )
        else:
            pyAesCrypt.decryptStream(
                file_content,
                sequence_bytes,
                password,
                bufferSize,
                len(file_content.getvalue())
                )
        f.write(sequence_bytes.getvalue())

    if cry:
        os.rename(path, path + '.fr')
    else:
        os.rename(path, path.removesuffix('.fr'))




if __name__ == "__main__":    
    if len(sys.argv) > 1:
        try:
            global file_path
            file_path = sys.argv[1]
        
            entry = ttk.Entry()
            entry.grid(padx=0, pady=5)
            entry.insert(0, "password:")
            entry.bind("<FocusIn>", lambda e: entry.delete(0, END) if entry.get() == "password:" else None)



            func = ttk.Combobox(root,textvariable=value_var, values=event_bar, font=("Comic Sans MS", 10), state='readonly')
            func.grid(row=2, column=0, padx=10, pady=10)
            func.bind("<<ComboboxSelected>>", selected_func)

            btn = ttk.Button(root, text="START", command=lambda: main())
            btn.grid(row=4, column=0)
 
            root.mainloop()
            #[1]Encrypt [2]Decrypt
        except:
            showinfo(title="FenrirCrypt", message="☢️ФАЙЛ НЕ БЫЛ ПЕРЕДАН☢️\n🟢Ошибка!!!🟢")
    else:
        showinfo(title="FenrirCrypt", message="☢️ФАЙЛ НЕ БЫЛ ПЕРЕДАН☢️\n🟢Ошибка!!!🟢")

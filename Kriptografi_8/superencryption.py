import tkinter as tk
from tkinter import messagebox, scrolledtext

class SuperEncryption:
    def __init__(self):
        self.alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

    def vigenere(self, text, key, mode='encrypt'):
        text = text.upper().replace(" ", "")
        key = key.upper().replace(" ", "")
        result = ""
        for i in range(len(text)):
            p = self.alphabet.index(text[i])
            k = self.alphabet.index(key[i % len(key)])
            if mode == 'encrypt':
                c = (p + k) % 26
            else:
                c = (p - k) % 26
            result += self.alphabet[c]
        return result

    def hill_2x2(self, text, mode='encrypt'):
        text = text.upper().replace(" ", "")
        if mode == 'encrypt' and len(text) % 2 != 0: 
            text += "X" 
        
        if mode == 'encrypt':
            k = [3, 3, 2, 5] # Matriks Kunci
        else:
            k = [15, 17, 20, 9] # Invers Matriks
            
        result = ""
        for i in range(0, len(text), 2):
            p1 = self.alphabet.index(text[i])
            p2 = self.alphabet.index(text[i+1])
            c1 = (k[0]*p1 + k[1]*p2) % 26
            c2 = (k[2]*p1 + k[3]*p2) % 26
            result += self.alphabet[c1] + self.alphabet[c2]
        return result

class AppGUI:
    def __init__(self, root):
        self.crypto = SuperEncryption()
        self.root = root
        self.root.title("UAS Kriptografi - Superenkripsi")
        self.root.geometry("500x600")
        self.root.configure(padx=20, pady=20, bg="#f0f0f0")

        tk.Label(root, text="MASUKKAN TEKS (ASLI/CIPHER):", font=("Arial", 10, "bold"), bg="#f0f0f0").pack()
        self.input_box = tk.Entry(root, width=45, font=("Arial", 12))
        self.input_box.pack(pady=5)

        tk.Label(root, text="KUNCI VIGENERE:", font=("Arial", 10, "bold"), bg="#f0f0f0").pack()
        self.key_box = tk.Entry(root, width=45, font=("Arial", 12))
        self.key_box.pack(pady=5)

        btn_frame = tk.Frame(root, bg="#f0f0f0")
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="🔒 ENKRIPSI", command=self.do_encrypt, bg="#27ae60", fg="white", width=15, font=("Arial", 10, "bold")).grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="🔓 DEKRIPSI", command=self.do_decrypt, bg="#e74c3c", fg="white", width=15, font=("Arial", 10, "bold")).grid(row=0, column=1, padx=10)

        tk.Label(root, text="DETAIL LOG SUPERENKRIPSI:", font=("Arial", 10, "bold"), bg="#f0f0f0").pack()
        self.output_log = scrolledtext.ScrolledText(root, width=55, height=15, font=("Courier New", 10))
        self.output_log.pack(pady=5)

    def do_encrypt(self):
        txt = self.input_box.get().strip().upper()
        key = self.key_box.get().strip().upper()
        if not txt or not key:
            messagebox.showwarning("Peringatan", "Isi Teks dan Kunci!")
            return
        
        # 1. Tahap Vigenere
        res_vigenere = self.crypto.vigenere(txt, key, 'encrypt')
        # 2. Tahap Hill
        res_final = self.crypto.hill_2x2(res_vigenere, 'encrypt')
        
        self.show_res("ENKRIPSI", txt, res_vigenere, res_final)

    def do_decrypt(self):
        txt = self.input_box.get().strip().upper()
        key = self.key_box.get().strip().upper()
        if not txt or not key:
            messagebox.showwarning("Peringatan", "Isi Teks dan Kunci!")
            return
        
        # 1. Tahap Hill (Invers)
        res_hill = self.crypto.hill_2x2(txt, 'decrypt')
        # 2. Tahap Vigenere (Invers)
        res_final = self.crypto.vigenere(res_hill, key, 'decrypt')
        
        self.show_res("DEKRIPSI", txt, res_hill, res_final)

    def show_res(self, mode, original, step1, final):
        self.output_log.delete(1.0, tk.END)
        msg = f"--- PROSES {mode} ---\n\n"
        
        if mode == "ENKRIPSI":
            msg += f"1. INPUT (Plaintext) : {original}\n"
            msg += f"2. HASIL VIGENERE    : {step1}\n"
            msg += f"3. HASIL HILL CIPHER : {final} (Final)\n"
            msg += "\n[Keterangan: Vigenere -> Hill]"
        else:
            msg += f"1. INPUT (Ciphertext) : {original}\n"
            msg += f"2. HASIL HILL INVERS  : {step1}\n"
            msg += f"3. HASIL VIGENERE INV : {final} (Final)\n"
            msg += "\n[Keterangan: Hill Inv -> Vigenere Inv]"
            
        msg += "\n\nStatus: Sukses!"
        self.output_log.insert(tk.END, msg)

if __name__ == "__main__":
    root = tk.Tk()
    AppGUI(root)
    root.mainloop()
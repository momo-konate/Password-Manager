import json
import os
import random
import string
from tkinter import Tk, Canvas, Label, Entry, Button, PhotoImage, messagebox, TclError

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")
LOGO_FILE = os.path.join(BASE_DIR, "logo.png")
DEFAULT_EMAIL = "momo@email.com"
RED = "#d9433b"


# ---------------------------- GÉNÉRATEUR DE MOT DE PASSE ------------------------------- #
def generate_password():
    """Génère un mot de passe aléatoire de 16 caractères et le copie."""
    chars = [random.choice(string.ascii_letters) for _ in range(8)]
    chars += [random.choice(string.digits) for _ in range(4)]
    chars += [random.choice(string.punctuation) for _ in range(4)]
    random.shuffle(chars)
    password = "".join(chars)

    password_entry.delete(0, "end")
    password_entry.insert(0, password)
    window.clipboard_clear()
    window.clipboard_append(password)  # copié dans le presse-papiers


# ---------------------------- SAUVEGARDE ------------------------------- #
def save():
    website = website_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get()

    if not website or not email or not password:
        messagebox.showwarning("Oups", "Merci de remplir tous les champs.")
        return

    ok = messagebox.askokcancel(
        website,
        f"Détails saisis :\n\nWebsite : {website}\nEmail : {email}\n"
        f"Mot de passe : {password}\n\nEnregistrer ?",
    )
    if not ok:
        return

    new_data = {website: {"email": email, "password": password}}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    data.update(new_data)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    website_entry.delete(0, "end")
    password_entry.delete(0, "end")
    website_entry.focus()


# ---------------------------- CHARGEMENT DU LOGO ------------------------------- #
def load_logo():
    """Charge le logo en 200x200. Retourne None si impossible (→ logo dessiné)."""
    print("Je cherche :", LOGO_FILE, "| existe :", os.path.exists(LOGO_FILE))
    if not os.path.exists(LOGO_FILE):
        return None

    # 1) Avec Pillow (pip install pillow) : lit presque tous les formats + redimensionne
    try:
        from PIL import Image, ImageTk
        img = Image.open(LOGO_FILE).convert("RGBA").resize((200, 200))
        print("Logo chargé avec Pillow")
        return ImageTk.PhotoImage(img)
    except ImportError:
        pass
    except Exception as e:
        print("Erreur Pillow :", e)

    # 2) Sans Pillow : Tkinter seul (PNG / GIF uniquement)
    try:
        img = PhotoImage(file=LOGO_FILE)
        print("Taille image :", img.width(), "x", img.height())
        if img.width() > 200 or img.height() > 200:
            print("Image trop grande : redimensionne-la à 200x200 ou installe Pillow")
        return img
    except TclError as e:
        print("Erreur Tkinter :", e)
        return None


# ---------------------------- INTERFACE ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=40, bg="white")

canvas = Canvas(width=200, height=200, bg="white", highlightthickness=0)

logo_img = load_logo()  # garder la référence, sinon l'image disparaît
if logo_img:
    canvas.create_image(100, 100, image=logo_img)
else:
    canvas.create_arc(55, 10, 145, 110, start=0, extent=180,
                      style="arc", outline=RED, width=16)
    canvas.create_rectangle(40, 70, 160, 160, fill=RED, outline=RED)
    canvas.create_oval(88, 90, 112, 114, fill="white", outline="white")
    canvas.create_rectangle(96, 105, 104, 135, fill="white", outline="white")
    canvas.create_text(100, 185, text="MyPass", fill=RED,
                       font=("Arial", 20, "bold"))
canvas.grid(row=0, column=1)

Label(text="Website / App:", bg="white").grid(row=1, column=0, sticky="e")
Label(text="Email/Nom d'utilisateur:", bg="white").grid(row=2, column=0, sticky="e")
Label(text="Mot de passe:", bg="white").grid(row=3, column=0, sticky="e")

website_entry = Entry(width=35)
website_entry.grid(row=1, column=1, columnspan=2, sticky="ew")
website_entry.focus()

email_entry = Entry(width=35)
email_entry.grid(row=2, column=1, columnspan=2, sticky="ew")
email_entry.insert(0, DEFAULT_EMAIL)

password_entry = Entry(width=21)
password_entry.grid(row=3, column=1, sticky="ew")

Button(text="Générer un mot de passe", command=generate_password).grid(row=3, column=2)
Button(text="Add", width=36, command=save).grid(row=4, column=1, columnspan=2, sticky="ew")

window.mainloop()
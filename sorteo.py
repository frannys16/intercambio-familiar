import random
import tkinter as tk
from tkinter import messagebox

# Lista de participantes
personas = [
    "Frander", "Beberlyn", "Norma", "Carlos", "Dayana",
    "Ingrid", "Fabiola", "Anyeli", "Luis", "Emanuel", "Danira",
    "Ayleen", "Ady", "Diego", "Lino", "Daniel", "Mary",
    "Karla", "Wilson", "Raquel", "Lucy", "Rodrygo", "Henrry",
    "Ariany", "Carolina", "Chuy", "Iris", "Lupita"
]

# Excepciones (puedes personalizarlo)
excepciones = {
    # Familia Tio Calin
    "Dayana": ["Carlos", "Ingrid", "Fabiola", "Anyeli"],
    "Carlos": ["Dayana", "Ingrid", "Fabiola", "Anyeli"],
    "Ingrid": ["Carlos", "Dayana", "Fabiola", "Anyeli"],
    "Fabiola": ["Carlos", "Dayana", "Ingrid", "Anyeli"],
    "Anyeli": ["Carlos", "Dayana", "Fabiola", "Ingrid"],

    # Familia Tio Wicho 
    "Ayleen": ["Luis", "Emanuel", "Ady", "Danira"],
    "Danira": ["Luis", "Emanuel", "Ady", "Ayleen"],
    "Ady": ["Luis", "Emanuel", "Danira", "Ayleen"],
    "Emanuel": ["Luis", "Danira", "Ady", "Ayleen"],
    "Luis": ["Danira", "Emanuel", "Ady", "Ayleen"],

    # Familia Tio Lino
    "Lino": ["Diego", "Karla", "Daniel", "Mary"],
    "Diego": ["Lino", "Karla", "Daniel", "Mary"],
    "Karla": ["Lino", "Diego", "Daniel", "Mary"],
    "Daniel": ["Lino", "Karla", "Diego", "Mary"],
    "Mary": ["Lino", "Karla", "Daniel", "Diego"],

    # Familia Tio Henrry
    "Henrry": ["Ariany", "Chuy", "Carolina"],
    "Ariany": ["Henrry", "Chuy", "Carolina"],
    "Carolina": ["Chuy", "Henrry", "Ariany"],
    "Chuy": ["Carolina", "Henrry", "Ariany"],

    # Familia de Tia Raque
    "Wilson": ["Raquel", "Rodrygo", "Lucy"],
    "Raquel": ["Wilson", "Rodrygo", "Lucy"],
    "Rodrygo": ["Raquel", "Wilson", "Lucy"],
    "Lucy": ["Raquel", "Rodrygo", "Wilson"],

    # Familia de Frander
    "Norma": ["Frander", "Beberlyn"],
    "Frander": ["Norma", "Beberlyn"],
    "Beberlyn": ["Norma", "Frander"],

    # Familia de Tia Iris
    "Iris": ["Lupita"],
    "Lupita": ["Iris"],
}

# --- VALIDACIONES DE SEGURIDAD ---

# 1️⃣ Verificar duplicados en la lista
if len(personas) != len(set(personas)):
    duplicados = [p for p in personas if personas.count(p) > 1]
    raise ValueError(f"⚠️ Hay nombres duplicados en la lista: {set(duplicados)}")

# 2️⃣ Verificar que las excepciones contengan solo nombres válidos
for dador, lista in excepciones.items():
    if dador not in personas:
        raise ValueError(f"⚠️ '{dador}' en excepciones no está en la lista de personas.")
    for receptor in lista:
        if receptor not in personas:
            raise ValueError(f"⚠️ '{receptor}' no está en la lista de personas.")

# --- FUNCIÓN PRINCIPAL ---
def generar_intercambio(personas, excepciones):
    intentos = 0
    while True:
        intentos += 1
        receptores = personas[:]
        random.shuffle(receptores)
        pares = {}

        valido = True
        usados = set()

        for dador, receptor in zip(personas, receptores):
            # No puede darse a sí mismo ni a alguien de su excepción
            if receptor == dador or receptor in excepciones.get(dador, []):
                valido = False
                break
            # No puede repetirse receptor
            if receptor in usados:
                valido = False
                break
            usados.add(receptor)
            pares[dador] = receptor

        if valido:
            print(f"Sorteo generado en {intentos} intento(s).")
            return pares

# Generamos los emparejamientos una sola vez
resultado = generar_intercambio(personas, excepciones)

# --- INTERFAZ GRÁFICA ---

ventana = tk.Tk()
ventana.title("🎁 Intercambio Familiar 🎁")
ventana.geometry("400x300")
ventana.config(bg="#f0f0f0")

vistos = set()

def mostrar_resultado():
    nombre = entry_nombre.get().strip()

    if nombre not in personas:
        messagebox.showerror("Error", "Nombre no encontrado en la lista.")
        return

    if nombre in vistos:
        messagebox.showwarning("Atención", f"{nombre}, ya viste a quién te toca.")
        return

    receptor = resultado[nombre]
    vistos.add(nombre)
    messagebox.showinfo("Resultado 🎁", f"{nombre}, te toca regalarle a:\n\n🎉 {receptor} 🎉")

tk.Label(ventana, text="Introduce tu nombre:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=10)
entry_nombre = tk.Entry(ventana, font=("Arial", 12))
entry_nombre.pack(pady=5)

btn = tk.Button(
    ventana,
    text="Ver a quién te toca 🎁",
    command=mostrar_resultado,
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=20
)
btn.pack(pady=20)

ventana.mainloop()

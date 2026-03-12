''' APLICAÇÃO PARA FACILITAR O CÁLCULO DA METRAGEM, VALOR E QUANTIDADE DE CAIXAS DE PISOS NA LOJA ONDE EU TRABALHO
'''
from tkinter import PhotoImage

import customtkinter as ctk
from PIL.FontFile import WIDTH
from customtkinter import CTkLabel

ctk.set_appearance_mode("dark")

# CRIEI UMA FUNÇÃO PARA CADA BOTÃO PARA REALIZAR OS CÁLCULOS NECESSÁRIOS

def calcular_piso32():
    try:
        quantidade = float(ent_quantidade.get())
        if quantidade % 2 == 0:
            m2 = quantidade
            valor = m2 * 30
            caixas = m2 / 2
            lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")

        else:
            m2 = ((quantidade / 2 + 0.5) * 2)
            valor = m2 * 30
            caixas = m2 / 2
            lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_piso45():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 2.25 + 1) * 2.25
        valor = m2 * 26
        caixas = m2 / 2.25
        lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_piso56():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 2.2 + 1) * 2.2
        valor = m2 * 28
        caixas = m2 / 2.2
        lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_piso55():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 2.15 + 1) * 2.15
        valor = m2 * 30
        caixas = m2 / 2.15
        lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_porc61():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 1.87 + 1) * 1.87
        valor = m2 * 58
        caixas = m2 / 1.87
        lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_porc60():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 1.83 + 1) * 1.83
        valor = m2 * 70
        caixas = m2 / 1.83
        lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_rev31():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 2.08 + 1) * 2.08
        valor = m2 * 32
        caixas = m2 / 2.08
        lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_piso77():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 1.78 + 1) * 1.78
        valor = m2 * 60
        caixas = m2 / 1.78
        lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_rejunte():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 4 + 1)
        lbl_resultado.configure(text=f"Você irá precisar de {m2:.0f}kg de rejunte.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_argamassa():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 3 + 1)
        lbl_resultado.configure(text=f"Você irá precisar de {m2:.0f} sacos de argamassa.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def menu_callback(escolha):
    if escolha == "Calcular Rejunte":
        calcular_rejunte()
    elif escolha == "Calcular Argamassa":
        calcular_argamassa()

def fechar_programa():
    janela.destroy()

janela = ctk.CTk()
janela.title("CALCULADORA BANANINHA")
janela.geometry("740x680+233+34")
janela.configure(fg_color="#0A0A0A")
janela.iconbitmap("33_122670.ico")

frame = ctk.CTkFrame(janela, fg_color="#1A1A1A", corner_radius=15, border_width=2, border_color="#FEE900")
frame.pack(pady=30, padx=20, fill="both", expand=True, anchor="w")

img = PhotoImage(file="Banana(1).png")
CTkLabel(frame, image=img, text="").place(x=350, y=20)

btn_args = {"width": 200, "height": 35, "corner_radius": 8,
            "font": ("Roboto", 14, "bold"), "fg_color": "#FEE900",
            "hover_color": "#FEE900", "text_color": "#0A0A0A" }

materiais = ["Calcular Rejunte", "Calcular Argamassa"]
lista_materiais = ctk.CTkOptionMenu(frame, values=materiais, width=200, height=35, corner_radius=8,
                                    font=("Roboto", 14, "bold"), fg_color="#FEE900", text_color="#0A0A0A",
                                    dropdown_font=("Roboto", 14, "bold"), command=menu_callback)
lista_materiais.pack(pady=5, padx=20, anchor="w")

ctk.CTkLabel(frame, text="CALCULADORA BANANINHA", font=("Roboto", 20, "bold"), text_color="#FEE900").pack(pady=5, padx=20, anchor="w")

ctk.CTkLabel(frame, text="Quantos metros quadrados você vai revestir?", text_color="white").pack(pady=5, padx=20, anchor="w")
ent_quantidade = ctk.CTkEntry(frame, width=200, height=40, border_color="#FEE900", fg_color="#000000", justify="center")
ent_quantidade.pack(pady=5, padx=20, anchor="w")

ctk.CTkButton(frame, text="Revestimento 32x56 (R$30,00)", command=calcular_piso32, **btn_args).pack(pady=5, padx=20, anchor="w")
ctk.CTkButton(frame, text="Revestimento 31x55 RETIFICADO (R$32,00)", command=calcular_rev31, **btn_args).pack(pady=5, padx=20, anchor="w")
ctk.CTkButton(frame, text="Piso 45x45 (R$26)", command=calcular_piso45, **btn_args).pack(pady=5, padx=20,anchor="w")
ctk.CTkButton(frame, text="Piso 56x56 (R$28)", command=calcular_piso56, **btn_args).pack(pady=5, padx=20, anchor="w")
ctk.CTkButton(frame, text="Piso 55x55 RETIFICADO (R$30,00)", command=calcular_piso55, **btn_args).pack(pady=5, padx=20, anchor="w")
ctk.CTkButton(frame, text="Piso 77x77 (R$60,00)", command=calcular_piso77, **btn_args).pack(pady=5, padx=20, anchor="w")
ctk.CTkButton(frame, text="Porcelanato 61x61 ACETINADO (R$58,00)", command=calcular_porc61, **btn_args).pack(pady=5, padx=20, anchor="w")
ctk.CTkButton(frame, text="Porcelanato 61x61 POLIDO (R$70,00)", command=calcular_porc60, **btn_args).pack(pady=5, padx=20, anchor="w")



lbl_resultado = ctk.CTkLabel(frame, text="", font=("Roboto", 16, "bold"))
lbl_resultado.pack(pady=10, padx=20, anchor="w")


janela.mainloop()
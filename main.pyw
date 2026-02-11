import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def calcular_piso32():
    try:
        quantidade = float(ent_quantidade.get())
        if quantidade % 2 == 0:
            m2 = quantidade
            valor = m2 * 28
            caixas = m2 / 2
            lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")

        else:
            m2 = ((quantidade / 2 + 0.5) * 2)
            valor = m2 * 28
            caixas = m2 / 2
            lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_piso45():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 2.25 + 1) * 2.25
        valor = m2 * 24
        caixas = m2 / 2.25
        lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")

def calcular_piso56():
    try:
        quantidade = float(ent_quantidade.get())
        m2 = (quantidade // 2.2 + 1) * 2.2
        valor = m2 * 26
        caixas = m2 / 2.2
        lbl_resultado.configure(text=f"M²: {m2:.2f}m²\nTotal: R${valor:.2f}\nQuantidade de caixas: {caixas:.0f}.", text_color="white")
    except ValueError:
        lbl_resultado.configure(text="Erro: Digite um número válido", text_color="red")


janela = ctk.CTk()
janela.title("Calculadora de Pisos Pro")
janela.geometry("450x550")
janela.configure(fg_color="#0A0A0A")


frame = ctk.CTkFrame(janela, fg_color="#1A1A1A", corner_radius=15, border_width=2, border_color="#330000")
frame.pack(pady=30, padx=20, fill="both", expand=True)


ctk.CTkLabel(frame, text="CALCULADORA DE PISOS", font=("Roboto", 20, "bold"), text_color="#FF0000").pack(pady=20)

ctk.CTkLabel(frame, text="Quantos metros quadrados você vai revestir?", text_color="white").pack()
ent_quantidade = ctk.CTkEntry(frame, width=200, height=40, border_color="#FF0000", fg_color="#000000", justify="center")
ent_quantidade.pack(pady=10)


btn_args = {"width": 300, "height": 45, "corner_radius": 8, "font": ("Roboto", 14, "bold"), "fg_color": "#B20000", "hover_color": "#FF0000"}

ctk.CTkButton(frame, text="Revestimento 32x56 (R$28)", command=calcular_piso32, **btn_args).pack(pady=10)
ctk.CTkButton(frame, text="Piso 45x45 (R$24)", command=calcular_piso45, **btn_args).pack(pady=10)
ctk.CTkButton(frame, text="Piso 56x56 (R$26)", command=calcular_piso56, **btn_args).pack(pady=10)


lbl_resultado = ctk.CTkLabel(frame, text="", font=("Roboto", 16, "bold"))
lbl_resultado.pack(pady=30)

janela.mainloop()


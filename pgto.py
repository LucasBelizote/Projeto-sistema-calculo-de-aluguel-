import tkinter as tk
from tkinter import ttk, messagebox
import csv


def gerar_csv(valor_mensal):
    """Gera um arquivo CSV com as 12 parcelas mensais."""
    with open("orcamento_12_meses.csv", mode="w", newline="", encoding="utf-8") as file:
        escritor = csv.writer(file)
        escritor.writerow(["Mês", "Valor do Aluguel (R$)"])
        for mes in range(1, 13):
            escritor.writerow([mes, f"{valor_mensal:.2f}"])


def calcular_orcamento():
    tipo = combo_tipo.get()
    quartos = var_quartos.get()
    garagem = var_garagem.get()
    criancas = var_criancas.get()
    vagas_estudio = int(entry_vagas.get() or 0)

    
    valor_mensal = 0
    if tipo == "Apartamento":
        valor_mensal = 700
        if quartos == 2:
            valor_mensal += 200
        if garagem:
            valor_mensal += 300
        if not criancas:
            valor_mensal *= 0.95  
    elif tipo == "Casa":
        valor_mensal = 900
        if quartos == 2:
            valor_mensal += 250
        if garagem:
            valor_mensal += 300
    elif tipo == "Estúdio":
        valor_mensal = 1200
        if vagas_estudio >= 2:
            valor_mensal += 250
            if vagas_estudio > 2:
                valor_mensal += (vagas_estudio - 2) * 60

    contrato_total = 2000
    parcelas = 5
    parcela_contrato = contrato_total / parcelas

   
    resultado = (
        f"📋 ORÇAMENTO GERADO\n\n"
        f"Tipo de imóvel: {tipo}\n"
        f"Quartos: {quartos}\n"
        f"Valor mensal do aluguel: R$ {valor_mensal:.2f}\n"
        f"Valor total do contrato: R$ {contrato_total:.2f}\n"
        f"Parcelado em até {parcelas}x de R$ {parcela_contrato:.2f}\n"
    )

    
    texto_resultado.config(state="normal")
    texto_resultado.delete(1.0, tk.END)
    texto_resultado.insert(tk.END, resultado)
    texto_resultado.config(state="disabled")

    
    gerar_csv(valor_mensal)
    messagebox.showinfo("Arquivo Gerado", "💾 Arquivo 'orcamento_12_meses.csv' criado com sucesso!")


janela = tk.Tk()
janela.title("🏠 Sistema de Orçamentos - Imobiliária R.M")
janela.geometry("480x650")
janela.resizable(False, False)
janela.configure(bg="#f8f8f8")


estilo = ttk.Style()
estilo.configure("TLabel", font=("Arial", 11))
estilo.configure("TButton", font=("Arial", 11, "bold"))


titulo = ttk.Label(janela, text="🏠 Imobiliária R.M - Geração de Orçamento", font=("Arial", 14, "bold"))
titulo.pack(pady=10)


ttk.Label(janela, text="Tipo de imóvel:").pack(pady=5)
combo_tipo = ttk.Combobox(janela, values=["Apartamento", "Casa", "Estúdio"], state="readonly")
combo_tipo.current(0)
combo_tipo.pack()


ttk.Label(janela, text="Quantidade de quartos:").pack(pady=5)
var_quartos = tk.IntVar(value=1)
frame_quartos = ttk.Frame(janela)
frame_quartos.pack()
ttk.Radiobutton(frame_quartos, text="1 Quarto", variable=var_quartos, value=1).pack(side="left", padx=5)
ttk.Radiobutton(frame_quartos, text="2 Quartos", variable=var_quartos, value=2).pack(side="left", padx=5)


var_garagem = tk.BooleanVar(value=False)
ttk.Checkbutton(janela, text="Incluir vaga de garagem", variable=var_garagem).pack(pady=5)


ttk.Label(janela, text="Número de vagas (apenas para Estúdio):").pack(pady=5)
entry_vagas = ttk.Entry(janela)
entry_vagas.insert(0, "0")
entry_vagas.pack()


var_criancas = tk.BooleanVar(value=True)
ttk.Checkbutton(janela, text="Possui crianças?", variable=var_criancas).pack(pady=5)


ttk.Button(janela, text="Gerar Orçamento", command=calcular_orcamento).pack(pady=15)


ttk.Label(janela, text="Resultado do orçamento:").pack(pady=5)
texto_resultado = tk.Text(janela, height=10, width=55, state="disabled", bg="#f0f0f0", font=("Courier New", 10))
texto_resultado.pack(padx=10, pady=5)


ttk.Label(
    janela,
    text="Desenvolvido para Imobiliária R.M\nAutomação de Orçamentos 2025",
    font=("Arial", 9, "italic")
).pack(side="bottom", pady=10)


janela.mainloop()

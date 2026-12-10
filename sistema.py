import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Controle Financeiro - Uber e 99")
janela.geometry("500x800")
janela.configure(bg="#18212F")

def calcular():
    try:
        uber = float(campo_uber.get().replace(",", "."))
        app99 = float(campo_99.get().replace(",", "."))
        km = float(campo_km.get().replace(",", "."))
        consumo = float(campo_consumo.get().replace(",", "."))
        gasolina = float(campo_gasolina.get().replace(",", "."))
        horas = float(campo_horas.get().replace(",", "."))
        if consumo <= 0 or horas <= 0 or min(uber, app99, km, gasolina) < 0:
            raise ValueError


        ganhos = uber + app99
        aluguel = 880 / 6
        gasto = (km / consumo) * gasolina
        lucro = ganhos - gasto - aluguel

        ganho_por_km = ganhos / km if km > 0 else 0
        custo_por_km = (gasto + aluguel) / km if km > 0 else 0
        lucro_por_km = lucro / km if km > 0 else 0
        ganho_por_hora = ganhos / horas if horas > 0 else 0
        lucro_por_hora = lucro / horas if horas > 0 else 0
 
        resultado.config(
            text=f"Ganhos: R$ {ganhos:.2f}\n"
                 f"Gasolina: R$ {gasto:.2f}\n"
                 f"Aluguel: R$ {aluguel:.2f}\n"
                 f"Lucro: R$ {lucro:.2f}\n\n"
                 f"Ganho por km: R$ {ganho_por_km:.2f}\n"
                 f"Custo por km: R$ {custo_por_km:.2f}\n"
                 f"Lucro por km: R$ {lucro_por_km:.2f}\n\n"
                 f"Ganho por hora: R$ {ganho_por_hora:.2f}\n"
                 f"Lucro por hora: R$ {lucro_por_hora:.2f}",
            fg="#22C55E" if lucro >= 0 else "#EF4444"
        )


    except ValueError:
        messagebox.showerror("Erro", "Digite valores validos!")

def criar_campo(texto):
    tk.Label(
        janela,
        text=texto,
        bg="#18212F",
        fg="white",
        font=("Arial", 12)
    ).pack(pady=4)

    campo = tk.Entry(janela, font=("Arial", 14))
    campo.pack()
    return campo

tk.Label(
    janela,
    text="Controle Financeiro",
    font=("Arial", 22, "bold"),
    bg="#18212F",
    fg="white"
).pack(pady=15)

campo_uber = criar_campo("Ganhos Uber (R$)")
campo_99 = criar_campo("Ganhos 99 (R$)")
campo_km = criar_campo("Quilometros rodados")
campo_consumo = criar_campo("Consumo do carro (km/L)")
campo_gasolina = criar_campo("Preco da gasolina (R$)")
campo_horas = criar_campo("Horas trabalhadas")
campo_gasolina.insert(0, "5.70")

tk.Button(
    janela,
    text="CALCULAR LUCRO",
    command=calcular,
    bg="#22C55E",
    fg="white",
    font=("Arial", 14, "bold")
).pack(pady=15)

resultado = tk.Label(
    janela,
    text="",
    bg="#18212F",
    fg="white",
    font=("Arial", 14, "bold")
)

resultado.pack()

janela.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox

# --- Configuração da janela principal ---
janela = tk.Tk()
janela.title("Fazedor de Médias com Peso")
janela.geometry("600x600")
janela.resizable(False, False)

disciplinas = [
    "Matemática", "Português", "Biologia", "Química", "Geografia",
    "História", "Sociologia", "Redes de computadores", "Carreira", "Logica"
]

avaliacoes_obrigatorias = [
    "Atividade Formativa",
    "Prova Bimestral",
    "Prova Paulista"
]

avaliacoes = []


# --- Funções principais ---

def adicionar_avaliacao():
    nome = entry_nome.get().strip().title()
    try:
        nota = float(entry_nota.get())
        peso = float(entry_peso.get())
    except ValueError:
        messagebox.showerror("Erro", "Digite valores numéricos válidos para nota e peso.")
        return

    if not nome:
        messagebox.showwarning("Aviso", "Digite o nome da avaliação.")
        return

    if nota < 0 or nota > 10:
        messagebox.showwarning("Aviso", "A nota deve estar entre 0 e 10.")
        return

    if peso <= 0 or peso > 100:
        messagebox.showwarning("Aviso", "O peso deve estar entre 1% e 100%.")
        return

    soma_pesos = sum(av[2] for av in avaliacoes)
    if soma_pesos + peso > 100:
        messagebox.showwarning("Aviso", f"A soma dos pesos não pode ultrapassar 100% (atual: {soma_pesos}%).")
        return

    avaliacoes.append((nome, nota, peso))
    lista_avaliacoes.insert("", "end", values=(nome, nota, peso))
    entry_nome.delete(0, tk.END)
    entry_nota.delete(0, tk.END)
    entry_peso.delete(0, tk.END)


def calcular_media():
    if not combo_disciplina.get():
        messagebox.showwarning("Aviso", "Selecione uma disciplina antes de calcular.")
        return

    soma_pesos = sum(av[2] for av in avaliacoes)
    if soma_pesos != 100:
        messagebox.showerror("Erro", f"A soma dos pesos deve ser 100%! (atual: {soma_pesos}%)")
        return

    media = sum(av[1] * av[2] for av in avaliacoes) / 100
    resultado = f"Média final em {combo_disciplina.get()}: {media:.2f}"

    if media < 5:
        resultado += "\n💀 Resultado: Retido."
    elif media < 6:
        resultado += "\n📘 Resultado: Recuperação S2."
    else:
        resultado += "\n🏆 Resultado: Aprovado!"

    messagebox.showinfo("Resultado", resultado)


def limpar_tudo():
    avaliacoes.clear()
    for item in lista_avaliacoes.get_children():
        lista_avaliacoes.delete(item)
    entry_nome.delete(0, tk.END)
    entry_nota.delete(0, tk.END)
    entry_peso.delete(0, tk.END)
    combo_disciplina.set("")


# --- Interface visual ---

# Título
tk.Label(janela, text="📘 Fazedor de Médias com Peso", font=("Arial", 16, "bold")).pack(pady=10)

# Escolha de disciplina
tk.Label(janela, text="Selecione a disciplina:", font=("Arial", 12)).pack()
combo_disciplina = ttk.Combobox(janela, values=disciplinas, font=("Arial", 11), state="readonly", width=40)
combo_disciplina.pack(pady=5)

# Campos de entrada
frame_inputs = tk.Frame(janela)
frame_inputs.pack(pady=10)

tk.Label(frame_inputs, text="Nome da Avaliação:", font=("Arial", 10)).grid(row=0, column=0, padx=5)
entry_nome = tk.Entry(frame_inputs, width=20)
entry_nome.grid(row=0, column=1, padx=5)

tk.Label(frame_inputs, text="Nota:", font=("Arial", 10)).grid(row=0, column=2, padx=5)
entry_nota = tk.Entry(frame_inputs, width=10)
entry_nota.grid(row=0, column=3, padx=5)

tk.Label(frame_inputs, text="Peso (%)", font=("Arial", 10)).grid(row=0, column=4, padx=5)
entry_peso = tk.Entry(frame_inputs, width=10)
entry_peso.grid(row=0, column=5, padx=5)

# Botão adicionar
tk.Button(janela, text="Adicionar Avaliação", command=adicionar_avaliacao, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"), width=25).pack(pady=5)

# Lista de avaliações
lista_avaliacoes = ttk.Treeview(janela, columns=("Avaliação", "Nota", "Peso"), show="headings", height=8)
lista_avaliacoes.heading("Avaliação", text="Avaliação")
lista_avaliacoes.heading("Nota", text="Nota")
lista_avaliacoes.heading("Peso", text="Peso (%)")
lista_avaliacoes.pack(pady=10)

# Botões finais
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=15)

tk.Button(frame_botoes, text="Calcular Média", command=calcular_media, bg="#2196F3", fg="white", font=("Arial", 11, "bold"), width=18).grid(row=0, column=0, padx=10)
tk.Button(frame_botoes, text="Limpar Tudo", command=limpar_tudo, bg="#f44336", fg="white", font=("Arial", 11, "bold"), width=18).grid(row=0, column=1, padx=10)

# Rodapé
tk.Label(janela, text="🧮 Desenvolvido no projeto #Projet! (4)", font=("Arial", 9, "italic")).pack(side="bottom", pady=10)

janela.mainloop()

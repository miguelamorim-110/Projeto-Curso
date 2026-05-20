import tkinter as tk
from tkinter import messagebox
import json
import os

DATA_FILE = "dados_escola.json"

# ================== DADOS ==================

def carregar_dados():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"professores": {}, "turmas": []}

def salvar_dados():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

dados = carregar_dados()

# ================== FUNÇÕES ==================

def cadastrar_professor():
    nome = entrada_nome.get()
    materia = entrada_materia.get()

    if not nome or not materia:
        messagebox.showerror("Erro", "Preencha todos os campos")
        return

    if nome not in dados["professores"]:
        dados["professores"][nome] = []

    dados["professores"][nome].append(materia)
    salvar_dados()

    messagebox.showinfo("Sucesso", f"{nome} cadastrado!")
    entrada_nome.delete(0, tk.END)
    entrada_materia.delete(0, tk.END)

def cadastrar_turma():
    nome = entrada_turma.get()

    if not nome:
        messagebox.showerror("Erro", "Digite o nome da turma")
        return

    if nome not in dados["turmas"]:
        dados["turmas"].append(nome)
        salvar_dados()
        messagebox.showinfo("Sucesso", f"Turma {nome} cadastrada!")
        entrada_turma.delete(0, tk.END)
    else:
        messagebox.showwarning("Aviso", "Turma já existe")

def mostrar_dados():
    texto.delete("1.0", tk.END)

    texto.insert(tk.END, "PROFESSORES:\n")
    for prof, materias in dados["professores"].items():
        texto.insert(tk.END, f"{prof}: {', '.join(materias)}\n")

    texto.insert(tk.END, "\nTURMAS:\n")
    for turma in dados["turmas"]:
        texto.insert(tk.END, f"{turma}\n")

# ================== JANELA ==================

janela = tk.Tk()
janela.title("Sistema Escolar")
janela.geometry("400x500")

# ================== UI ==================

tk.Label(janela, text="Cadastro de Professor").pack()

entrada_nome = tk.Entry(janela)
entrada_nome.pack()
entrada_nome.insert(0, "Nome")

entrada_materia = tk.Entry(janela)
entrada_materia.pack()
entrada_materia.insert(0, "Matéria")

tk.Button(janela, text="Cadastrar Professor", command=cadastrar_professor).pack(pady=5)

# ---- Turmas ----

tk.Label(janela, text="Cadastro de Turma").pack(pady=10)

entrada_turma = tk.Entry(janela)
entrada_turma.pack()
entrada_turma.insert(0, "Nome da Turma")

tk.Button(janela, text="Cadastrar Turma", command=cadastrar_turma).pack(pady=5)

# ---- Exibição ----

tk.Button(janela, text="Mostrar Dados", command=mostrar_dados).pack(pady=10)

texto = tk.Text(janela, height=15)
texto.pack()

# ================== LOOP ==================

janela.mainloop()
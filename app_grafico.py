import tkinter as tk
from tkinter import messagebox
import os
import matplotlib.pyplot as plt
import customtkinter as ctk

# Configurando o visual do sistema (Modo Escuro)
ctk.set_appearance_mode("Dark")  # Opções: "Dark", "Light", "System"
ctk.set_default_color_theme("blue")  # Opções: "blue", "green", "dark-blue"

janela = ctk.CTk()
janela.title("Meu Controle Financeiro Pro")
janela.geometry("450x600")

# --- FUNÇÃO 1: SALVAR GASTO ---
def salvar_gasto():
    descricao = entrada_desc.get()
    valor = entrada_valor.get()
    categoria = entrada_cat.get().strip().capitalize()
    
    if descricao and valor and categoria:
        try:
            valor_formatado = valor.replace(",", ".")
            float(valor_formatado)
        except ValueError:
            messagebox.showerror("Erro de Digitação", "Por favor, digite um número válido no campo Valor!\nExemplo: 25.50")
            return
            
        linha_gasto = f"{descricao};{valor_formatado};{categoria}\n"
        
        with open("historico_financeiro.txt", "a", encoding="utf-8") as arquivo:
            arquivo.write(linha_gasto)
        
        messagebox.showinfo("Sucesso", f"Gasto com '{descricao}' salvo com sucesso!")
        
        entrada_desc.delete(0, tk.END)
        entrada_valor.delete(0, tk.END)
        entrada_cat.delete(0, tk.END)
        
        calcular_total()
    else:
        messagebox.showwarning("Aviso", "Por favor, preencha todos os campos!")

# --- FUNÇÃO 2: CALCULAR TOTAL (CORRIGIDA) ---
def calcular_total():
    if not os.path.exists("historico_financeiro.txt"):
        lbl_total.configure(text="Total Gasto: R$ 0.00")
        return

    total = 0.0
    with open("historico_financeiro.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            if linha.strip():
                partes = linha.split(";")
                if len(partes) >= 2:
                    try:
                        total += float(partes[1])  # Corrigido: acessando o índice do valor
                    except ValueError:
                        continue  # Ignora linhas mal formatadas para evitar travamentos
                
    lbl_total.configure(text=f"Total Gasto: R$ {total:.2f}")

# --- FUNÇÃO 3: LIMPAR HISTÓRICO ---
def limpar_historico():
    confirmar = messagebox.askyesno("Confirmar Limpeza", "Você tem certeza que deseja apagar TODO o seu histórico de gastos?")
    if confirmar:
        if os.path.exists("historico_financeiro.txt"):
            os.remove("historico_financeiro.txt")
        calcular_total()
        messagebox.showinfo("Limpo", "Todo o histórico de gastos foi apagado com sucesso!")

# --- FUNÇÃO 4: EXIBIR GRÁFICO ---
def exibir_grafico():
    if not os.path.exists("historico_financeiro.txt") or os.path.getsize("historico_financeiro.txt") == 0:
        messagebox.showwarning("Sem Dados", "Não há gastos registrados para gerar o gráfico!")
        return

    categorias_dados = {}

    with open("historico_financeiro.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            if linha.strip():
                partes = linha.split(";")
                if len(partes) >= 3:
                    try:
                        valor = float(partes[1])
                        categoria = partes[2].strip()
                        
                        if categoria in categorias_dados:
                            categorias_dados[categoria] += valor
                        else:
                            categorias_dados[categoria] = valor
                    except ValueError:
                        continue

    nomes_categorias = list(categorias_dados.keys())
    valores_categorias = list(categorias_dados.values())

    plt.figure(figsize=(6, 6))
    plt.pie(valores_categorias, labels=nomes_categorias, autopct='%1.1f%%', startangle=140, colors=['#ff9999','#6bcae2','#b3de69','#fdb462','#ccebc5'])
    plt.title("Distribuição de Gastos por Categoria")
    plt.show()


# --- LAYOUT DA TELA (COMPONENTES MODERNOS) ---

lbl_desc = ctk.CTkLabel(janela, text="Descrição do Gasto:", font=("Arial", 12, "bold"))
lbl_desc.pack(pady=5)
entrada_desc = ctk.CTkEntry(janela, placeholder_text="Ex: Mercado", width=250)
entrada_desc.pack(pady=5)

lbl_valor = ctk.CTkLabel(janela, text="Valor (R$):", font=("Arial", 12, "bold"))
lbl_valor.pack(pady=5)
entrada_valor = ctk.CTkEntry(janela, placeholder_text="Ex: 50.00", width=250)
entrada_valor.pack(pady=5)

lbl_cat = ctk.CTkLabel(janela, text="Categoria:", font=("Arial", 12, "bold"))
lbl_cat.pack(pady=5)
entrada_cat = ctk.CTkEntry(janela, placeholder_text="Ex: Alimentação", width=250)
entrada_cat.pack(pady=5)

# Botão Salvar Estilizado
botao_salvar = ctk.CTkButton(janela, text="Salvar Transação", command=salvar_gasto, fg_color="#2ecc71", hover_color="#27ae60", text_color="white", font=("Arial", 12, "bold"))
botao_salvar.pack(pady=20)

# Linha divisória
divisor = ctk.CTkFrame(janela, height=2, width=400, fg_color="gray")
divisor.pack(pady=15)

frame_botoes = ctk.CTkFrame(janela, fg_color="transparent")
frame_botoes.pack(pady=5)

# Botões Inferiores Alinhados e Arredondados
botao_atualizar = ctk.CTkButton(frame_botoes, text="Calcular Total", command=calcular_total, fg_color="#3498db", hover_color="#2980b9", width=110, font=("Arial", 11, "bold"))
botao_atualizar.pack(side="left", padx=5)

botao_grafico = ctk.CTkButton(frame_botoes, text="Ver Gráfico", command=exibir_grafico, fg_color="#9b59b6", hover_color="#8e44ad", width=110, font=("Arial", 11, "bold"))
botao_grafico.pack(side="left", padx=5)

botao_limpar = ctk.CTkButton(frame_botoes, text="Limpar", command=limpar_historico, fg_color="#e74c3c", hover_color="#c0392b", width=110, font=("Arial", 11, "bold"))
botao_limpar.pack(side="left", padx=5)

lbl_total = ctk.CTkLabel(janela, text="Total Gasto: R$ 0.00", font=("Arial", 16, "bold"), text_color="#e74c3c")
lbl_total.pack(pady=20)

# Inicializa o cálculo ao abrir o app
calcular_total()

janela.mainloop()

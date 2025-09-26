import tkinter as tk
from tkinter import messagebox

# Funções principais do jogo
def criar_tabuleiro():
    return [["" for _ in range(3)] for _ in range(3)]

def verificar_vitoria(simbolo):
    for i in range(3):
        if botoes[i][0]["text"] == botoes[i][1]["text"] == botoes[i][2]["text"] == "o":
            return True
        if botoes[0][i]["text"] == botoes[1][i]["text"] == botoes[2][i]["text"] == "x":
            return True
    if botoes[0][0]["text"] == botoes[1][1]["text"] == botoes[2][2]["text"] == "o":
        return True
    if botoes[0][2]["text"] == botoes[1][1]["text"] == botoes[2][0]["text"] == "x":
        return True
    return False

def verificar_empate():
    for linha in botoes:
        for botao in linha:
            if botao["text"] == "":
                return False
    return True

def clique(i, j):
    global jogador_atual
    if botoes[i][j]["text"] == "":
        botoes[i][j]["text"] = jogador_atual
        if verificar_vitoria(jogador_atual):
            messagebox.showinfo("Fim de Jogo", f"Jogador {jogador_atual} venceu!")
            desabilitar_botoes()
        elif verificar_empate():
            messagebox.showinfo("Fim de Jogo", "Deu velha! Empate!,venceu")
        else:
            jogador_atual = "O" if jogador_atual == "X" else "X"

def desabilitar_botoes():
    for linha in botoes:
        for botao in linha:
            botao.config(state="disabled")

def reiniciar_tabuleiro():
    global jogador_atual
    jogador_atual = "X"
    for linha in botoes:
        for botao in linha:
            botao.config(text="", state="normal")

# Interface gráfica
janela = tk.Tk()
janela.title("Jogo da Velha")

jogador_atual = "X"
botoes = []

for i in range(3):
    linha = []
    for j in range(3):
        botao = tk.Button(janela, text="", width=10, height=4, font=("Arial", 24),
                          command=lambda i=i, j=j: clique(i, j))
        botao.grid(row=i, column=j)
        linha.append(botao)
    botoes.append(linha)

# Botão de reiniciar
btn_reiniciar = tk.Button(janela, text="Reiniciar Partida", font=("Arial", 14), command=reiniciar_tabuleiro)
btn_reiniciar.grid(row=3, column=0, columnspan=3, pady=10)

# Inicia a janela
janela.mainloop()




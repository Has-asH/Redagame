# game.py
from PyQt5 import uic, QtWidgets
from PyQt5.QtWidgets import QMainWindow
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor
import json, random
import winsound
import ranking   # tela de ranking
import database  # salva pontuação final no ranking

def carregar_redacoes():
    with open("redacoes.json", "r", encoding="utf-8") as f:
        return json.load(f)

class Game(QMainWindow):
    def __init__(self, usuario):
        super().__init__()
        uic.loadUi("jogo.ui", self)
        self.setWindowTitle(f"Bem-vindo, {usuario}")
        self.usuario = usuario

        # Estilo visual
        self.setStyleSheet("""
            QMainWindow {
                background-color: #003366;
                color: white;
            }
            QListWidget {
                background-color: #ffffff;
                color: #000000;
                font-size: 12pt;
                font-weight: bold;
                border: 2px solid white;
                border-radius: 4px;
            }
            QPushButton {
                background-color: #0055aa;
                color: white;
                border-radius: 5px;
                padding: 6px;
            }
            QPushButton:hover {
                background-color: #0077cc;
            }
        """)

        # abre já maximizada (responsivo)
        self.showMaximized()

        # Estado do jogo
        self.redacoes = carregar_redacoes()
        self.indice_atual = 0
        self.frases_certas = []
        self.erros_atual = 0                 # erros acumulados na redação corrente
        self.pontos_por_redacao = []         # guarda a pontuação de cada redação (0–100)
        self.finalizado = False              # quando todas as redações forem concluídas

        # Conecta botões
        self.verificar.clicked.connect(self.on_verificar_click)
        self.proximo.clicked.connect(self.proxima_redacao)
        self.proximo.setEnabled(False)

        # Primeira redação
        self.mostrar_redacao()

    def mostrar_redacao(self):
        self.listaFrases.clear()
        frases = self.redacoes[self.indice_atual]["frases"]
        
        # Insere uma linha em branco na posição 1 para separar o título
        frases_formatadas = frases[:]
        if frases_formatadas:
            frases_formatadas.insert(1, "")

        self.frases_certas = frases_formatadas[:]  # ordem correta
        
        # Fixa título (0) e linha em branco (1), embaralha o resto
        if len(frases_formatadas) > 2:
            frases_embaralhadas = frases_formatadas[:2] + random.sample(frases_formatadas[2:], len(frases_formatadas)-2)
        else:
            frases_embaralhadas = frases_formatadas[:]

        for i, texto in enumerate(frases_embaralhadas):
            item = QtWidgets.QListWidgetItem(texto)
            if i <= 1: # Fixa os dois primeiros itens (Título e espaço)
                item.setFlags(item.flags() & ~Qt.ItemIsDragEnabled & ~Qt.ItemIsSelectable)
            self.listaFrases.addItem(item)

        # reset do estado da redação corrente
        self.erros_atual = 0
        self.proximo.setEnabled(False)

    def on_verificar_click(self):
        # Se todas as redações já foram concluídas, o botão "Verificar" finaliza e revela o ranking
        if self.finalizado:
            self.finalizar_jogo()
            return

        # Caso contrário, verifica a ordem da redação atual
        self.verificar_ordem()

    def verificar_ordem(self):
        # Remove a seleção para evitar que a linha selecionada fique cinza/azul sobre a cor da seção
        self.listaFrases.clearSelection()

        frases_usuario = [self.listaFrases.item(i).text() for i in range(self.listaFrases.count())]
        if frases_usuario == self.frases_certas:
            winsound.PlaySound("acerto.wav", winsound.SND_ASYNC)
            # calculo da pontuação desta redação: 100 - 10 por erro, mínimo 0
            pontos = max(0, 100 - self.erros_atual * 10)
            self.pontos_por_redacao.append(pontos)

            # --- Lógica de Cores (Introdução, Desenvolvimento, Conclusão) ---
            dados = self.redacoes[self.indice_atual]
            secoes = dados.get("secoes", {})
            
            for i in range(self.listaFrases.count()):
                item = self.listaFrases.item(i)
                
                # Ajuste (+1) nos índices pois inserimos uma linha em branco na posição 1
                # Introdução (Vermelho Claro)
                if "introducao" in secoes and (secoes["introducao"][0] + 1) <= i <= (secoes["introducao"][1] + 1):
                    item.setBackground(QColor("#ffcccc")) 
                    item.setForeground(QColor("black"))
                
                # Desenvolvimento (Amarelo Claro)
                elif "desenvolvimento" in secoes and (secoes["desenvolvimento"][0] + 1) <= i <= (secoes["desenvolvimento"][1] + 1):
                    item.setBackground(QColor("#ffffcc")) 
                    item.setForeground(QColor("black"))

                # Conclusão (Verde Claro)
                elif "conclusao" in secoes and (secoes["conclusao"][0] + 1) <= i <= (secoes["conclusao"][1] + 1):
                    item.setBackground(QColor("#ccffcc")) 
                    item.setForeground(QColor("black"))
            # ----------------------------------------------------------------

            msg = QtWidgets.QMessageBox(self)
            msg.setIcon(QtWidgets.QMessageBox.Information)
            msg.setWindowTitle("Parabéns!")
            msg.setText("Você organizou corretamente!")
            msg.setStyleSheet("QLabel { color: black; }")  # texto preto
            msg.exec_()

            # habilita seguir para a próxima redação
            self.proximo.setEnabled(True)

        else:
            winsound.PlaySound("erro.wav", winsound.SND_ASYNC)
            # registra um erro e NÃO mostra pontuação agora
            self.erros_atual += 1
            msg = QtWidgets.QMessageBox(self)
            msg.setIcon(QtWidgets.QMessageBox.Warning)
            msg.setWindowTitle("Tente novamente")
            msg.setText("A ordem está incorreta. Ajuste e clique Verificar")
            msg.setStyleSheet("QLabel { color: black; }")  # texto preto
            msg.exec_()

    def proxima_redacao(self):
        self.indice_atual += 1
        if self.indice_atual >= len(self.redacoes):
            # todas as redações concluídas
            self.finalizado = True
            self.proximo.setEnabled(False)

            # muda o rótulo do botão verificar para deixar claro ao usuário
            self.verificar.setText("Finalizar")

            msg = QtWidgets.QMessageBox(self)
            msg.setIcon(QtWidgets.QMessageBox.Information)
            msg.setWindowTitle("Fim")
            msg.setText("Você concluiu todas as redações! Clique em 'Finalizar' para ver seu resultado.")
            msg.setStyleSheet("QLabel { color: black; }")  # texto preto
            msg.exec_()
        else:
            self.mostrar_redacao()

    def finalizar_jogo(self):
        # soma das pontuações individuais
        total = sum(self.pontos_por_redacao)

        # salva no ranking
        try:
            database.salvar_pontuacao(self.usuario, total)
        except Exception as e:
            msg = QtWidgets.QMessageBox(self)
            msg.setIcon(QtWidgets.QMessageBox.Critical)
            msg.setWindowTitle("Erro")
            msg.setText(f"Falha ao salvar pontuação:\n{e}")
            msg.setStyleSheet("QLabel { color: black; }")
            msg.exec_()
            return

        # informa ao usuário e abre a tela de ranking
        msg = QtWidgets.QMessageBox(self)
        msg.setIcon(QtWidgets.QMessageBox.Information)
        msg.setWindowTitle("Resultado")
        msg.setText(f"Sua pontuação final: {total} pontos")
        msg.setStyleSheet("QLabel { color: black; }")
        msg.exec_()

        # abre ranking ANTES de fechar o jogo
        self.ranking = ranking.RankingWindow()
        self.ranking.show()

        # fecha a janela do jogo
        self.close()

# ranking.py
from PyQt5 import uic, QtWidgets
from PyQt5.QtWidgets import QMainWindow
import database

class RankingWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ranking.ui", self)

        # abre já maximizada (responsivo)
        self.showMaximized()

        # Estilo para botões menores
        style_btn = """
            QPushButton {
                font-family: "Arial Black";
                font-size: 12pt;
                background-color: white;
                color: black;
                border: 1px solid black;
                border-radius: 5px;
                padding: 5px;
            }
        """

        # carrega ranking inicial
        self.carregar_ranking()

        # conecta botões
        self.atualizar.clicked.connect(self.atualizar_ranking)
        self.atualizar.setStyleSheet(style_btn)

        # tenta localizar o botão 'zerar' no .ui (conexão segura)
        btn_zerar = self.findChild(QtWidgets.QPushButton, "zerar")
        if btn_zerar:
            btn_zerar.clicked.connect(self.zerar_ranking)
            btn_zerar.setStyleSheet(style_btn)

    def carregar_ranking(self):
        dados = database.ranking()
        texto = ""
        for nome, pontos in dados:
            texto += f"{nome} - {pontos} pontos\n"
        self.rankingText.setText(texto)

    def atualizar_ranking(self):
        self.carregar_ranking()
        msg = QtWidgets.QMessageBox(self)
        msg.setIcon(QtWidgets.QMessageBox.Information)
        msg.setWindowTitle("Ranking")
        msg.setText("Ranking atualizado!")
        msg.setStyleSheet("QLabel { color: white; }")  # texto branco
        msg.exec_()

    def zerar_ranking(self):
        database.limpar_tudo()
        self.carregar_ranking()
        msg = QtWidgets.QMessageBox(self)
        msg.setIcon(QtWidgets.QMessageBox.Information)
        msg.setWindowTitle("Ranking")
        msg.setText("Ranking zerado com sucesso!")
        msg.setStyleSheet("QLabel { color: white; }")  # texto branco
        msg.exec_()

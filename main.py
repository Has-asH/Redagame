# main.py
import sys
from PyQt5 import QtWidgets
import database
from login import Login  # importa a classe Login do arquivo login.py

if __name__ == "__main__":
    # garante que a tabela de ranking exista
    database.criar_tabelas()

    app = QtWidgets.QApplication(sys.argv)

    # cria e mostra a janela de login
    janela = Login()
    janela.showMaximized()   # abre já maximizada para se adaptar à tela

    sys.exit(app.exec_())



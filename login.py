# login.py
from PyQt5 import uic, QtWidgets
from PyQt5.QtWidgets import QMainWindow
import database
import game  # módulo do jogo

class Login(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("login.ui", self)

        # garante que as tabelas existam
        database.criar_tabelas()

        # Define a cor de fundo igual às outras telas (#003366) e texto branco
        self.setStyleSheet("""
            QMainWindow {
                background-color: #003366;
                color: white;
            }
            QLabel {
                color: white;
            }
        """)

        # abre já maximizada (responsivo)
        self.showMaximized()

        # conecta botões
        self.entrar.clicked.connect(self.login)
        self.cadastrar.clicked.connect(self.cadastro)

        # Aciona o login ao pressionar Enter nos campos de texto
        self.lineEdit_usuario.returnPressed.connect(self.login)
        self.lineEdit_senha.returnPressed.connect(self.login)

    def login(self):
        usuario = self.lineEdit_usuario.text().strip()
        senha = self.lineEdit_senha.text().strip()

        if not usuario or not senha:
            msg = QtWidgets.QMessageBox(self)
            msg.setIcon(QtWidgets.QMessageBox.Warning)
            msg.setWindowTitle("Erro")
            msg.setText("Preencha usuário e senha!")
            msg.setStyleSheet("QLabel { color: black; }")
            msg.exec_()
            return

        if database.autenticar(usuario, senha):
            # mensagem de login com texto preto
            msg = QtWidgets.QMessageBox(self)
            msg.setIcon(QtWidgets.QMessageBox.Information)
            msg.setWindowTitle("Login")
            msg.setText(f"Bem-vindo(a), {usuario}!")
            msg.setStyleSheet("QLabel { color: black; }")  # força texto preto
            msg.exec_()

            # fecha login e abre jogo
            self.close()
            self.jogo = game.Game(usuario)
            self.jogo.show()
        else:
            msg = QtWidgets.QMessageBox(self)
            msg.setIcon(QtWidgets.QMessageBox.Warning)
            msg.setWindowTitle("Erro")
            msg.setText("Usuário ou senha inválidos")
            msg.setStyleSheet("QLabel { color: black; }")
            msg.exec_()

    def cadastro(self):
        usuario = self.lineEdit_usuario.text().strip()
        senha = self.lineEdit_senha.text().strip()

        if not usuario or not senha:
            msg = QtWidgets.QMessageBox(self)
            msg.setIcon(QtWidgets.QMessageBox.Warning)
            msg.setWindowTitle("Erro")
            msg.setText("Preencha todos os campos!")
            msg.setStyleSheet("QLabel { color: black; }")
            msg.exec_()
            return

        if database.cadastrar(usuario, senha):
            # mensagem de cadastro com texto preto
            msg = QtWidgets.QMessageBox(self)
            msg.setIcon(QtWidgets.QMessageBox.Information)
            msg.setWindowTitle("Sucesso")
            msg.setText("Cadastro realizado com sucesso!")
            msg.setStyleSheet("QLabel { color: black; }")  # texto preto
            msg.exec_()

            # limpa os campos após cadastro
            self.lineEdit_usuario.clear()
            self.lineEdit_senha.clear()
        else:
            msg = QtWidgets.QMessageBox(self)
            msg.setIcon(QtWidgets.QMessageBox.Warning)
            msg.setWindowTitle("Erro")
            msg.setText("Usuário já existe")
            msg.setStyleSheet("QLabel { color: black; }")
            msg.exec_()

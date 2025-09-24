import pygame 
from peca import Peca as peca

class Tabuleiro():
    def __init__(self, tamanho, tela):
        self.linhas = 8
        self.colunas = 8
        self.tamanho = tamanho
        self.tela = tela
        self.pecas = []
        self.inicializar()

    def inicializar(self):
        for linha in range(2):
            for coluna in range(self.colunas):
                b = peca(linha, coluna, 'branco')
                self.pecas.append(b)
                p = peca(linha + 6, coluna, 'preto')
                self.pecas.append(p)
    def desenhar(self):
        for linha  in range(self.linhas):
            for coluna in range(self.colunas):
                cor = None
                if (linha + coluna) % 2 == 0:
                    cor = (255, 255, 255)
                else:
                    cor = (0, 0, 0)
                x = linha * self.tamanho
                y = coluna * self.tamanho
                pygame.draw.rect(self.tela, cor, (x, y, self.tamanho, self.tamanho))
        for peca in self.pecas:
            peca.desenhar(self.tela, self.tamanho)
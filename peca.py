import pygame

class Peca():
    def __init__(self,linha,coluna,cor):
        self.linha = linha
        self.coluna = coluna
        self.cor = cor

    def desenhar(self,tela,tamanho):
        x = self.coluna * tamanho + tamanho // 2
        y = self.linha * tamanho + tamanho // 2
        r = tamanho // 3
        cor = (155,155,0)
        if self.cor == 'branco':
            cor = (212,65,32)
        pygame.draw.circle(tela, cor, (x,y), r)
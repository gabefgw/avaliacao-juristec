class Televisao:
    MODULO_VOLUME = 10
    CANAIS_DISPONIVEIS = [2, 4, 8, 12]

    def __init__(self):
        self.__volume_atual = 10
        self.__ligado = False
        self.__canal_atual = 2
        self.__estado_volume = 0

    def ligar(self):
        if not self.__ligado:
            self.__ligado = True
            print('Televisão ligada.')
        else:
            print('Já está ligada.')
            
    def desligar(self):
        if self.__ligado:
            self.__ligado = False
            print('Desligando televisão...')
        else:
            print('Já está desligada.')

    def prox_canal(self):
        index = self.CANAIS_DISPONIVEIS.index(self.__canal_atual)

        # Se eu estiver no canal final
        if index == len(self.CANAIS_DISPONIVEIS) - 1:
            # Volto para o inicio
            self.__canal_atual = self.CANAIS_DISPONIVEIS[0]
        else:
            # Avança o canal
            self.__canal_atual = self.CANAIS_DISPONIVEIS[index + 1]
        print(f'Canal: {self.__canal_atual}')

    def canal_anterior(self):
        index = self.CANAIS_DISPONIVEIS.index(self.__canal_atual)

        # Se estou no primeiro canal
        if self.__canal_atual == self.CANAIS_DISPONIVEIS[0]:
        # Vai pro final
            self.__canal_atual = self.CANAIS_DISPONIVEIS[-1]
        else:
            self.__canal_atual = self.CANAIS_DISPONIVEIS[index - 1]
        print(f'Canal: {self.__canal_atual}')

    def aumenta_volume(self):
        if self.__volume_atual == 100:
            print('Volume máximo atingido.')
        else:
            self.__volume_atual += self.MODULO_VOLUME

    def diminiui_volume(self):
        if self.__volume_atual == 0:
            print('Volume mínimo atingido')
        else:
            self.__volume_atual -= self.MODULO_VOLUME

    def muta(self):
        if self.__volume_atual == 0:
            self.__volume_atual = self.__estado_volume
            print('Desmutado.')
        else:
            self.__estado_volume = self.__volume_atual
            self.__volume_atual = 0
            print('Mutado.')
        print(f'Volume atual: {self.__volume_atual}')

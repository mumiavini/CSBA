# Importações para a criação do jogo
from kivy.app import App
from kivy.uix.label import Label
from kivy.config import Config
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.audio import SoundLoader
from kivy.core.window import Window
import random as rand
import datetime
import time

# listas de auxilio pros modos de jogo
listanormal = ['Pedra', 'Papel', 'Tesoura']
listalagarto = ['Pedra', 'Papel', 'Tesoura', 'Lagarto', 'Spock']
listahardcore = ['Pedra', 'Papel', 'Tesoura', 'Fogo', 'Ar', 'Esponja', 'Humano', 'Arma']
listahistorico = []


# cada classe representa uma tela do jogo

class menu(Screen):
    pass


class jogar(Screen):
    pass


class historico(Screen):
    def apresenta(self):  # função que é chamada pelo botão
        esp = ''
        for f in listahistorico:  # percorre todas jogadas
            esp = esp + ' ' + f'{f}\n'  # adiciona tudo em um texto só pulando linha entre elas
        self.ids.box_layout.text = f'{esp}' # troca o texto anterior do label pelo histórico


class creditos(Screen):
    pass


# 1p1 refere-se à quantidade de players e o modo de jogo, este indo de 1 à 3

class regra1p1(Screen):
    def increase_image_size(self, instance):
        instance.width *= 4
        instance.height *= 4

    def decrease_image_size(self, instance):
        instance.width /= 4
        instance.height /= 4


# unica classe que apresenta funções (def) pq é a unica que realmente realiza ação por enquanto
# nela eu separe uma função pra cada tipo de escolha que o usuario poderia fazer,
# achei assim o método mais simples e eficaz de implementar
# problema é que é repetitivo, mas tudo bem

# cada função é chamada a partir do botão (pedra papel ou tesoura), na tela do kivy eu explico melhor
# vale ressaltar que para que os sons funcionem eles devem estar na mesma pasta do arquivo .py e .kv
class jogo1p1(Screen):
    def pedra(self):
        bot = rand.choice(listanormal)  # seleciona pseudo-aleatóriamente a jogada do bot
        self.ids.escolha.text = 'Pedra'  # apresenta a escolha do usuario na tela
        self.ids.escolhabot.text = bot  # apresenta a escolha do bot na tela
        if bot == 'Pedra':
            self.ids.resultado.text = "Empate"  # apresenta resultado na tela
            sound = SoundLoader.load('huh.mp3')  # som de indignação pq empate é inesperado
            sound.play()  # ativa o som
        if bot == 'Papel':
            self.ids.resultado.text = "Derrota"  # mesmas coisas
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Tesoura':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        modo = '1 player Classico'
        resultado = self.ids.resultado.text
        jogada = f'{self.ids.escolha.text} ' + 'x' + f'{bot}'
        data = time.strftime("%H:%M:%S", time.localtime())
        text = f'{data} | {modo} | {jogada} | {resultado}'
        listahistorico.append(text)
        

    def papel(self):  # mesmas coisas
        bot = rand.choice(listanormal)
        self.ids.escolha.text = 'Papel'
        self.ids.escolhabot.text = bot
        if bot == 'Papel':
            self.ids.resultado.text = "Empate"
            sound = SoundLoader.load('huh.mp3')
            sound.play()
        if bot == 'Tesoura':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Pedra':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        modo = '1 player Classico'
        resultado = self.ids.resultado.text
        jogada = f'{self.ids.escolha.text} ' + 'x ' + f'{bot}'
        data = time.strftime("%H:%M:%S", time.localtime())
        text = f'{data} | {modo} | {jogada} | {resultado}'
        listahistorico.append(text)

    def tesoura(self):  # mesmas coisas
        bot = rand.choice(listanormal)
        self.ids.escolha.text = 'Tesoura'
        self.ids.escolhabot.text = bot
        if bot == 'Tesoura':
            self.ids.resultado.text = "Empate"
            sound = SoundLoader.load('huh.mp3')
            sound.play()
        if bot == 'Pedra':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Papel':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        modo = '1 player Classico'
        resultado = self.ids.resultado.text
        jogada = f'{self.ids.escolha.text} ' + 'x ' + f'{bot}'
        data = time.strftime("%H:%M:%S", time.localtime())
        text = f'{data} | {modo} | {jogada} | {resultado}'
        listahistorico.append(text)


class regra1p2(Screen):
    def increase_image_size(self, instance):
        instance.width *= 4
        instance.height *= 4

    def decrease_image_size(self, instance):
        instance.width /= 4
        instance.height /= 4


class jogo1p2(Screen):
    def pedra(self):
        bot = rand.choice(listalagarto)  # seleciona pseudo-aleatóriamente a jogada do bot
        self.ids.escolha.text = 'Pedra'  # apresenta a escolha do usuario na tela
        self.ids.escolhabot.text = bot  # apresenta a escolha do bot na tela
        if bot == 'Pedra':
            self.ids.resultado.text = "Empate"  # apresenta resultado na tela
            sound = SoundLoader.load('huh.mp3')  # som de indignação pq empate é inesperado
            sound.play()  # ativa o som
        if bot == 'Papel':
            self.ids.resultado.text = "Derrota"  # mesmas coisas
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Tesoura':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        if bot == 'Lagarto':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        if bot == 'Spock':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        modo = '1 player LagSpoc'
        resultado = self.ids.resultado.text
        jogada = f'{self.ids.escolha.text} ' + 'x' + f'{bot}'
        data = time.strftime("%H:%M:%S", time.localtime())
        text = f'{data} | {modo} | {jogada} | {resultado}'
        listahistorico.append(text)

    def papel(self):  # mesmas coisas
        bot = rand.choice(listalagarto)
        self.ids.escolha.text = 'Papel'
        self.ids.escolhabot.text = bot
        if bot == 'Papel':
            self.ids.resultado.text = "Empate"
            sound = SoundLoader.load('huh.mp3')
            sound.play()
        if bot == 'Tesoura':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Pedra':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        if bot == 'Lagarto':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Spock':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        modo = '1 player LagSpoc'
        resultado = self.ids.resultado.text
        jogada = f'{self.ids.escolha.text} ' + 'x ' + f'{bot}'
        data = time.strftime("%H:%M:%S", time.localtime())
        text = f'{data} | {modo} | {jogada} | {resultado}'
        listahistorico.append(text)

    def tesoura(self):  # mesmas coisas
        bot = rand.choice(listalagarto)
        self.ids.escolha.text = 'Tesoura'
        self.ids.escolhabot.text = bot
        if bot == 'Tesoura':
            self.ids.resultado.text = "Empate"
            sound = SoundLoader.load('huh.mp3')
            sound.play()
        if bot == 'Pedra':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Papel':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        if bot == 'Lagarto':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        if bot == 'Spock':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        modo = '1 player LagSpoc'
        resultado = self.ids.resultado.text
        jogada = f'{self.ids.escolha.text} ' + 'x ' + f'{bot}'
        data = time.strftime("%H:%M:%S", time.localtime())
        text = f'{data} | {modo} | {jogada} | {resultado}'
        listahistorico.append(text)

    def lagarto(self):  # mesmas coisas
        bot = rand.choice(listalagarto)
        self.ids.escolha.text = 'Lagarto'
        self.ids.escolhabot.text = bot
        if bot == 'Lagarto':
            self.ids.resultado.text = "Empate"
            sound = SoundLoader.load('huh.mp3')
            sound.play()
        if bot == 'Pedra':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Papel':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        if bot == 'Tesoura':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Spock':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        modo = '1 player LagSpoc'
        resultado = self.ids.resultado.text
        jogada = f'{self.ids.escolha.text} ' + 'x ' + f'{bot}'
        data = time.strftime("%H:%M:%S", time.localtime())
        text = f'{data} | {modo} | {jogada} | {resultado}'
        listahistorico.append(text)

    def spock(self):  # mesmas coisas
        bot = rand.choice(listalagarto)
        self.ids.escolha.text = 'Spock'
        self.ids.escolhabot.text = bot
        if bot == 'Spock':
            self.ids.resultado.text = "Empate"
            sound = SoundLoader.load('huh.mp3')
            sound.play()
        if bot == 'Pedra':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        if bot == 'Papel':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Lagarto':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Tesoura':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        modo = '1 player LagSpoc'
        resultado = self.ids.resultado.text
        jogada = f'{self.ids.escolha.text} ' + 'x ' + f'{bot}'
        data = time.strftime("%H:%M:%S", time.localtime())
        text = f'{data} | {modo} | {jogada} | {resultado}'
        listahistorico.append(text)

class regra1p3(Screen):
    def increase_image_size(self, instance):
        instance.width *= 4
        instance.height *= 4

    def decrease_image_size(self, instance):
        instance.width /= 4
        instance.height /= 4

class jogo1p3(Screen):
    def pedra(self):
        bot = rand.choice(listahardcore)  # seleciona pseudo-aleatóriamente a jogada do bot
        self.ids.escolha.text = 'Pedra'  # apresenta a escolha do usuario na tela
        self.ids.escolhabot.text = bot  # apresenta a escolha do bot na tela
        
        if bot == 'Pedra':
            self.ids.resultado.text = "Empate"  # apresenta resultado na tela
            sound = SoundLoader.load('huh.mp3')  # som de indignação pq empate é inesperado
            sound.play()  # ativa o som
                    
        if bot == 'Esponja':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        if bot == 'Humano':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        if bot == 'Fogo':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
        if bot == 'Tesoura':
            self.ids.resultado.text = "Vitória"
            sound = SoundLoader.load('nice.wav')
            sound.play()
            
        if bot == 'Arma':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Água':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Ar':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
        if bot == 'Papel':
            self.ids.resultado.text = "Derrota"
            sound = SoundLoader.load('fail.wav')
            sound.play()
# esta ultima classe é onde juntamos todas telas anteriores e seus metodos,
# para poder fazer o aplicativo circular entre elas é usado o ScreenManager()

class regra2p1(Screen):
    def increase_image_size(self, instance):
        instance.width *= 4
        instance.height *= 4

    def decrease_image_size(self, instance):
        instance.width /= 4
        instance.height /= 4

class jogo2p1(Screen):                               
    def monta_jogadas(self, jogada):
        lista_jogadas = []              
        if len(lista_jogadas)<= 1:
            lista_jogadas.append(jogada)
        else:
            print('Apenas duas jogadas')
        
        
        
        
                       
            
    def jogo2p1(self, *lista_jogadas):
        
        if len(lista_jogadas) > 0:                         
            if lista_jogadas[0] == 'Pedra':
                if lista_jogadas[1] == 'Pedra':
                    self.ids.resultado.text = "Empate"  # apresenta resultado na tela
                    sound = SoundLoader.load('huh.mp3')  # som de indignação pq empate é inesperado
                    sound.play()  # ativa o som
                    
                if lista_jogadas[1] == 'Papel':
                    self.ids.resultado.text = "Jogador 2 vence!"  # apresenta resultado na tela
                    sound = SoundLoader.load('fail.wav')  # som de indignação pq empate é inesperado
                    sound.play()  # ativa o som
                
                if lista_jogadas[1] == 'Tesoura':
                    self.ids.resultado.text = "Jogador 1 vence"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()    
                    
                    
            if lista_jogadas[0] == 'Papel':
                    self.ids.resultado.text = "Derrota"  # mesmas coisas
                    sound = SoundLoader.load('fail.wav')
                    sound.play()
            if lista_jogadas[0] == 'Tesoura':
                    self.ids.resultado.text = "Vitória"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                    
            modo = '2 players clássico'
            resultado = self.ids.resultado.text
            jogada = f'{lista_jogadas[0]} ' + 'x' + f'{lista_jogadas[1]}'
            data = time.strftime("%H:%M:%S", time.localtime())
            text = f'{data} | {modo} | {jogada} | {resultado}'
            listahistorico.append(text) 
            #lista_jogadas = [ ]
        else: 
            print('MErda')
            print(lista_jogadas)

class regra2p2(Screen):
    pass
class jogo2p2(Screen):
    pass
class regra2p3(Screen):
    pass
class jogo2p3(Screen):
    pass



class pptelaApp(App):
    def build(self):
        # nomeação da aba do aplicativo
        self.title = "Pedra Papel Tesoura"
        # criação do grupo de telas com o ScreenManager() e chamamos de sm
        sm = ScreenManager()
        # usamos sm.add_widget para adicionar cada tela ao grupo de telas "sm"
        # cada tela precisa de um nome e uma referencia, prefiro deixa-los iguais pra poder ter mais organização
        sm.add_widget(menu(name='menu'))
        sm.add_widget(jogar(name='jogar'))
        sm.add_widget(historico(name='historico'))
        sm.add_widget(creditos(name='creditos'))
        sm.add_widget(regra1p1(name='regra1p1'))
        sm.add_widget(jogo1p1(name='jogo1p1'))
        sm.add_widget(regra1p2(name='regra1p2'))
        sm.add_widget(jogo1p2(name='jogo1p2'))
        sm.add_widget(regra1p3(name='regra1p3'))
        sm.add_widget(jogo2p1(name='jogo2p1'))
        sm.add_widget(regra2p1(name='regra2p1')) 
        sm.add_widget(jogo2p2(name='jogo2p2'))
        sm.add_widget(regra2p2(name='regra2p2'))
        sm.add_widget(jogo2p3(name='jogo2p3'))
        sm.add_widget(regra2p3(name='regra2p3'))
        # deve-se retornar o grupo de telas que intitulei de sm
        return sm


# roda o app
pptelaApp().run()

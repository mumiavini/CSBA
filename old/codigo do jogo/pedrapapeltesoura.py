from kivy.app import App
from kivy.uix.label import Label
from kivy.config import Config
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.audio import SoundLoader
from kivy.core.window import Window
import random as rand
import datetime
import time

listanormal = ['Pedra', 'Papel', 'Tesoura']
listalagarto = ['Pedra', 'Papel', 'Tesoura', 'Lagarto', 'Spock']
listahistorico = []
lista_jogadas = []


class menu(Screen):
    pass


class jogar(Screen):
    pass


class historico(Screen):
    def apresenta(self):
        esp = ''
        for f in listahistorico:
            esp = esp + ' ' + f'{f}\n'
        self.ids.box_layout.text = f'{esp}'


class creditos(Screen):
    pass


class regra1p1(Screen):
    def increase_image_size(self, instance):
        instance.width *= 4
        instance.height *= 4

    def decrease_image_size(self, instance):
        instance.width /= 4
        instance.height /= 4


class jogo1p1(Screen):
    def pedra(self):
        bot = rand.choice(listanormal)
        self.ids.escolha.text = 'Pedra'
        self.ids.escolhabot.text = bot
        if bot == 'Pedra':
            self.ids.resultado.text = "Empate"
            sound = SoundLoader.load('huh.mp3')
            sound.play()
        if bot == 'Papel':
            self.ids.resultado.text = "Derrota"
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

    def papel(self):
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

    def tesoura(self):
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
        bot = rand.choice(listalagarto)
        self.ids.escolha.text = 'Pedra'
        self.ids.escolhabot.text = bot
        if bot == 'Pedra':
            self.ids.resultado.text = "Empate"
            sound = SoundLoader.load('huh.mp3')
            sound.play()
        if bot == 'Papel':
            self.ids.resultado.text = "Derrota"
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

    def papel(self):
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

    def tesoura(self):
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

    def lagarto(self):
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

    def spock(self):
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


class regra2p1(Screen):
    def increase_image_size(self, instance):
        instance.width *= 4
        instance.height *= 4

    def decrease_image_size(self, instance):
        instance.width /= 4
        instance.height /= 4


class jogo2p1(Screen):

    def jogadorpronto(self):
        if len(lista_jogadas) == 1:
            self.ids.escolha_player1.text = 'Jogador 1 pronto'
        elif len(lista_jogadas) == 2:
            self.ids.escolha_player2.text = 'Jogador 2 pronto'

    def monta_jogadas(self, jogada):
        if len(lista_jogadas) < 2:
            lista_jogadas.append(jogada)
            sound = SoundLoader.load('check.wav')
            sound.play()

    def jogo(self):

        if len(lista_jogadas) != 2:
            self.ids.resultado.text = 'Duas jogadas por favor'
        else:
            if lista_jogadas[0] == 'Pedra':
                if lista_jogadas[1] == 'Pedra':
                    self.ids.resultado.text = "Empate"
                    resultado = "Empate"
                    sound = SoundLoader.load('huh.mp3')
                    sound.play()

                if lista_jogadas[1] == 'Papel':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

                if lista_jogadas[1] == 'Tesoura':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

            if lista_jogadas[0] == 'Papel':
                if lista_jogadas[1] == 'Papel':
                    self.ids.resultado.text = "Empate"
                    resultado = "Empate"
                    sound = SoundLoader.load('huh.mp3')
                    sound.play()

                if lista_jogadas[1] == 'Tesoura':
                    self.ids.resultado.text = f'Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}'
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

                if lista_jogadas[1] == 'Pedra':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

            if lista_jogadas[0] == 'Tesoura':
                if lista_jogadas[1] == 'Tesoura':
                    self.ids.resultado.text = "Empate"
                    resultado = "Empate"
                    sound = SoundLoader.load('huh.mp3')
                    sound.play()

                if lista_jogadas[1] == 'Pedra':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

                if lista_jogadas[1] == 'Papel':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
            else:
                pass

            modo = '2 players clássico'
            jogada = f'{lista_jogadas[0]} ' + 'x' + f'{lista_jogadas[1]}'
            data = time.strftime("%H:%M:%S", time.localtime())
            text = f'{data} | {modo} | {jogada} | {resultado}'
            listahistorico.append(text)

    def refresh(self):
        lista_jogadas.clear()
        self.ids.resultado.text = ''
        self.ids.escolha_player1.text = ''
        self.ids.escolha_player2.text = ''


class regra2p2(Screen):

    def increase_image_size(self, instance):
        instance.width *= 4
        instance.height *= 4

    def decrease_image_size(self, instance):
        instance.width /= 4
        instance.height /= 4


class jogo2p2(Screen):

    def jogadorpronto(self):
        if len(lista_jogadas) == 1:
            self.ids.escolha_player1.text = 'Jogador 1 pronto'
        elif len(lista_jogadas) == 2:
            self.ids.escolha_player2.text = 'Jogador 2 pronto'

    def monta_jogadas(self, jogada):
        if len(lista_jogadas) < 2:
            lista_jogadas.append(jogada)
            sound = SoundLoader.load('check.wav')
            sound.play()

    def jogo2p2(self):

        if len(lista_jogadas) != 2:
            self.ids.resultado.text = 'Duas jogadas por favor'
        else:
            if lista_jogadas[0] == 'Pedra':
                if lista_jogadas[1] == 'Pedra':
                    self.ids.resultado.text = "Empate"
                    resultado = "Empate"
                    sound = SoundLoader.load('huh.mp3')
                    sound.play()

                if lista_jogadas[1] == 'Papel':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                if lista_jogadas[1] == 'Tesoura':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                if lista_jogadas[1] == 'Lagarto':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                if lista_jogadas[1] == 'Spock':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

            if lista_jogadas[0] == 'Papel':
                if lista_jogadas[1] == 'Papel':
                    self.ids.resultado.text = "Empate"
                    resultado = "Empate"
                    sound = SoundLoader.load('huh.mp3')
                    sound.play()

                if lista_jogadas[1] == 'Tesoura':
                    self.ids.resultado.text = f'Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}'
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

                if lista_jogadas[1] == 'Pedra':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

                if lista_jogadas[1] == 'Lagarto':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                if lista_jogadas[1] == 'Spock':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

            if lista_jogadas[0] == 'Tesoura':
                if lista_jogadas[1] == 'Tesoura':
                    self.ids.resultado.text = "Empate"
                    resultado = "Empate"
                    sound = SoundLoader.load('huh.mp3')
                    sound.play()

                if lista_jogadas[1] == 'Pedra':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

                if lista_jogadas[1] == 'Papel':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                if lista_jogadas[1] == 'Lagarto':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                if lista_jogadas[1] == 'Spock':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
            if lista_jogadas[0] == 'Lagarto':
                if lista_jogadas[1] == 'Lagarto':
                    self.ids.resultado.text = "Empate"
                    resultado = "Empate"
                    sound = SoundLoader.load('huh.mp3')
                    sound.play()

                if lista_jogadas[1] == 'Papel':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

                if lista_jogadas[1] == 'Tesoura':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                if lista_jogadas[1] == 'Pedra':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                if lista_jogadas[1] == 'Spock':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"

                    sound = SoundLoader.load('nice.wav')
                    sound.play()

            if lista_jogadas[0] == 'Spock':
                if lista_jogadas[1] == 'Spock':
                    self.ids.resultado.text = "Empate"
                    resultado = "Empate"
                    sound = SoundLoader.load('huh.mp3')
                    sound.play()

                if lista_jogadas[1] == 'Papel':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()

                if lista_jogadas[1] == 'Tesoura':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                if lista_jogadas[1] == 'Lagarto':
                    self.ids.resultado.text = f"Jogador 2 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 2 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
                if lista_jogadas[1] == 'Pedra':
                    self.ids.resultado.text = f"Jogador 1 vence!\n {lista_jogadas[0]} x {lista_jogadas[1]}"
                    resultado = f"Jogador 1 vence! {lista_jogadas[0]} x {lista_jogadas[1]}"
                    sound = SoundLoader.load('nice.wav')
                    sound.play()
            else:
                pass

            modo = '2 players Lagarto-Spock'
            jogada = f'{lista_jogadas[0]} ' + 'x' + f'{lista_jogadas[1]}'
            data = time.strftime("%H:%M:%S", time.localtime())
            text = f'{data} | {modo} | {jogada} | {resultado}'
            listahistorico.append(text)

    def refresh(self):
        lista_jogadas.clear()
        self.ids.resultado.text = ''
        self.ids.escolha_player1.text = ''
        self.ids.escolha_player2.text = ''


class pptelaApp(App):
    def build(self):
        self.title = "Pedra Papel Tesoura"

        sm = ScreenManager()

        sm.add_widget(menu(name='menu'))
        sm.add_widget(jogar(name='jogar'))
        sm.add_widget(historico(name='historico'))
        sm.add_widget(creditos(name='creditos'))
        sm.add_widget(regra1p1(name='regra1p1'))
        sm.add_widget(jogo1p1(name='jogo1p1'))
        sm.add_widget(regra1p2(name='regra1p2'))
        sm.add_widget(jogo1p2(name='jogo1p2'))
        sm.add_widget(jogo2p1(name='jogo2p1'))
        sm.add_widget(regra2p1(name='regra2p1'))
        sm.add_widget(jogo2p2(name='jogo2p2'))
        sm.add_widget(regra2p2(name='regra2p2'))

        return sm


pptelaApp().run()

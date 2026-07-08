# Importações para a criação do jogo
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.audio import SoundLoader
from kivy.properties import StringProperty
import random as rand
import time
import json
import math
from collections import Counter

# ----------------------------------------------------------------------
# REGRAS DOS MODOS DE JOGO
# cada jogada aponta pra lista de jogadas que ela vence, assim uma única
# função resolve qualquer partida de qualquer modo (antes cada botão
# tinha uma função própria cheia de ifs repetidos)
# ----------------------------------------------------------------------
REGRAS = {
    'classico': {
        'Pedra': ['Tesoura'],
        'Papel': ['Pedra'],
        'Tesoura': ['Papel'],
    },
    'lagspock': {
        'Pedra': ['Tesoura', 'Lagarto'],
        'Papel': ['Pedra', 'Spock'],
        'Tesoura': ['Papel', 'Lagarto'],
        'Lagarto': ['Spock', 'Papel'],
        'Spock': ['Tesoura', 'Pedra'],
    },
    # modo hardcore completo seguindo o texto da tela de regras:
    # são 9 jogadas e cada uma vence exatamente 4 das outras
    'hardcore': {
        'Pedra': ['Esponja', 'Humano', 'Fogo', 'Tesoura'],
        'Arma': ['Fogo', 'Tesoura', 'Pedra', 'Humano'],
        'Água': ['Arma', 'Pedra', 'Tesoura', 'Fogo'],
        'Ar': ['Arma', 'Pedra', 'Água', 'Fogo'],
        'Papel': ['Pedra', 'Ar', 'Água', 'Arma'],
        'Esponja': ['Ar', 'Arma', 'Papel', 'Água'],
        'Humano': ['Esponja', 'Papel', 'Ar', 'Água'],
        'Tesoura': ['Ar', 'Humano', 'Papel', 'Esponja'],
        'Fogo': ['Tesoura', 'Esponja', 'Papel', 'Humano'],
    },
}

NOME_MODO = {'classico': 'Classico', 'lagspock': 'Lagarto Spock', 'hardcore': 'Hardcore'}

# sons ficam num cache pra não recarregar o arquivo do disco a cada jogada
SOM_RESULTADO = {'Vitória': 'nice.wav', 'Derrota': 'fail.wav', 'Empate': 'huh.mp3'}
_sons = {}


def tocar_som(arquivo):
    if arquivo not in _sons:
        _sons[arquivo] = SoundLoader.load(arquivo)
    som = _sons[arquivo]
    if som:  # se o arquivo de som não existir o jogo segue sem som em vez de travar
        som.stop()
        som.play()


def resolver(modo, jogada_a, jogada_b):
    """Resultado da jogada A contra a jogada B: 'Vitória', 'Derrota' ou 'Empate'."""
    if jogada_a == jogada_b:
        return 'Empate'
    if jogada_b in REGRAS[modo][jogada_a]:
        return 'Vitória'
    return 'Derrota'


# ----------------------------------------------------------------------
# HISTÓRICO
# cada partida vira um dicionário e é salva num arquivo json, assim o
# histórico e a análise continuam existindo depois de fechar o jogo
# ----------------------------------------------------------------------
ARQUIVO_HISTORICO = 'historico.json'
historico_jogadas = []


def carregar_historico():
    global historico_jogadas
    try:
        with open(ARQUIVO_HISTORICO, encoding='utf-8') as arquivo:
            historico_jogadas = json.load(arquivo)
    except (FileNotFoundError, ValueError):
        historico_jogadas = []


def salvar_historico():
    with open(ARQUIVO_HISTORICO, 'w', encoding='utf-8') as arquivo:
        json.dump(historico_jogadas, arquivo, ensure_ascii=False, indent=2)


def registrar_1p(modo, jogador, bot, resultado):
    historico_jogadas.append({
        'hora': time.strftime('%d/%m/%Y %H:%M:%S'),
        'players': 1,
        'modo': modo,
        'jogador': jogador,
        'bot': bot,
        'resultado': resultado,
    })
    salvar_historico()
    previsor.observar(modo, jogador)  # a rede neural aprende com cada jogada sua


def registrar_2p(modo, jogador1, jogador2, resultado):
    historico_jogadas.append({
        'hora': time.strftime('%d/%m/%Y %H:%M:%S'),
        'players': 2,
        'modo': modo,
        'jogador1': jogador1,
        'jogador2': jogador2,
        'resultado': resultado,
    })
    salvar_historico()


def texto_da_jogada(j):
    """Transforma o dicionário de uma partida na linha mostrada no histórico."""
    if j['players'] == 1:
        return f"{j['hora']} | 1P {NOME_MODO[j['modo']]} | {j['jogador']} x {j['bot']} | {j['resultado']}"
    return f"{j['hora']} | 2P {NOME_MODO[j['modo']]} | {j['jogador1']} x {j['jogador2']} | {j['resultado']}"


# ----------------------------------------------------------------------
# MODELO DE PREVISÃO: REDE NEURAL
# ----------------------------------------------------------------------
class RedeNeuralJogadas:
    """Rede neural feita do zero (sem bibliotecas) que aprende a prever a
    próxima jogada do jogador.

    Arquitetura: entrada -> camada escondida (tanh) -> saída (softmax).
    A entrada são as últimas JANELA jogadas do jogador codificadas em
    one-hot (um neurônio de entrada pra cada jogada possível em cada
    posição); a saída é a probabilidade de cada jogada ser a próxima.

    O aprendizado é online: a cada jogada sua a rede dá um passo de
    gradiente descendente, então ela vai melhorando enquanto você joga.
    """

    JANELA = 2  # quantas jogadas anteriores a rede enxerga

    def __init__(self, jogadas, escondidos=16, taxa=0.2):
        self.jogadas = list(jogadas)
        self.indice = {jogada: i for i, jogada in enumerate(self.jogadas)}
        n_entrada = self.JANELA * len(self.jogadas)
        sorteio = rand.Random(42)  # semente fixa: o mesmo treino recria a mesma rede
        self.W1 = [[sorteio.uniform(-0.5, 0.5) for _ in range(n_entrada)]
                   for _ in range(escondidos)]
        self.b1 = [0.0] * escondidos
        self.W2 = [[sorteio.uniform(-0.5, 0.5) for _ in range(escondidos)]
                   for _ in range(len(self.jogadas))]
        self.b2 = [0.0] * len(self.jogadas)
        self.taxa = taxa     # taxa de aprendizado do gradiente descendente
        self.treinos = 0     # quantos passos de treino a rede já deu
        self.acertos = 0     # previsões corretas (testadas ANTES de treinar)
        self.avaliacoes = 0  # previsões avaliadas

    def _entrada(self, contexto):
        """Codifica as últimas JANELA jogadas em one-hot (0s e 1s)."""
        n = len(self.jogadas)
        x = [0.0] * (self.JANELA * n)
        recentes = contexto[-self.JANELA:]
        inicio = self.JANELA - len(recentes)  # alinha à direita se faltar jogada
        for pos, jogada in enumerate(recentes):
            x[(inicio + pos) * n + self.indice[jogada]] = 1.0
        return x

    def _forward(self, x):
        """Passa a entrada pela rede e devolve (camada escondida, probabilidades)."""
        h = [math.tanh(sum(w * xi for w, xi in zip(pesos, x)) + b)
             for pesos, b in zip(self.W1, self.b1)]
        z = [sum(w * hi for w, hi in zip(pesos, h)) + b
             for pesos, b in zip(self.W2, self.b2)]
        maior = max(z)  # truque numérico pro softmax não estourar
        exps = [math.exp(v - maior) for v in z]
        soma = sum(exps)
        return h, [v / soma for v in exps]

    def treinar(self, contexto, jogada_seguinte):
        """Um passo de aprendizado (backpropagation): ajusta os pesos pra
        aumentar a probabilidade da jogada que realmente veio depois."""
        x = self._entrada(contexto)
        h, y = self._forward(x)
        alvo = self.indice[jogada_seguinte]
        # derivada da cross-entropy com softmax: probabilidade - resposta certa
        erro_saida = [y[i] - (1.0 if i == alvo else 0.0) for i in range(len(y))]
        erro_escondida = [0.0] * len(h)
        for i, erro in enumerate(erro_saida):
            for j, hj in enumerate(h):
                erro_escondida[j] += erro * self.W2[i][j]
                self.W2[i][j] -= self.taxa * erro * hj
            self.b2[i] -= self.taxa * erro
        for j, erro in enumerate(erro_escondida):
            grad = erro * (1.0 - h[j] ** 2)  # derivada da tanh
            for k, xk in enumerate(x):
                if xk:  # entrada one-hot: só os 1s contribuem
                    self.W1[j][k] -= self.taxa * grad * xk
            self.b1[j] -= self.taxa * grad
        self.treinos += 1

    def probabilidades(self, contexto):
        """Lista de (jogada, probabilidade) da mais provável pra menos."""
        _, y = self._forward(self._entrada(contexto))
        return sorted(zip(self.jogadas, y), key=lambda par: par[1], reverse=True)

    def prever(self, contexto):
        """Devolve (jogada_prevista, confiança de 0 a 1)."""
        return self.probabilidades(contexto)[0]


class PrevisorNeural:
    """Gerencia uma rede neural por modo de jogo (as jogadas possíveis mudam).

    A cada jogada sua a rede primeiro tenta adivinhar e só depois treina
    ("testa primeiro, treina depois"), assim a taxa de acerto é honesta.
    """

    def __init__(self):
        self.redes = {}
        self.sequencias = {}  # jogadas já vistas, separadas por modo

    def rede(self, modo):
        if modo not in self.redes:
            self.redes[modo] = RedeNeuralJogadas(list(REGRAS[modo]))
        return self.redes[modo]

    def observar(self, modo, jogada):
        """Chamado a cada jogada sua contra o bot: avalia e treina a rede."""
        sequencia = self.sequencias.setdefault(modo, [])
        rede = self.rede(modo)
        if sequencia:  # com pelo menos 1 jogada de contexto dá pra prever
            previsao, _ = rede.prever(sequencia)
            rede.avaliacoes += 1
            if previsao == jogada:
                rede.acertos += 1
            rede.treinar(sequencia, jogada)
        sequencia.append(jogada)

    def probabilidades(self, modo):
        """Previsão da próxima jogada no modo: [(jogada, prob), ...] ou []."""
        sequencia = self.sequencias.get(modo, [])
        if not sequencia:
            return []
        return self.rede(modo).probabilidades(sequencia)


previsor = PrevisorNeural()


def treinar_previsor_com_historico():
    """Reapresenta o histórico salvo pra rede reaprender ao abrir o jogo."""
    for j in historico_jogadas:
        if j['players'] == 1:
            previsor.observar(j['modo'], j['jogador'])


# ----------------------------------------------------------------------
# TELAS DO JOGO (cada classe representa uma tela)
# ----------------------------------------------------------------------
class menu(Screen):
    pass


class jogar(Screen):
    pass


class creditos(Screen):
    pass


class historico(Screen):
    def on_pre_enter(self, *args):  # atualiza sozinho toda vez que a tela abre
        self.apresenta()

    def apresenta(self):
        if not historico_jogadas:
            self.ids.box_layout.text = 'Nenhuma partida jogada ainda.'
            return
        self.ids.box_layout.text = '\n'.join(texto_da_jogada(j) for j in historico_jogadas)


class analise(Screen):
    def on_pre_enter(self, *args):  # recalcula tudo toda vez que a tela abre
        # a análise usa só as partidas 1P, que são as jogadas SUAS contra o bot
        partidas = [j for j in historico_jogadas if j['players'] == 1]
        if not partidas:
            self.ids.analise_texto.text = ('Nenhuma partida 1 player registrada ainda.\n'
                                           'Jogue contra o bot para gerar a análise!')
            return
        total = len(partidas)
        linhas = [f'Partidas analisadas (1P): {total}', '']

        linhas.append('----- Resultados -----')
        resultados = Counter(p['resultado'] for p in partidas)
        for nome in ('Vitória', 'Derrota', 'Empate'):
            qtd = resultados[nome]
            linhas.append(f'{nome}: {qtd} ({qtd / total * 100:.1f}%)')
        linhas.append('')

        linhas.append('----- Suas jogadas -----')
        for jogada, qtd in Counter(p['jogador'] for p in partidas).most_common():
            linhas.append(f'{jogada}: {qtd} ({qtd / total * 100:.1f}%)')
        linhas.append('')

        linhas.append('----- Rede neural: previsão da próxima jogada -----')
        for modo, nome in NOME_MODO.items():
            probabilidades = previsor.probabilidades(modo)
            if not probabilidades:
                continue
            jogada, confianca = probabilidades[0]
            rede = previsor.rede(modo)
            vencem_ela = [m for m, vencidas in REGRAS[modo].items() if jogada in vencidas]
            linhas.append(f'[{nome}] próxima jogada prevista: {jogada} '
                          f'({confianca * 100:.0f}% de confiança)')
            top3 = ', '.join(f'{j} {p * 100:.0f}%' for j, p in probabilidades[:3])
            linhas.append(f'    jogadas mais prováveis: {top3}')
            linhas.append(f'    pra te vencer o bot jogaria: {" ou ".join(vencem_ela)}')
            if rede.avaliacoes:
                linhas.append(f'    acerto da rede no seu histórico: '
                              f'{rede.acertos / rede.avaliacoes * 100:.0f}% '
                              f'({rede.acertos} de {rede.avaliacoes})')
            linhas.append(f'    passos de treino da rede: {rede.treinos}')
            linhas.append('')
        self.ids.analise_texto.text = '\n'.join(linhas)


class TelaRegra(Screen):
    """Tela de regras. A mesma classe é usada pro modo 1P e 2P, só muda a
    tela de jogo que o botão continuar abre (propriedade destino)."""
    destino = StringProperty('')

    def increase_image_size(self, instance):
        instance.width *= 4
        instance.height *= 4

    def decrease_image_size(self, instance):
        instance.width /= 4
        instance.height /= 4


class regraclassico(TelaRegra):
    pass


class regralagspock(TelaRegra):
    pass


class regrahardcore(TelaRegra):
    pass


class Jogo1P(Screen):
    """Base das telas de jogo contra o bot: os botões do .kv chamam
    jogar() passando o nome da jogada e o modo diz qual regra usar."""
    modo = ''

    def jogar(self, escolha):
        bot = rand.choice(list(REGRAS[self.modo]))  # jogada pseudo-aleatória do bot
        resultado = resolver(self.modo, escolha, bot)
        self.ids.escolha.text = escolha
        self.ids.escolhabot.text = bot
        self.ids.resultado.text = resultado
        tocar_som(SOM_RESULTADO[resultado])
        registrar_1p(self.modo, escolha, bot, resultado)


class jogo1p1(Jogo1P):
    modo = 'classico'


class jogo1p2(Jogo1P):
    modo = 'lagspock'


class jogo1p3(Jogo1P):
    modo = 'hardcore'


class Jogo2P(Screen):
    """Base das telas de 2 jogadores: o jogador 1 escolhe, a escolha fica
    escondida, o jogador 2 escolhe e o resultado sai na hora."""
    modo = ''

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.jogadas = []

    def on_pre_enter(self, *args):  # zera a rodada quando a tela abre
        self.jogadas = []
        self.ids.status.text = 'Vez do jogador 1'
        self.ids.escolha1.text = ' '
        self.ids.escolha2.text = ' '
        self.ids.resultado.text = ' '

    def monta_jogadas(self, jogada):
        self.jogadas.append(jogada)
        if len(self.jogadas) == 1:
            self.ids.status.text = 'Jogador 1 escolheu, vez do jogador 2'
            self.ids.escolha1.text = '?'  # esconde a escolha do jogador 1
            self.ids.escolha2.text = ' '
            self.ids.resultado.text = ' '
        else:
            self.resolve_partida()

    def resolve_partida(self):
        jogada1, jogada2 = self.jogadas
        resultado = resolver(self.modo, jogada1, jogada2)
        if resultado == 'Empate':
            texto = 'Empate'
        elif resultado == 'Vitória':
            texto = 'Jogador 1 vence!'
        else:
            texto = 'Jogador 2 vence!'
        self.ids.escolha1.text = jogada1
        self.ids.escolha2.text = jogada2
        self.ids.resultado.text = texto
        self.ids.status.text = 'Nova rodada: vez do jogador 1'
        tocar_som(SOM_RESULTADO[resultado])
        registrar_2p(self.modo, jogada1, jogada2, texto)
        self.jogadas = []


class jogo2p1(Jogo2P):
    modo = 'classico'


class jogo2p2(Jogo2P):
    modo = 'lagspock'


class jogo2p3(Jogo2P):
    modo = 'hardcore'


# esta última classe é onde juntamos todas as telas e seus métodos;
# pra fazer o aplicativo circular entre elas é usado o ScreenManager()
class pptelaApp(App):
    def build(self):
        self.title = "Pedra Papel Tesoura"
        carregar_historico()  # recupera as partidas de sessões anteriores
        treinar_previsor_com_historico()  # a rede neural reaprende com o histórico
        sm = ScreenManager()
        sm.add_widget(menu(name='menu'))
        sm.add_widget(jogar(name='jogar'))
        sm.add_widget(historico(name='historico'))
        sm.add_widget(analise(name='analise'))
        sm.add_widget(creditos(name='creditos'))
        # as telas de regra são reaproveitadas entre 1P e 2P,
        # mudando apenas o destino do botão continuar
        sm.add_widget(regraclassico(name='regra1p1', destino='jogo1p1'))
        sm.add_widget(regralagspock(name='regra1p2', destino='jogo1p2'))
        sm.add_widget(regrahardcore(name='regra1p3', destino='jogo1p3'))
        sm.add_widget(regraclassico(name='regra2p1', destino='jogo2p1'))
        sm.add_widget(regralagspock(name='regra2p2', destino='jogo2p2'))
        sm.add_widget(regrahardcore(name='regra2p3', destino='jogo2p3'))
        sm.add_widget(jogo1p1(name='jogo1p1'))
        sm.add_widget(jogo1p2(name='jogo1p2'))
        sm.add_widget(jogo1p3(name='jogo1p3'))
        sm.add_widget(jogo2p1(name='jogo2p1'))
        sm.add_widget(jogo2p2(name='jogo2p2'))
        sm.add_widget(jogo2p3(name='jogo2p3'))
        return sm


# roda o app
if __name__ == '__main__':
    pptelaApp().run()

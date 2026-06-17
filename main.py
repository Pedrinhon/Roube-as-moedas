#pgzero
import random

WIDTH = 700
HEIGHT = 400
TITLE = "A roubada do ouro"
FPS = 30

# Atores
cenario = Actor("gramado", (350, 200), size=(700,400))
bonus1 = Actor("relo", (100,100), size=(150,80))
bonus2 = Actor("relo", (100,200), size=(150,80))
bonus3 = Actor("relo", (100,300), size=(150,80))
button_game = Actor("relo", (300,180))
button_history = Actor("relo", (300,280))
button_menu = Actor("relo", (300,320))

# Eventos
evento1 = False #Dobra o valor das moedas
evento2 = False #Dobra o valor das supermoedas
evento3 = False #Tira todo o ouro que tem
evento4 = False #Adiciona 1000 de ouro
evento5 = False
# Listas
moedas = []
supermoedas = []
sacolas = []

# Cria moedas iniciais
for i in range(3):
    x = random.randint(101, 599)
    y = random.randint(50, 350)
    moedas.append(Actor("moeda", (x, y), size=(50,50)))

# as Variáveis
mode = "menu"
count = 0
price1 = 1
price2 = 300
price3 = 800

#  AS Funções dos bônus
def for_bonus1():
    global count
    count += 1

def for_bonus2():
    x = random.randint(101,599)
    y = random.randint(50,350)
    supermoedas.append(Actor("supermoeda", (x,y), size=(100,100)))

def for_bonus3():
    x = random.randint(101,599)
    y = random.randint(50,350)
    sacolas.append(Actor("sacola", (x,y), size=(100,100)))

# Se os itens forem pegos, criara outro
def new_moeda():
    x = random.randint(101, 599)
    y = random.randint(50, 350)
    moedas.append(Actor("moeda", (x, y), size=(50,50)))

def new_supermoeda():
    x = random.randint(101,599)
    y = random.randint(50,350)
    supermoedas.append(Actor("supermoeda", (x,y), size=(100,100)))

def new_sacola():
    x = random.randint(101,599)
    y = random.randint(50,350)
    sacolas.append(Actor("sacola", (x,y), size=(100,100)))

# Finalizando os eventos
def finaliza_evento1():
    global evento1
    evento1 = False

def finaliza_evento2():
    global evento2
    evento2 = False

def finaliza_evento3():
    global evento3
    evento3 = False

def finaliza_evento4():
    global evento4
    evento4 = False

def finaliza_evento5():
    global evento5
    evento5 = False
# Desenhando tudo

def draw():
    global count
    cenario.draw()  # desenha o fundo

    if mode == "game":
        # Count no canto inferior esquerdo
        screen.draw.text(
            "Ouro: " + str(count),bottomleft=(10, HEIGHT - 10),color="white",fontsize=26)

        # Faltando para 10000 ouros no canto inferior direito
        faltam = max(0, 10000 - count)
        screen.draw.text("Faltam: " + str(faltam),bottomright=(WIDTH - 10, HEIGHT - 10),color="white",fontsize=26)

        # Desenha bônus
        if bonus1:
            bonus1.draw()
            screen.draw.text("+1 moeda", center=(100,80), color="black", fontsize=20)
            screen.draw.text(str(price1), center=(100,110), color="black", fontsize=20)

        if bonus2:
            bonus2.draw()
            screen.draw.text("supermoeda", center=(100,180), color="black", fontsize=20)
            screen.draw.text(str(price2), center=(100,210), color="black", fontsize=20)

        if bonus3:
            bonus3.draw()
            screen.draw.text("sacolas", center=(100,280), color="black", fontsize=20)
            screen.draw.text(str(price3), center=(100,310), color="black", fontsize=20)

        # Itens
        for moeda in moedas:
            moeda.draw()
        for sm in supermoedas:
            sm.draw()
        for s in sacolas:
            s.draw()

        # Eventos ativos
        if evento1:
            screen.draw.text("2x MOEDA ATIVO!", center=(350, 20), color="#00008B", fontsize=30)
        if evento2:
            screen.draw.text("2X SUPERMOEDA ATIVO!", center=(350, 50), color="#8B0000", fontsize=30)
        if evento3:
            screen.draw.text("TCHAU TCHAU OURO!", center=(350, 20), color="black", fontsize=30)
        if evento4:
            screen.draw.text("-1 DE OURO!", center=(350, 50), color="#8B0000", fontsize=30)
        if evento5:
            screen.draw.text("MENOS OUROO!", center=(350, 80), color="black", fontsize=30)

    elif mode == "menu":
        button_game.draw()
        button_history.draw()
        screen.draw.text("Jogar", center=(300, 170), color="black", fontsize=20)
        screen.draw.text("História", center=(300, 270), color="black", fontsize=20)

    elif mode == "history":
        screen.draw.text("Você invadiu uma vila e deve roubar todo o ouro!",center=(WIDTH/2, HEIGHT/2),color="white",fontsize=24,width=600)
        screen.draw.text("Deve roubar 100000 de ouro!",center=(WIDTH/2, HEIGHT/2 + 50),color="white",fontsize=24)
        button_menu.draw()
        screen.draw.text("Voltar", center=(300,320), color="black", fontsize=26)

    elif mode == "win":
        screen.draw.text(
            "Parabéns! Você coletou 10000 de ouro e venceu!",center=(WIDTH/2, HEIGHT/2),color="white",fontsize=30,width=600)
        
# Mouse
def on_mouse_down(button, pos):
    global count, price1, price2, price3, mode, bonus2, bonus3

    if button == mouse.LEFT:
        if mode == "game":
            for moeda in moedas[:]:
                if moeda.collidepoint(pos):
                    moedas.remove(moeda)
                    new_moeda()
                    if evento5:
                        count -= 2
                    else:
                        count += 3 if evento1 else 2

            for supermoeda in supermoedas[:]:
                if supermoeda.collidepoint(pos):
                    supermoedas.remove(supermoeda)
                    new_supermoeda()
                    count += 50 if evento2 else 25

            for sacola in sacolas[:]:
                if sacola.collidepoint(pos):
                    sacolas.remove(sacola)
                    new_sacola()
                    count += 100

            # Comprar bônus
            if bonus1 and bonus1.collidepoint(pos) and count >= price1:
                schedule_interval(for_bonus1, 2)
                count -= price1
                price1 *= 2

            if bonus2 and bonus2.collidepoint(pos) and count >= price2:
                for_bonus2()
                count -= price2
                bonus2 = None

            if bonus3 and bonus3.collidepoint(pos) and count >= price3:
                for_bonus3()
                count -= price3
                bonus3 = None

        elif mode == "menu":
            if button_game.collidepoint(pos):
                mode = "game"
            elif button_history.collidepoint(pos):
                mode = "history"

        elif mode == "history":
            if button_menu.collidepoint(pos):
                mode = "menu"

# Update
def update(dt):
    global evento1, evento2, evento3, evento4,evento5, mode, count
    if evento1 == False and random.randint(1,150) == 10:
        evento1 = True
        schedule(finaliza_evento1, 15)
    if evento2 == False and random.randint(1,1250) == 5:
        evento2 = True
        schedule(finaliza_evento2, 15)
    if evento3 == False and random.randint(1,4000) == 65:  # mais raro
        evento3 = True
        count = 0
        schedule(finaliza_evento3, 5)
    if evento4 == False and random.randint(1,1000)== 54:
        evento4 = True
        count -= 1
        schedule(finaliza_evento4, 5)
    if evento5 == False and random.randint(1, 600) == 71:
        evento5 = True
        schedule(finaliza_evento5,6)
        
    # Vitória
    if mode == "game" and count >= 10000:
        mode = "win"

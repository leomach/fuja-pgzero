import pgzrun
import random

from pygame import Rect

# --- Constantes do Jogo ---
WIDTH = 800
HEIGHT = 600
TITLE = "Menu Principal"
TILE_SIZE = 16
ANIMATION_SPEED = 10

# --- Estados do Jogo ---
game_state = 'menu'
is_music_on = True

# --- Criando os Atores para os Botões ---
start_button = Actor('start_button', center=(WIDTH / 2, 250)) # type: ignore
sound_button = Actor('sound', center=(WIDTH / 2, 350)) # type: ignore
exit_button = Actor('exit_button', center=(WIDTH / 2, 450)) # type: ignore


# --- Criando o Player ---
class Player(Actor): # type: ignore
    def __init__(self, spritesheet_name, initial_pos):
        super().__init__(spritesheet_name, initial_pos)

        temp_actor = Actor(spritesheet_name) # type: ignore
        self.sprite_sheet_surface = temp_actor._surf

        frame_w, frame_h = 16, 17
        self.animations = {
            'idle': self.load_animation_frames(8, 8, frame_w, frame_h, 4), # y=0
            'walk_right': self.load_animation_frames(8, (frame_h * 2) + 7, frame_w, frame_h, 4), # y=48
            'walk_up': self.load_animation_frames(8, (frame_h * 4) + 5, frame_w, frame_h, 4), # y=32
            'walk_left': self.load_animation_frames(8, (frame_h * 6) + 3, frame_w, frame_h, 4), # y=64
            'walk_down': self.load_animation_frames(8, (frame_h * 8) + 1, frame_w, frame_h, 4), # y=16
        }

        # O resto da classe continua igual...
        self.state = 'idle'
        self.last_state = 'idle'
        self.direction = 'down'
        self.current_frame_index = 0
        self.animation_timer = 0
        self.speed = 3
        self.update_sprite()
        self._update_pos()

    def load_animation_frames(self, x_start, y_start, frame_width, frame_height, num_frames):
        """Recorta frames do spritesheet."""
        frames = []
        for i in range(num_frames):
            x = x_start + (i * frame_width * 2)
            y = y_start
            frame_rect = Rect(x, y, frame_width, frame_height)
            frame_image = self.sprite_sheet_surface.subsurface(frame_rect)
            frames.append(frame_image)
        return frames

    def update_sprite(self):
        """Atualiza a imagem do ator com base no estado e frame atuais."""
        current_animation_frames = self.animations[self.state]
        self._surf = current_animation_frames[self.current_frame_index]

    def animate(self):
        """Controla o tempo e a troca de frames."""
        if self.state != self.last_state:
            self.current_frame_index = 0
            self.animation_timer = 0
        self.animation_timer += 1
        if self.animation_timer >= ANIMATION_SPEED:
            self.animation_timer = 0
            current_animation_frames = self.animations[self.state]
            self.current_frame_index = (self.current_frame_index + 1) % len(current_animation_frames)
            self.update_sprite()
        self.last_state = self.state

    def update_movement(self):
        """Verifica as teclas, move o herói e define o estado de animação."""
        is_moving = False

        if keyboard.left: # type: ignore
            self.x -= self.speed
            self.direction = 'left'
            is_moving = True
        elif keyboard.right: # type: ignore
            self.x += self.speed
            self.direction = 'right'
            is_moving = True
        elif keyboard.up: # type: ignore
            self.y -= self.speed
            self.direction = 'up'
            is_moving = True
        elif keyboard.down: # type: ignore
            self.y += self.speed
            self.direction = 'down'
            is_moving = True

        if self.left < 0: self.left = 0
        if self.right > WIDTH: self.right = WIDTH
        if self.top < 0: self.top = 0
        if self.bottom > HEIGHT: self.bottom = HEIGHT

        if is_moving:
            self.state = 'walk_' + self.direction
        else:
            self.state = 'idle'

def spawn_hero(actor=None, image: str=None):
    """Encontra uma posição inicial segura para o herói."""
    test_actor = Actor('tile_0000', topleft=(0, 0)) # type: ignore
    test_actor.width = 30
    test_actor.height = 30

    rand_x = random.randint(TILE_SIZE, WIDTH - TILE_SIZE)
    rand_y = random.randint(TILE_SIZE, HEIGHT - TILE_SIZE)

    test_actor.center = (rand_x, rand_y)

    print(f"Posição segura encontrada: ({rand_x}, {rand_y})")
    return actor(image, (rand_x, rand_y))

hero = spawn_hero(Player, 'hero')


# --- Criando os Monstros ---
class Monster(Actor): # type: ignore
    def __init__(self, spritesheet_name, initial_pos):
        super().__init__(spritesheet_name, initial_pos)

        temp_actor = Actor(spritesheet_name) # type: ignore
        self.sprite_sheet_surface = temp_actor._surf

        frame_w, frame_h = 16, 17
        self.animations = {
            'idle': self.load_animation_frames(40, 42, frame_w, frame_h, 6),
            'walk_right': self.load_animation_frames(40, frame_h + 42 + 79, frame_w, frame_h, 8),
            'walk_up': self.load_animation_frames(40, frame_h + 42 + 79, frame_w, frame_h, 8),
            'walk_left': self.load_animation_frames(40, 618, frame_w, frame_h, 4),
            'walk_down': self.load_animation_frames(40, frame_h + 42 + 79, frame_w, frame_h, 8),
        }

        self.state = 'idle'
        self.last_state = 'idle'
        self.direction = 'down'

        self.speed = 1
        self.patrol_timer = random.randint(60, 120)

        # --- Variáveis de Animação ---
        self.current_frame_index = 0
        self.animation_timer = 0
        self.update_sprite()
        self._update_pos()

    def load_animation_frames(self, x_start, y_start, frame_width, frame_height, num_frames):
        """Recorta frames do spritesheet."""
        frames = []
        for i in range(num_frames):
            x = x_start + (i * frame_width) + (80 * i)
            y = y_start
            frame_rect = Rect(x, y, frame_width, frame_height)
            frame_image = self.sprite_sheet_surface.subsurface(frame_rect)
            frames.append(frame_image)
        return frames

    def update_sprite(self):
        """Atualiza a imagem do ator com base no estado e frame atuais."""
        if self.state not in self.animations:
            self.state = 'idle'

        current_animation_frames = self.animations[self.state]
        self._surf = current_animation_frames[self.current_frame_index]

    def animate(self):
        """Controla o tempo e a troca de frames."""
        if self.state != self.last_state:
            self.current_frame_index = 0
            self.animation_timer = 0

        self.animation_timer += 1
        if self.animation_timer >= ANIMATION_SPEED:
            self.animation_timer = 0

            if self.state not in self.animations:
                self.state = 'idle'

            current_animation_frames = self.animations[self.state]
            self.current_frame_index = (self.current_frame_index + 1) % len(current_animation_frames)
            self.update_sprite()

        self.last_state = self.state

    def choose_new_direction(self):
        """Sorteia uma nova direção e reseta o timer."""

        self.direction = random.choice(['up', 'down', 'left', 'right', 'idle'])
        self.patrol_timer = random.randint(60, 120)

    def update_patrol(self):
        """IA simples: patrulha com pausas."""
        old_pos = self.pos

        self.patrol_timer -= 1
        if self.patrol_timer <= 0:
            self.choose_new_direction()

        if self.direction == 'idle':
            self.state = 'idle'
        else:
            self.state = 'walk_' + self.direction
            if self.direction == 'left': self.x -= self.speed
            elif self.direction == 'right': self.x += self.speed
            elif self.direction == 'up': self.y -= self.speed
            elif self.direction == 'down': self.y += self.speed

        if self.left < 0 or self.right > WIDTH or self.top < 0 or self.bottom > HEIGHT:
            self.pos = old_pos
            self.choose_new_direction()

def spawn_monster(actor=None, image: str = None, hero_pos=None):
    """Encontra uma posição inicial segura (sem colisão) para o monstro."""
    test_actor = Actor('tile_0000', topleft=(0, 0))  # type: ignore
    test_actor.width = 30
    test_actor.height = 30

    for _ in range(1000):
        rand_x = random.randint(500, WIDTH - TILE_SIZE)
        rand_y = random.randint(400, HEIGHT - TILE_SIZE)

        test_actor.center = (rand_x, rand_y)

        if hero_pos is not None:
            hero_rect = Rect(hero_pos[0] - 15, hero_pos[1] - 15, 30, 30)
            if test_actor.colliderect(hero_rect):
                continue

        print(f"Monstro spawnado em: ({rand_x}, {rand_y})")
        return actor(image, (rand_x, rand_y))

    print("Failsafe: criando monstro em (0, 0)")
    return actor(image, (0, 0))

def reset_game():
    global hero, monsters
    hero = spawn_hero(Player, 'hero')

    monsters = []
    for _ in range(100):
        monster = spawn_monster(Monster, 'monster', hero_pos=hero.pos)
        monsters.append(monster)

monsters = []

for _ in range(100):
    monster = spawn_monster(Monster, 'monster') # type: ignore
    monsters.append(monster)


# --- Música e Sons ---
music.play('musicbackground') # type: ignore


def draw():
    """Desenha tudo na tela, dependendo do estado do jogo."""
    screen.clear() # type: ignore
    screen.fill((50, 50, 80))  # type: ignore

    if game_state == 'menu':
        draw_menu()
    elif game_state == 'playing':
        draw_game()

def draw_menu():
    """Desenha todos os elementos do menu."""
    screen.draw.text( # type: ignore
        "Fuja!",
        center=(WIDTH / 2, 100),
        fontsize=60,
        color="white"
    )

    start_button.draw()
    sound_button.draw()
    exit_button.draw()

def create_background():
    """Desenha o chão de grama em toda a tela."""
    for x in range(0, WIDTH, TILE_SIZE):
        for y in range(0, HEIGHT, TILE_SIZE):
            screen.blit('tile_0000', (x, y)) # type: ignore


def draw_game():
    """Esta função irá desenhar os elementos do jogo principal."""
    create_background()

    screen.draw.text( # type: ignore
        "O Jogo Começou! (Pressione ESC para voltar ao menu)",
        center=(WIDTH - 180, 10),
        fontsize=15,
        color="white"
    )

    hero.draw()

    for monster in monsters:
        monster.draw()

def update():
    """Atualiza a lógica do jogo."""
    global is_music_on, game_state

    if game_state == 'playing':
        hero.update_movement()
        hero.animate()


        for monster in monsters:
            monster.update_patrol()
            monster.animate()

        if hero.collidelist(monsters) != -1:
            print("GAME OVER - Você foi pego!")
            game_state = 'menu'

    if is_music_on and not music.is_playing('musicbackground'): # type: ignore
        music.unpause() # type: ignore
    elif not is_music_on:
        music.pause() # type: ignore

# --- Funções de Eventos (Hooks) ---
def on_mouse_down(pos):
    """
    Função especial do Pygame Zero chamada quando um botão do mouse é pressionado.
    'pos' é uma tupla com as coordenadas (x, y) do clique.
    """
    global game_state, is_music_on

    if game_state == 'menu':
        if start_button.collidepoint(pos):
            print("Botão 'Começar Jogo' clicado!")
            sounds.buttonclick.play() # type: ignore
            reset_game()
            game_state = 'playing'

        elif sound_button.collidepoint(pos):
            print("Botão 'Música/Sons' clicado!")
            sounds.buttonclick.play() # type: ignore
            is_music_on = not is_music_on

            if is_music_on:
                sound_button.image = 'sound'
            else:
                sound_button.image = 'mute'

        elif exit_button.collidepoint(pos):
            print("Botão 'Saída' clicado!")
            quit()

def on_key_down(key):
    """Função chamada quando uma tecla é pressionada."""
    global game_state

    if key == keys.ESCAPE and game_state == 'playing': # type: ignore
        game_state = 'menu'

pgzrun.go()
from pygame import *
from random import randint
from time import sleep

LEBAR, TINGGI = 800, 600
window = display.set_mode((LEBAR, TINGGI))
display.set_caption("Gallop On!")
bg = transform.scale(image.load('VillageBG.png'), (LEBAR, TINGGI))
 
#Stuff
mixer.init()
mixer.music.load('Oblivion.mp3')
mixer.music.set_volume(0.05)
mixer.music.play(-1)

stagger = mixer.Sound('Stagger.mp3')
stagger.set_volume(0.05)

gravity = 0.9

#FPS
clock = time.Clock()
FPS = 120

#Score board
skor = 0

#Class
class GameSprite(sprite.Sprite):
    def __init__(self, img, img_alt1, img_alt2, x, y, w, h):
        super().__init__()
        self.image = transform.scale(image.load(img), (w, h))  
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
        
class Hero(GameSprite):
    def __init__(self, img, img_alt1, img_alt2, x, y, w, h):
        super().__init__(img, img_alt1, img_alt2, x, y, w, h)
        self.vel_y = 1
        self.on_ground = False
        self.jump_pwr = 17
        self.run_sprite = transform.scale(image.load(img), (w, h))
        self.jump_sprite = transform.scale(image.load(img_alt1), (w, h))
        self.hurt_sprite = transform.scale(image.load(img_alt2), (w-10, h+20))
        
    def update(self):
        keys = key.get_pressed()
        if keys [K_SPACE] and self.on_ground:
            self.vel_y -= self.jump_pwr
            self.on_ground = False
        
        self.vel_y += gravity
        self.rect.y += self.vel_y
        self.sprite_state = 1
        
        if self.rect.bottom >= TINGGI - 60:
            self.rect.bottom = TINGGI - 60
            self.vel_y = 0
            self.on_ground = True
            
        if self.on_ground == True:
            self.sprite_statestate = 1
        elif self.on_ground == False:
            self.sprite_state = 2
        
        if self.sprite_state == 1:
            self.image = self.run_sprite
        elif self.sprite_state == 2:
            self.image = self.jump_sprite
            
    def hurt_state(self):
        self.image = self.hurt_sprite     
        
class Villain(GameSprite):  
    def __init__(self, img, img_alt1, img_alt2, x, y, w, h):
        super().__init__(img, img_alt1, img_alt2, x, y, w, h)
        self.speed = randint(8, 9)
        
    def update(self):
        global skor
        self.rect.x -= self.speed
        if self.rect.x < -50:
            self.rect.x = 800
            self.speed = randint(8, 9)
            skor += 1
        
#Membuat aset
player = Hero('AutismCreatureMove.webp', 'AutismCreatureEvade.webp', 'AutismCreatureHurt.png',100, TINGGI - 60, 150, 100)
enemy1 = Villain('bloodbag1.webp', '', '', 600, TINGGI - 150, 50, 85)

font.init()
font1 = font.SysFont('Excelsior Sans', 36)
font2 = font.SysFont('Excelsior Sans', 62)
papan_skor = font1.render((f'Skor: {skor}'), True, (168, 125, 39))
lose_msg = font2.render('Try Again!', True, (168, 125, 39))

#Loop game
run = True
stop = False
while run:
    clock.tick(120)

    #Mendeteksi event
    for e in event.get():
        if e.type == QUIT:
            run = False
            
    #Meletakkan Aset dan Objek
    if stop != True:
        papan_skor = font1.render((f'Skor: {skor}'), True, (168, 125, 39))  
           
        if sprite.collide_mask(player, enemy1):
            player.hurt_state()
            stagger.play(0)
            mixer_music.fadeout(2500)
            stop = True
        
        window.blit(bg, (0,0))
        window.blit(papan_skor, (50,100))
        player.reset()
        enemy1.reset()
        
        player.update()
        enemy1.update()
    
    if stop == True:
            window.blit(lose_msg, (100, 300))
            keys = key.get_pressed()
            if keys[K_SPACE]:
                stop = False
                enemy1.rect.x = 810
                skor = 0
                mixer_music.play(-1)
    
    display.update()
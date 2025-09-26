import pygame
pygame.init()

scene_lebar = 600
scene_tinggi = 400
scene_juduk = "fing fong:P"
gambar_bakgron = "bck.jpeg"
gambar_bola = "asow.png"
gambar_p1 = "asoy.png"
gambar_p2 = "cihuy.png"
musik_bakgron = ""
GAME_ON = True
GAME_over = False

#scene
scene= pygame.display.set_mode((scene_lebar,  scene_tinggi))
pygame.display.set_caption(scene_juduk)
background = pygame.transform.scale(pygame.image.load(gambar_bakgron),(scene_lebar, scene_tinggi))

# tambah kelas untuk sprite
class GameSprite(pygame.sprite.Sprite):
    def __init__(self, gambar, x, y, lebar, tinggi, cepat):
        super().__init__()
        self.lebar = lebar
        self.tinggi = tinggi
        self.gambar = pygame.transform.scale(pygame.image.load(gambar),
            (self.lebar, self.tinggi))
        self.rect = self.gambar.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.cepat = cepat
    def tampilkan(self):
        scene.blit(self.gambar, (self.rect.x, self.rect.y))
class pemain(GameSprite):
    def gerak_p1(self):
        TOMBOL = pygame.key.get_pressed()
        if TOMBOL[pygame.k_a]:
            self.rect.y -= self.cepat
        if TOMBOL[pygame.K_d]:
            self.rect.y += self.cepat   
    def gerak_p2(self):
        TOMBOL = pygame.key.get_pressed()
        if TOMBOL[pygame.k_a]:
            self.rect.y -= self.cepat
        if TOMBOL[pygame.K_d]:
            self.rect.y += self.cepat   

#objeksprite
p1 = pemain(gambar_p1, 50, 50, 50, 100, 20)
p2 = pemain(gambar_p2, 50, 50, 50, 100, 20)

##gameloop
FPS = pygame.time.clock()
while GAME_ON:
    ###
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            GAME_ON = False
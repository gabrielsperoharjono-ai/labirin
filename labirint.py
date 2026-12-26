from pygame import *
window = display.set_mode((700, 500))
back = (199,210,233)
display.set_caption('Labirin')
run = True

class GameSprite(sprite.Sprite):
    def __init__(self,picture,w,h,x,y): 
        super().__init__()
        self.image =transform.scale(image.load(picture),(w, h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def render(self):
        window.blit(self.image,(self.rect.x,self.rect.y))

class Player(GameSprite):
    def __init__(self, picture,w,h,x,y, x_speed,y_speed): 
        GameSprite.__init__(self, picture,w,h,x,y)
        self.x_speed = x_speed
        self.y_speed = y_speed
    def update(self):
        self.rect.x += self.x_speed
        self.rect.y += self.y_speed

class Enemy(GameSprite):
    arah = 'kanan'
    def __init__(self, picture,w,h,x,y,speed):
        GameSprite.__init__(self, picture,w,h,x,y,)
        self.speed = speed

    def update(self):
        if self.arah == 'kanan':
            self.rect.x += self.speed
        else :
            self.rect.x -= self.speed
        if self.rect.x >= 620:
            self.arah = 'kiri'
        if self.rect.x <= 10:
            self.arah = 'kanan'


wall_1 = GameSprite('platform2_v.png',80,350,200,150)
wall_2 = GameSprite('platform2.png',300,80,263,250)
goal = GameSprite('pac-1.png',80,80,300,350)
hero = Player('hero.png',80,80,100,200,0,0)
enemy = Enemy('cyborg.png',80,80,0,0,5)
enemy1 = Enemy('cyborg.png',80,80,0,80,5)
game_over = GameSprite('game-over_1.png',700,500,0,0)
win = GameSprite('thumb.jpg',700,500,0,0)

finish = False

monster = sprite.Group()
monster.add(enemy)
monster.add(enemy1)

while run:
    time.delay(20)
    window.fill(back)
    for e in event.get():
        if e.type == QUIT:
            run = False
    
        elif e.type == KEYDOWN:
            if e.key == K_d:
                hero.x_speed = 10
            if e.key == K_s:
                hero.y_speed = 10
            if e.key == K_a:
                hero.x_speed = -10
            if e.key == K_w:
                hero.y_speed = -10
        elif e.type == KEYUP:
            if e.key == K_d:
                hero.x_speed = 0
            if e.key == K_s:
                hero.y_speed = 0
            if e.key == K_a:
                hero.x_speed = 0
            if e.key == K_w:
                hero.y_speed = 0

    if not finish:
        wall_1.render()
        wall_2.render()
        goal.render()
        hero.render()
        hero.update()
        monster.draw(window)
        monster.update()
        
    if sprite.collide_rect(hero,wall_1):
        game_over.render()
        finish = True

    if sprite.collide_rect(hero,wall_2):
        game_over.render()
        finish = True


    if sprite.collide_rect(hero,goal):
        win.render()
        finish = True

    if sprite.spritecollide(hero,monster,False):
        game_over.render()
        finish = True


    display.update()





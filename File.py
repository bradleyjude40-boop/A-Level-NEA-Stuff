import random, math, sys, pygame, pygame.freetype, os

width=1920
height=1080
w=320
h=180
ran=30
stdheight=100
grid = [[100 for i in range(h+1)] for j in range(w+1)]
obsgrid = [["null" for i in range(h+1)] for j in range(w+1)]
gridhealth=[[0 for i in range(h+1)] for j in range(w+1)]
dropgrid = [[0 for i in range(h+1)] for j in range((w+1))]
craftgrid = [[0 for i in range (3)] for j in range(3)]
croplist=[]
location=[100,100]
ui="Home"
uichange=False
hand =[0,0]

obsdict={
    "Tree":{"health":12,
            "tool":"axe",
            "toughness":0,
            "drops":("sapling","log"),
            "colour":(130,75,0),
            "transparent":False
            },
    "Rock":{"health":20,   
            "tool":"pickaxe",
            "toughness":1,
            "drops":(0,"stone"),
            "colour":(175,175,175),
            "transparent":False
            },
    "Water":{"health":1,   
            "tool":"bucket",
            "toughness":0,
            "drops":(0,"bucket of water"),
            "colour":(10,10,180),
            "transparent":True,
            "slow":True
            },
}

itemdict={
    "axe":  {"health":100,
            "class":"axe",
            "toughness":1,
            "sprite":pygame.image.load(os.path.join('sprites', 'Axe.png')),
            "placeable":False,
            "edible":False,
            },
    "pickaxe":{"health":100,
            "class":"pickaxe",
            "toughness":1,
            "sprite":pygame.image.load(os.path.join('sprites', 'Pickaxe.png')),
            "placeable":False,
            "edible":False,
            },
    "stone":{"health":0,
            "class":"none",
            "toughness":1,
            "sprite":pygame.image.load(os.path.join('sprites', 'Stone.png')),
            "placeable":True,
            "type":"block",
            "edible":False,
            },
    "log":{"health":0,
            "class":"none",
            "toughness":0,
            "sprite":pygame.image.load(os.path.join('sprites', 'Log.png')),
            "placeable":True,
            "type":"block",
            "edible":False,
            },
    "sapling":{"health":0,
            "class":"none",
            "toughness":0,
            "sprite":pygame.image.load(os.path.join('sprites', 'Sapling0.png')),
            "placeable":True,
            "type":"crop",
            "edible":False,
            },
    "food":{"health":0,
            "class":"none",
            "toughness":1,
            "sprite":pygame.image.load(os.path.join('sprites', 'Stone.png')),
            "placeable":False,
            "edible":True,
            "attribute":1,
            },
    "stick":{"health":0,
            "class":"none",
            "toughness":0,
            "sprite":pygame.image.load(os.path.join('sprites', 'Stick.png')),
            "placeable":False,
            "edible":False,
            },
}

craftdict={
    "axe":[['stone','stone',0],['stone','stick','stick'],[0,0,0]],
    "pickaxe":[['stone',0,0],['stone','stick','stick'],['stone',0,0]],
    "stick":[[0,0,0],[0,'log','log'],[0,0,0]]
}

cropdict={
    "sapling0": {"lifespan":1000,
                "stage":0,
                "sprite":pygame.image.load(os.path.join('sprites', 'Sapling0.png')),
                "nextstage":"sapling1"
                },
    "sapling1": {"lifespan":1000,
                "stage":1,
                "sprite":pygame.image.load(os.path.join('sprites', 'Sapling1.png')),
                "nextstage":"grown"
                }
}

def heights(ran, stdheight):
    x1=random.randint(-ran,ran)
    x2=random.randint(-ran,ran)
    x=x1+x2
    height=stdheight+x
    return height
    
# i = current x position, j = current y position, stdheight = height before change
def make(i,j,ran,stdheight,comp): 
    tempx=100
    tempy=100

    if j>=1:
            tempy=grid[i][j-1] #if the grid position is against the top then it will use 100 as the tempy value, if not it will use the position above it

    if comp:    #if generating from the second direction
        if i<w:
            tempx=grid[i+1][j]  #position to the right
        if abs(tempx-tempy)>ran/1.5:    # checks difference between positions of right and above, if difference is more than 10 then it takes the average
            height=(tempx+tempy)/2
            grid[i][j]=math.ceil(height)
    else:   #if generating from the first direction
        if i>=1: 
            tempx=grid[i-1][j]  #position to the left
        if abs(tempx-tempy)>ran/3:  # checks difference between positions of left and above, if difference is more than 5 then it takes the average
            height=(tempx+tempy)/2
            grid[i][j]=math.ceil(height)

    height=heights(ran,stdheight)
    if comp:    
        while abs(tempx-height)>ran/6 or abs(tempy-height)>ran/6:   #repeats if too far away from either right or above
           height=heights(ran,stdheight)
    else:
        while abs(tempx-height)>ran/4 or abs(tempy-height)>ran/4:   #repeats if too far away from either left or above
               height=heights(ran,stdheight)
    grid[i][j]=height

def gen(h,w,ran,stdheight, grid):   #generates comparing to left and above
    for j in range(0,h):
        for i in range(0,w):
            make(i,j,ran,stdheight, False)
        pygame.display.update()
    gen2(h,w,ran, grid, obsgrid)
    return grid

def gen2(h,w,ran,grid,obsgrid):        #generates comparing to right and above after the first gen function
    for j in range(0,h):
        for i in range(w,0,-1):
            height=grid[i][j]
            make(i,j,ran,height, True)  
        
        pygame.display.update()
    for i in grid:
        print
    obsgrid = obstructions(h,w,obsgrid)
    return grid

def obstructions(h,w,obsgrid):  # introduces obstacles, currently only trees
    for i in range(0,int(math.ceil(math.sqrt(w*h)))):   # a number of trees 
        a=random.randint(1,w-1)
        b=random.randint(1,h-1)
        obsgrid[a][b]="Tree"
        gridhealth[a][b]=obsdict["Tree"]['health']

    for i in range(0,int(math.ceil(math.sqrt(w*h)/2))):   # a number of rocks 
        a=random.randint(1,w-1)
        b=random.randint(1,h-1)
        obsgrid[a][b]="Rock"
        gridhealth[a][b]=obsdict["Rock"]['health']
    
    for i in range(0,2):
        a=random.randint(5,w-5)
        b=random.randint(5,h-5)
        for z in range(-1,2):
            for x in range(-1,2):
                obsgrid[a+z][b+x]="Rock"
                gridhealth[a+z][b+x]=obsdict["Rock"]['health']
    start=random.randint(40,100)
    for i in range(0,2):
        location=start
        for q in range(0,w):
            location+=random.randint(-1,1)
            location+=random.randint(-1,1)
            if location>h-2:
                location=h-2
            if location<1:
                location=1
            for v in range(-2,3):
                obsgrid[q][location+v]="Water"
                gridhealth[q][location+v]=obsdict["Water"]['health']

            

def toolcheck(obstacle):
    if obstacle=="null":
        pygame.display.update()
        return False
    elif inhand == "null" or inhand == 0:
        GAME_FONT.render_to(screen, (700, 500), "You need a different tool", (255,255,255))
        pygame.display.update()
        return False
    elif obsdict[obstacle]['tool']==itemdict[inhand]['class'] and obsdict[obstacle]['toughness']<=itemdict[inhand]['toughness']:
        pygame.display.update()
        return True
    else:
        GAME_FONT.render_to(screen, (700, 500), "You need a different tool", (255,255,255))
        pygame.display.update()
        return False

keydetection=[f"{x}" for x in range(1,10)]
keydetection.append("0")
keydetection.append("-")
keydetection.append("=")


class Player:

    def __init__(self,vel,posx,posy,facing,inventory,health,hunger):
        self.vel=vel
        self.posx=posx
        self.posy=posy
        self.facing=facing
        self.inventory=inventory
        self.image=pygame.Surface((30,30))
        self.image.fill((150,75,0))
        self.rect=self.image.get_rect()
        self.health=health
        self.hunger=hunger

    def movement(self):
        keys=pygame.key.get_pressed()
        if (keys[pygame.K_w] or keys[pygame.K_UP]):
            self.facing = "up"
            if gridhealth[(self.posx)//3+1][(self.posy-1)//3]<=0 and gridhealth[(self.posx+2)//3+1][(self.posy-1)//3]<=0:
                self.posy-=self.vel
                person.hunger-=1
        if (keys[pygame.K_s] or keys[pygame.K_DOWN]):
            self.facing = "down"
            if gridhealth[(self.posx)//3+1][(self.posy)//3+1]<=0 and gridhealth[(self.posx+2)//3+1][(self.posy)//3+1]<=0:
                self.posy+=self.vel
                person.hunger-=1
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]):
            self.facing = "left"
            if gridhealth[(self.posx+2)//3][(self.posy+2)//3]<=0 and gridhealth[(self.posx+2)//3][(self.posy)//3]<=0:
                self.posx-=self.vel
                person.hunger-=1
        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]):
            self.facing = "right"
            if gridhealth[(self.posx)//3+2][(self.posy+2)//3]<=0 and gridhealth[(self.posx)//3+2][(self.posy)//3]<=0:
                self.posx+=self.vel
                person.hunger-=1
        
        if self.posx<0:
            self.posx=0
        elif self.posx>865:
            self.posx=865
        if self.posy<0:
            self.posy=0
        elif self.posy>490:
            self.posy=490
        picked = False
        
        for q in range(0,2):
            for r in range(0,2):
                checkposx=(self.posx+q)//3+1
                checkposy=(self.posy+r)//3
                if dropgrid[(checkposx)][(checkposy)]!=0:
                    for j in range(0,3):   
                        for i in range(0,12):
                            if self.inventory[j][i] == 0:
                                self.inventory[j][i]=dropgrid[checkposx][checkposy]
                                dropgrid[checkposx][checkposy]=0
                                picked=True
                            if picked==True:    
                                break
                    if picked==True:
                            break
                if picked==True:
                        break
        self.rect.center=self.posx,self.posy
        return self.facing
    
    def interact(self):
        if obsgrid[self.posx//3+2][self.posy//3]!=0 and self.facing=="right":
            currentobstaclelocation=(self.posx//3+2,self.posy//3)
        elif obsgrid[self.posx//3][self.posy//3]!=0 and self.facing=="left":
            currentobstaclelocation=(self.posx//3,self.posy//3)
        elif obsgrid[self.posx//3+1][self.posy//3+1]!=0 and self.facing=="down":
            currentobstaclelocation=(self.posx//3+1,self.posy//3+1)
        elif obsgrid[self.posx//3+1][self.posy//3-1]!=0 and self.facing=="up":
            currentobstaclelocation=(self.posx//3+1,self.posy//3-1)
        else:
            currentobstaclelocation=(-1,-1)
        if currentobstaclelocation!=(-1,-1):
            if pygame.mouse.get_pressed()[0] and toolcheck(obsgrid[currentobstaclelocation[0]][currentobstaclelocation[1]]):
                gridhealth[currentobstaclelocation[0]][currentobstaclelocation[1]]-=1
                person.hunger-=10
                if gridhealth[currentobstaclelocation[0]][currentobstaclelocation[1]]<=0:
                    gridhealth[currentobstaclelocation[0]][currentobstaclelocation[1]]=0
                    drops(currentobstaclelocation, obsgrid, obsdict,dropgrid)
                    obsgrid[currentobstaclelocation[0]][currentobstaclelocation[1]]="null"
        global inhand
        if inhand!=0:
            if pygame.mouse.get_pressed()[0] and itemdict[inhand]["edible"]:
                self.health+=5
                self.inventory[hand[0]][hand[1]]=0
                if self.health>=100: 
                    self.health==100
                if self.health<=0:
                    self.health=0

                if itemdict[inhand]["attribute"]==1:
                    person.vel+=1
                inhand=self.inventory[hand[0]][hand[1]]
    
    def swap(self,keys,gridposx,gridposy):
        for i in keydetection:
            if keys[pygame.key.key_code(f"{i}")]:
                pos=keydetection.index(i)
        
                placeholder=self.inventory[0][pos]
                self.inventory[0][pos]=craftgrid[gridposx][gridposy]
                craftgrid[gridposx][gridposy]=placeholder
    
    def place(place):
        if itemdict[inhand]["placeable"]==True:
            croplist.append(Grow())

class Button(pygame.sprite.Sprite):
    
    def __init__(self,x,y,width,height,text,colour=(0,0,0)):
        super().__init__()
        self.x=x
        self.y=y
        self.width=width
        self.height=height
        self.text=text
        self.image = pygame.Surface((width,height))
        self.image.fill(colour)
        self.rect=self.image.get_rect()
        self.rect.center = x,y

    def display(self):
        print("₰")
    

class Grow:

    def __init__(self,lifespan,space,stage,condition,crop,posx,posy):
        self.lifespan=lifespan
        self.space=space
        self.stage=stage
        self.condition=condition
        self.crop=crop
        self.posx=posx
        self.posy=posy

    def plant(self,obsgrid):
        adjacent=False
        for i in range(-2,3):
            for j in range(-2,3):
                if obsgrid[self.posx+i][self.posy+j]=="Water":
                    adjacent=True
        if self.space==True and adjacent==True:
            obsgrid[self.posx][self.posy]==self.crop
            croplist.append(self.crop)
    
    def growing(self):
        for i in croplist:
            croplist[i][1]-=1
            if croplist[i][1]==0:
                Grow.stageup(i)
    
    def stageup(self,i):
        nexstage=cropdict[i]["nextstage"]
        croplist[i][0]=Grow()



# ₰ 


def showworld():    #displaying the world in all 9 zones
    if 93<person.posx<=w*3-192 and 48<person.posy<=h*3-108: #centre
        for i in range(0,65):
            for j in range(0,37):
                a=person.posx//3+i-30
                b=person.posy//3+j-16
                maplocation=[i*size-person.posx%3*10,j*size-person.posy%3*10]
                personlocation=((31*size),(16*size))
                display(a,b,maplocation)
        
    
    elif person.posx<=93:   #left collumn
        
        if person.posy<48:  # top left
            for i in range(0,65):
                for j in range(0,37):
                    a=90//3+i-30
                    b=48//3+j-16
                    maplocation=[i*size-90%3*10-30,j*size-48%3*10]
                    personlocation=(person.posx*size/3), (person.posy*size/3)
                    display(a,b,maplocation)   


        elif person.posy>=h*3-108:  # bottom left
            for i in range(0,65):
                for j in range(0,37):
                    a=i
                    b=h+j-52
                    maplocation=[i*size-90%3*10-30,j*size-48%3*10-10]
                    personlocation=(person.posx*size/3),(person.posy*size/3-3850)
                    display(a,b,maplocation)   

        else:   # middle left
            for i in range(0,65):
                for j in range(0,37):
                    a=i
                    b=person.posy//3+j-16
                    maplocation=[i*size-90%3*10-30,j*size-person.posy%3*10]
                    personlocation=(person.posx*size/3), (16*size)
                    display(a,b,maplocation)   

            
    elif person.posx>w*3-192: # right collumn

        if person.posy<48: #top right
            for i in range(0,65):
                for j in range(0,37):
                    a=(w*3-192)//3+i-30
                    b=48//3+j-16
                    maplocation=[i*size-90%3*10-10,j*size-48%3*10]
                    personlocation=(person.posx*size/3-6760), (person.posy*size/3)
                    display(a,b,maplocation)   

        elif person.posy>h*3-108:   # bottom right
            for i in range(0,65):
                for j in range(0,37):
                    a=(w*3-192)//3+i-30
                    b=(h*3)//3+j-52
                    maplocation=[i*size-90%3*10-10,j*size-48%3*10-10]
                    personlocation=(person.posx*size/3-6760), (person.posy*size/3-3850)
                    display(a,b,maplocation)   

        else:   # middle right
            for i in range(0,65):
                for j in range(0,37):
                    a=(w*3-192)//3+i-30
                    b=person.posy//3+j-16
                    maplocation=[i*size-93%3*10-10,j*size-person.posy%3*10]
                    personlocation=(person.posx*10-6760), (16*size)
                    display(a,b,maplocation)   

    elif person.posy<=48:   #top middle
        for i in range(0,65):
            for j in range(0,37):
                a=person.posx//3+i-30
                b=48//3+j-16
                maplocation=[i*size-person.posx%3*10,j*size-48%3*10]
                personlocation=(31*size), (person.posy*size/3)
                display(a,b,maplocation)   
        
    elif person.posy>h*3-108:   # bottom middle
        for i in range(0,65):
            for j in range(0,37):
                a=person.posx//3+i-30
                b=(h*3)//3+j-52
                maplocation=[i*size-person.posx%3*10,j*size-48%3*10-10]
                personlocation=(31*size), (person.posy*size/3-3850)
                display(a,b,maplocation)   
                

    pygame.draw.rect(screen,(0,0,0), pygame.Rect(personlocation[0],personlocation[1],size,size))
    
def display(a,b,maplocation):
    c=obsgrid[a][b]
    d=grid[a][b]
    match c:
        case "null":
            pygame.draw.rect(screen,(0,d,0),pygame.Rect(maplocation[0],maplocation[1],size,size))
        case _:
            pygame.draw.rect(screen,obsdict[c]["colour"],pygame.Rect(maplocation[0],maplocation[1],size,size))
    if dropgrid[a][b]!=0:
        screen.blit(itemdict[dropgrid[a][b]]["sprite"],(maplocation[0],maplocation[1],20,20))
        
def drops(currentobstaclelocation, obsgrid, obsdict,dropgrid):    #where obstacles are broken and dropped on the floor 
    for z in range (0, len(obsdict[obsgrid[currentobstaclelocation[0]][currentobstaclelocation[1]]]["drops"])):
        a, b = -1, -1
        if dropgrid[currentobstaclelocation[0]][currentobstaclelocation[1]]==0:
            dropgrid[currentobstaclelocation[0]][currentobstaclelocation[1]] = obsdict[obsgrid[currentobstaclelocation[0]][currentobstaclelocation[1]]]["drops"][z]
        else:
            while dropgrid[currentobstaclelocation[0]+a][currentobstaclelocation[1]+b]!=0:
                b+=1
                if b==2:
                    b=-1
                    a+=1
                if a==2:
                    break
            dropgrid[currentobstaclelocation[0]+a][currentobstaclelocation[1]+b] = obsdict[obsgrid[currentobstaclelocation[0]][currentobstaclelocation[1]]]["drops"][z]

def loadgrid():
    with open("saves.txt","r") as file:
        for lineno, line in enumerate(file):
            line=line.strip("\n")
            if 58101>lineno :
                lineint=int(line)
                grid[(lineno)//181][lineno%181]=lineint
            elif 116202>lineno:
                obsgrid[(lineno)//181-321][lineno%181]=line
            elif 174303>lineno:
                lineint=int(line)
                dropgrid[(lineno)//181-642][lineno%181]=lineint

def worldUI():
    for i in range(0,12):
        if hand[0]!=0 or hand[1]!=i:    
            pygame.draw.rect(screen,(150,150,150), pygame.Rect(420+i*90,10,90,90))
        else:
            pygame.draw.rect(screen,(200,200,200), pygame.Rect(420+i*90,10,90,90))
        if person.inventory[0][i]in itemdict:
            screen.blit(pygame.transform.scale((itemdict[person.inventory[0][i]]["sprite"]),(80,80)),(425+i*90,15,80,80))
    
    pygame.draw.rect(screen,(100,100,100),pygame.Rect(8,10,34,204))
    pygame.draw.rect(screen,(100+person.health,0,0),pygame.Rect(10,12,30,person.health*2))
    pygame.draw.rect(screen,(100,100,100),pygame.Rect(58,10,34,204))
    pygame.draw.rect(screen,(140,80,40),pygame.Rect(60,12,30,person.hunger//50))


run=True

Clock=pygame.time.Clock()
FPS=60
screen=pygame.display.set_mode((width,height),pygame.RESIZABLE)
pygame.display.set_caption("wild")
temp=0
size=30

pygame.init()
GAME_FONT = pygame.freetype.Font("Roboto-Italic-VariableFont_wdth,wght.ttf", 20)
textlist=("return to game","save","quit to menu","New Game","Load Game")

button1=Button(width/2,height/2-50,100,50,textlist[3])
button2=Button(width/2,height/2+50,100,50,textlist[4])
menubuttons=pygame.sprite.Group(button1,button2)

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run=False

    match ui:

        case "Home":
            keys = pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE] and uichange==False:
                break
            (x,y)=pygame.mouse.get_pos()
            screen.fill((255,255,255))
            menubuttons.draw(screen)
            pygame.display.update()
            if pygame.mouse.get_pressed()[0] and 910<x<1010 and 515<y<565 or keys[pygame.K_SPACE]:
                pygame.draw.rect(screen,(0,0,0),pygame.Rect(0,0,width,height))
                ui="World"
                obsgrid = [["null" for i in range(h+1)] for j in range(w+1)]
                gridhealth=[[0 for i in range(h+1)] for j in range(w+1)]
                grid = gen(h,w,ran,stdheight, grid)
                person=Player(1, location[0],location[1],"right",[[0 for i in range (12)] for j in range(3)], 100, 10000)
                
                person.inventory[0][0]="axe"
                person.inventory[0][1]="pickaxe"
                person.inventory[0][11]="food"
                inhand=person.inventory[0][0]
            elif pygame.mouse.get_pressed()[0] and 910<x<1010 and 585<y<635:
                pygame.draw.rect(screen,(0,0,0),pygame.Rect(0,0,width,height))
                ui="World"
                loadgrid()
                

            if uichange:
                temp-=1
                if temp<=0:
                    uichange=False

        case "World":
            keys = pygame.key.get_pressed()
            if keys[pygame.K_k]:
                person.health-=1     
            if keys[pygame.K_ESCAPE] and uichange!=True:
                ui="esc"
            elif keys[pygame.K_e]:
                ui="inv"
            if keys[pygame.K_TAB] and temp==0:
                invsave=person.inventory[0]
                person.inventory[0]=person.inventory[1]
                person.inventory[1]=person.inventory[2]
                person.inventory[2]=invsave
                temp=10
            for i in keydetection:
                if keys[pygame.key.key_code(f"{i}")]:
                    inhand=person.inventory[0][keydetection.index(i)]
                    hand=[0,keydetection.index(i)]
            if pygame.mouse.get_pressed()[0] and itemdict[inhand]["placeable"]:
                if itemdict[inhand]["type"]=="crop"
            if person.health==0:
                pass
            person.movement()

            person.interact()
            
            showworld()
            worldUI()
            if temp>0:
                temp-=1
                if temp==0:
                    uichange=False

        case "inv":
            keys = pygame.key.get_pressed()
            (x,y)=pygame.mouse.get_pos()
            for j in range(0,12):
                for i in range(0,3):
                    if hand[0]!=i or hand[1]!=j:    
                        pygame.draw.rect(screen,(150,150,150), pygame.Rect(420+j*90,480+i*90,90,90))
                    else:
                        pygame.draw.rect(screen,(200,200,200), pygame.Rect(420+j*90,480+i*90,90,90))
                    if person.inventory[i][j]=="null":
                        pygame.draw.rect(screen,(00,00,00), pygame.Rect(425+j*90,485+i*90,80,80))
                    else:
                        if 425+j*90<x<505+j*90 and 485+i*90<y<565+i*90:
                            pygame.draw.rect(screen,(90,90,90), pygame.Rect(425+j*90,485+i*90,80,80))
                        else:
                            pygame.draw.rect(screen,(100,100,100), pygame.Rect(425+j*90,485+i*90,80,80))
                    if person.inventory[i][j]in itemdict:
                        screen.blit(pygame.transform.scale((itemdict[person.inventory[i][j]]["sprite"]),(80,80)),(425+j*90,485+i*90,80,80))

            for i in range(0,3):
                for j in range(0,3):
                    pygame.draw.rect(screen,(150,150,150), pygame.Rect(825+i*90,210+j*90,90,90))
                    pygame.draw.rect(screen,(100,100,100), pygame.Rect(830+i*90,215+j*90,80,80))
                    if craftgrid[i][j] in itemdict:
                        screen.blit(pygame.transform.scale((itemdict[craftgrid[i][j]]["sprite"]),(80,80)),(830+i*90,215+j*90,80,80))
                    if 830+i*90<x<830+(i+1)*90-10 and temp==0:
                        if 215+j*90<y<215+(j+1)*90-10:
                            gridposx=i
                            gridposy=j
                            person.swap(keys,gridposx,gridposy) 
                            temp=10
            pygame.draw.rect(screen,(150,150,150), pygame.Rect(1300,300,90,90))
            pygame.draw.rect(screen,(100,100,100), pygame.Rect(1305,305,80,80))
            for i in craftdict:
                if craftgrid==craftdict[i]:
                    screen.blit(pygame.transform.scale((itemdict[i])["sprite"],(80,80)),(1305,305,80,80))
                    if keys[pygame.K_SPACE]:
                        breaks=False
                        for j in range(0,3):
                            for q in range(0,12):
                                if person.inventory[j][q]==0:
                                    person.inventory[j][q]=i
                                    craftgrid=[[0 for i in range (3)] for j in range(3)]
                                    breaks=True
                                if breaks:
                                    break
                            if breaks:
                                break
            if temp!=0:
                temp-=1
                            
            if keys[pygame.K_ESCAPE]:
                ui="World"
                uichange=True
                temp=10
            
            if keys[pygame.K_TAB] and temp==0:
                invsave=person.inventory[0]
                person.inventory[0]=person.inventory[1]
                person.inventory[1]=person.inventory[2]
                person.inventory[2]=invsave
                temp=10

        case "esc":
            (x,y)=pygame.mouse.get_pos()
            for i in range(0,3):
                pygame.draw.rect(screen,(150,150,150), pygame.Rect(width/2-300,height/2-400+250*i,600,150))
                GAME_FONT.render_to(screen, (width/2-50,height/2-300+250*i), textlist[i], (255,255,255))
            if pygame.mouse.get_pressed()[0] and width/2-300<x<width/2+300 and height/2-400<y<height/2-250:
                ui="World"
            if pygame.mouse.get_pressed()[0] and width/2-300<x<width/2+300 and height/2-150<y<height/2:
                with open("saves.txt","w") as textfile:
                    for line in grid:
                        for item in line:
                            textfile.write(f"{item}\n")
                    for line in obsgrid:
                        for item in line:
                            textfile.write(f"{item}\n")
                    for line in dropgrid:
                        for item in line:
                            textfile.write(f"{item}\n")
                    textfile.write(f"{person.vel}\n")
                    textfile.write(f"{person.posx}\n")
                    textfile.write(f"{person.posy}\n")
                    textfile.write(f"{person.facing}\n")
                    for line in person.inventory:
                        for item in line:
                            textfile.write(f"{item}\n")
            if pygame.mouse.get_pressed()[0] and width/2-300<x<width/2+300 and height/2+100<y<height/2+250:
                ui="Home"
                uichange=True
                temp=10
    Clock.tick(FPS) 
    pygame.display.update() 
pygame.quit()
sys.exit()  
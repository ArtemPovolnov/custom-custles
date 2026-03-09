import tkinter as tk
import random
#import winsound
unitfield = tk.Tk()
unitfield.title('кк')
roads=[tk.PhotoImage(file='road L.png'), tk.PhotoImage(file='road -.png'),tk.PhotoImage(file='road i.png'),tk.PhotoImage(file='road ++.png'),tk.PhotoImage(file='road T.png')]
castles=[tk.PhotoImage(file='castle circle prt 4.png'),tk.PhotoImage(file='castle double prt 1.png'),tk.PhotoImage(file='castle triple prt 1.png'),tk.PhotoImage(file='castle tunnel prt 2.png'),tk.PhotoImage(file='castle square.png'),]
unitstextures=[tk.PhotoImage(file='common unit.png'),tk.PhotoImage(file='common unit frame.png')]
otter=[tk.PhotoImage(file='empty.png'),tk.PhotoImage(file='fog.png'),tk.PhotoImage(file='field.png'),tk.PhotoImage(file='arrow clock.png'),tk.PhotoImage(file='arrow up.png'),tk.PhotoImage(file='arrow right.png'),tk.PhotoImage(file='arrow down.png'),tk.PhotoImage(file='arrow left.png'),tk.PhotoImage(file='arrow speed.png'),tk.PhotoImage(file='arrow void.png'),tk.PhotoImage(file='arrow up unit.png'),tk.PhotoImage(file='arrow right unit.png'),tk.PhotoImage(file='arrow down unit.png'),tk.PhotoImage(file='arrow left unit.png'),tk.PhotoImage(file='arrow center unit.png') ,tk.PhotoImage(file='endoftheturn.png'),tk.PhotoImage(file='button +.png')  ]
tilebutton = tk.Button(image=otter[0],fg="#555555")
rotatebutton = tk.Button(image=otter[0],fg="#555555")
players,textures,world,ubuttons,interfacebuttons,invbuttons,=[],[],[],[],[],[]
keys=['<a>','<s>','<d>','<w>','<e>','<q>','<space>']
arrows=['<Left>','<Down>','<Right>','<Up>']
xshift,yshift,Nbuttons,turn,xgl,ygl,tilenum,G=0,0,0,0,'None','None',1,0
labelx = tk.Label(unitfield)
labely = tk.Label(unitfield)
labeltn = tk.Label(unitfield)
labely.place(x=20, y=3)
labelx.place(x=40, y=3)
labeltn.place(x=60,y=3)
namevar,moneyvar,scorevar=tk.StringVar(),tk.StringVar(),tk.StringVar()
namelabel=tk.Label(unitfield,textvariable=namevar)
moneylabel=tk.Label(unitfield,textvariable=moneyvar,fg='#999900')
scorelabel=tk.Label(unitfield,textvariable=scorevar)
def rotate_image(img, dir):
    w, h = img.width(), img.height()
    if dir in ['left', 'right']:
        newimg = tk.PhotoImage(width=h, height=w)
    if dir in ['360', 'up']:
        return (img)
    else: # 180
        newimg = tk.PhotoImage(width=w, height=h)
    for x in range(w):
        for y in range(h):
            rgb = '#%02x%02x%02x' % img.get(x, y)
            if dir == 'right': # 90 degrees
                newimg.put(rgb, (h-y-1,x))
            elif dir == 'left': # -90 or 270 degrees
                newimg.put(rgb, (y,w-x-1))
            else: # 180 degrees
                newimg.put(rgb, (w-x-1,h-y-1))
    return newimg
def merge_image(img1, img2,color):
    w, h = img1.width(), img1.height()
    newimg = tk.PhotoImage(width=w, height=h)
    for x in range(w):
        for y in range(h):
            rgb = '#%02x%02x%02x' % img1.get(x, y)
            rgb2 = '#%02x%02x%02x' % img2.get(x, y)
            for i in [['#aaaaaa',1],['#bbbbbb',2],['#cccccc',3],['#dddddd',4],['#eeeeee',5],['#ffffff',6]]:
                if rgb == i[0]: newimg.put(('#%02x%02x%02x' % (i[1]*17+int(color[1:3]), i[1]*17+int(color[3:5]),i[1]*17+int(color[5:7]))),(x,y))
            if rgb == '#000000':
                newimg.put(rgb2, (x,y))
            elif not rgb in ['#aaaaaa','#bbbbbb','#cccccc','#dddddd','#eeeeee','#ffffff','#000000']:
                newimg.put(rgb, (x,y))
    return newimg
def imagegen(center,up,right,down,left):
    color='#'+str(random.randint(100000,999999))
    image=otter[2]
    if "fog" in center:
        image=otter[1]
        
    for i in range(1):
        if "road end" in center:
            if "road" in up and "road" in down and "road" in left and "road" in right:
                image=roads[3]
                break
            if "road" in up and "road" in down and "road" in right:
                image=roads[4]
                break
            for i in [up,'360'],[right,'right'],[down,'180'],[left,'left']:      
                if "road" in i[0]: image=rotate_image(roads[2],i[-1])
            
    if "road" in center:
        if "road" in up and "road" in down: image=rotate_image(roads[1],'left')
        elif "road" in left and "road" in right: image=roads[1]
        for i in [up,right,'360'],[right,down,'right'],[down,left,'180'],[left,up,'left']:
            if "road" in i[0] and "road" in i[1]: image=rotate_image(roads[0],i[-1])

    for i in range(1):
        if "castle" in center:
            if "castle" in up and "castle" in down and "castle" in left and "castle" in right:
                image=castles[4]
                break
            if "castle" in up and "castle" in right and "castle" in down:
                image=merge_image(castles[2],image,color)
                break
            if "castle" in up and "castle" in down: image=merge_image(rotate_image(castles[3],'left'),image,color)
            elif "castle" in left and "castle" in right: image=merge_image(castles[3],image,color)
            for i in [up,right,'360'],[right,down,'right'],[down,left,'180'],[left,up,'left']:
                if "castle" in i[0] and "castle" in i[1]: image=merge_image(rotate_image(castles[1],i[-1]),image,color)
        
    for i in [up,'360'],[right,'right'],[down,'180'],[left,'left']:      
        if "castle circle" in i[0]: image=merge_image(rotate_image(castles[0],i[-1]),image,color)

    return(image.zoom(z,z))
def coor(x):
    if x>0: return((x*2-1))
    if x<=0: return((-2*x))
class tile:
    def __init__(self, center, up, right, down, left):
        self.center=center
        self.up=up
        self.right=right
        self.down=down
        self.left=left
        self.texture=imagegen(center, up, right, down, left)
    def rotatetile(self): 
        self.up, self.right, self.down, self.left=self.left, self.up, self.right,self.down
        self.texture=rotate_image(self.texture,'right')
        return(self.texture)
class player:
    def __init__(self, name, color, titulus, inv, money,score,num):
        self.name=name
        self.color=color
        self.titulus=titulus
        self.inv=inv
        self.money=money
        self.score=score
        self.num=num
class unit:
    def __init__(self, utype, color, numofplayer,texturenum,invtexturenum,funcofdeadnum):
        self.utype=utype
        self.color=color
        self.numofplayer=numofplayer
        self.texturenum=texturenum
        self.invtexturenum=invtexturenum
        self.funcofdeadnum=funcofdeadnum
def newtile_int(tile,x,y,check,):
    return lambda: newtile(tile,x,y,check,)
def newtile(tile,x,y,check,):
    for j in range(1):
        if 'fog' in world[coor(x)][coor(y)].center:
            if not 'fog' in world[coor(x-1)][coor(y)].down:
                for i in tile.up:
                    if len(i)>1:
                        if (i in world[coor(x-1)][coor(y)].down or i[0:3] == world[coor(x-1)][coor(y)].down[0][0:3]): check="True"
                        else:
                            check="False"
                            break
            if check=="False":break
            if not 'fog' in world[coor(x)][coor(y+1)].left:
                for i in tile.right:
                    if len(i)>1:
                        if (i in world[coor(x)][coor(y+1)].left or i[0:3] == world[coor(x)][coor(y+1)].left[0][0:3]): check="True"
                        else:
                            check="False"
                            break
            if check=="False":break
            if not 'fog' in world[coor(x+1)][coor(y)].up:
                for i in tile.down:
                    if len(i)>1:
                        if (i in world[coor(x+1)][coor(y)].up or i[0:3] == world[coor(x+1)][coor(y)].up[0][0:3]): check="True"
                        else:
                            check="False"
                            break
            if check=="False":break
            if not 'fog' in world[coor(x)][coor(y-1)].right:
                for i in tile.left:
                    if len(i)>1:
                        if (i in world[coor(x)][coor(y-1)].right or i[0:3] == world[coor(x)][coor(y-1)].right[0][0:3]): check="True"
                        else:
                            check="False"
                            break
            if check=="False":break
            if check=="True":
                global xgl,ygl,tilenum
                xgl,ygl=x,y
                placetilewithoutcheck(tile,x,y)
                blockcontrol()
                invupd(x,y)
                tilenum+=1
                tilebutton.config(width=45*z, height=45*z,image=otter[0],command=int())
                if 'castle' in tile.center: castlecheck(x,y,[[x,y]],[],'center')
                for i in [[tile.up,'up'],[tile.right,'right'],[tile.down,'down'],[tile.left,'left']]:
                        if 'castle circle' in i[0]: castlecheck(x,y,[[x,y]],[],i[1])
                if 'road' in tile.center: roadcheck(x,y,[[x,y]],[],'center')
                if 'road end' in tile.center:
                    for i in [[tile.up,'up'],[tile.right,'right'],[tile.down,'down'],[tile.left,'left']]:
                        if 'road' in i[0]: roadcheck(x,y,[[x,y]],[],i[1])
def placetilewithoutcheck(tile,x,y):
    world[coor(x)][coor(y)]=tile
    textures.append(tile.texture)
    tile.texturenum=len(textures)-1
    ubuttons[x+xshift][y+yshift].config(image=textures[-1])
def givetile():
    center=random.choice([['road'],['road'],['road'],['road'],['road'],['road'],['castle'],['castle'],['castle'],['castle'],['road end'],['field']])
    up, right, down, left,=[],[],[],[],
    if 'road' in center:
        up.append('road')        
        center.append(random.choice(['','','','','','castle']))
        if 'castle' in center: right.append('road'),down.append('castle'),left.append('castle')
        else: random.choice([down,right]).append('road')
    elif 'castle' in center:
        for i in range(1):
            up.append('castle')
            left.append(random.choice(['','','','','','','','','','','','','','castle']))
            if 'castle' in left:
                right.append('castle')
                down.append('castle')
                break
            random.choice([down,right]).append('castle')
            random.choice([down,right,center]).append('castle')
            center.append(random.choice(['','','road end']))
            if 'road end' in center and random.choice(['down','left'])=='down' and not 'castle' in down: down.append('road')
            elif 'road end' in center: left.append('road')
    elif 'road end' in center:
        up.append('road')        
        random.choice([up,up,left,right]).append('road')
        if 'road' in left:
            right.append('road'),down.append('road')
        if 'road' in right:
            down.append('road')
    for i in [up,right,down,left]:
        if not any(i):
            i.append(random.choice(['Field','Field','Field','castle circle']))
        i.sort(reverse=True)
    ntile=tile(center,up, right, down, left)
    unitfield.givetexture=ntile.texture
    tilebutton.config(image=unitfield.givetexture,command=lambda: placeoptions(ntile,))
    rotatebutton.config(image=otter[3],command=lambda: rotatebuttonfunc(ntile,))
    speed(1)
    placeoptions(ntile)
def placeoptions(tile,):
    for i in range(len(ubuttons)):
        for j in range(len(ubuttons)):
            ubuttons[i][j].config(command=newtile_int(tile,i-xshift,j-yshift,'None'))
def rotatebuttonfunc(ntile,):
    ntile.rotatetile()
    unitfield.givetexture=ntile.texture
    tilebutton.config(image=unitfield.givetexture,command=lambda: placeoptions(ntile))
    rotatebutton.config(image=otter[3],command=lambda: rotatebuttonfunc(ntile,))
    placeoptions(ntile)
def invupd(x,y):
    player=players[turn]
    namevar.set(player.name)
    namelabel.config(fg=player.color)
    moneyvar.set(player.money)
    scorevar.set(player.score)
    scorelabel.config(fg=player.color)
    if tilenum>50:
        labeltn.config(text=tilenum)
    for i in range(21-player.inv[0]):
        invbuttons[-i-1].config(image=otter[0])
    for i in range(player.inv[0]):
        invbuttons[i].config(image=otter[9])
    for i in range(len(player.inv)-2):
        invbuttons[i].config(image=unitstextures[player.inv[i+2].invtexturenum], command=lambda:int())
        if x!='None':
            invbuttons[i].config(command=lambda: placeunitoptions(player.inv[i+2],x,y))
    bindcontrol()
def bindcontrol():
    for i in range(7):
        unitfield.bind(keys[i],  interfacebuttons[i]['command'])
    for i in range(4):
        unitfield.bind(arrows[i],  interfacebuttons[i]['command'])
    unitfield.bind('<MouseWheel>',  rotatebutton['command'])
    unitfield.bind('<Button-2>',  interfacebuttons[6]['command'])
    unitfield.bind('<Button-4>',  interfacebuttons[1]['command'])
    unitfield.bind('<Button-5>',  interfacebuttons[3]['command'])
    unitfield.bind('<Button-5>',  interfacebuttons[3]['command'])
    unitfield.bind('<r>',  invbuttons[0]['command'])
def buycu():
    if players[turn].money>=50:
        players[turn].money-=50
        addcu(players[turn])
        invupd(xgl,ygl)
def addcu(player):
    if player.inv[0]>len(player.inv)-2:
        player.inv.append(unit('cu',player.color,player.num,0,1,0))
def returnunit(unit,player,):
    if player.inv-2>player.inv[0]:
        player.inv.append(unit)
    return(1)
def funcofdeadmanager(n,unit):
    if n==0: return(cureturn(unit))
def cureturn(unit):
    addcu(players[unit.numofplayer])
    world[coor(unit.x)][coor(unit.y)].texturenum=unit.oldtexture
    if unit.x+xshift<Nbuttons and unit.y+yshift<Nbuttons:
        ubuttons[unit.x+xshift][unit.y+yshift].config(image=textures[unit.oldtexture])
    return(1)
def placeunitoptions(unit, x,y):
    global G
    if 'castle' in world[coor(x)][coor(y)].up or  'castle circle' in world[coor(x)][coor(y)].up:
        print('w')
        castlecheck(x,y,[[x,y]],[],'center',[],1)
        if G==1: None
    interfacebuttons[0].config(command=unitplace_int(unit,x,y,'right',),image=otter[13])
    interfacebuttons[1].config(command=unitplace_int(unit,x,y,'up',),image=otter[12])
    interfacebuttons[2].config(command=unitplace_int(unit,x,y,'left',),image=otter[11])
    interfacebuttons[3].config(command=unitplace_int(unit,x,y,'down',),image=otter[10])
    interfacebuttons[5].config(command=unitplace_int(unit,x,y,'down',),image=otter[14])
    bindcontrol()
def unitplace_int(unit,x,y,direction,):
    return lambda: unitplace(unit,x,y,direction,)
def unitplace(unit,x,y,direction):
    if direction=='up':
        world[coor(x)][coor(y)].down.append(unit), world[coor(x)][coor(y)].down.append('unit')
    if direction=='right': 
        world[coor(x)][coor(y)].left.append(unit), world[coor(x)][coor(y)].left.append('unit')
    if direction=='down': 
        world[coor(x)][coor(y)].up.append(unit), world[coor(x)][coor(y)].up.append('unit')
    if direction=='left': 
        world[coor(x)][coor(y)].right.append(unit), world[coor(x)][coor(y)].right.append('unit')
    texture=merge_image(rotate_image(unitstextures[unit.texturenum],direction),textures[world[coor(x)][coor(y)].texturenum],unit.color)
    textures.append(texture)
    unit.oldtexture=world[coor(x)][coor(y)].texturenum
    unit.x=x
    unit.y=y
    world[coor(x)][coor(y)].texturenum=len(textures)-1
    ubuttons[x+xshift][y+yshift].config(image=texture)
    players[turn].inv.remove(unit)
    invupd('None','None')
    blockcontrol()
def castlecheck(x,y,check,visited,direction):
    check.remove([x,y])
    go='True'
    if direction=='center':
        visited.append([x,y])
        for i in [[world[coor(x)][coor(y)].up[0],world[coor(x-1)][coor(y)].down[0],x-1,y,'down'],[world[coor(x)][coor(y)].right[0],world[coor(x)][coor(y+1)].left[0],x,y+1,'left'],  [world[coor(x)][coor(y)].down[0],world[coor(x+1)][coor(y)].up[0],x+1,y,'up'], [world[coor(x)][coor(y)].left[0],world[coor(x)][coor(y-1)].right[0],x,y-1,'right']]:
            if 'castle circle' in i[1] and not [i[2],i[3],'castle circle',i[4]]  in visited and i[0]=='castle' :
                    visited.append([i[2],i[3],'castle circle',i[4]])
            if i[0]=='castle' and not [i[2],i[3]] in visited:
                if i[1]=='fog':
                    go='False'
                    break
                elif i[1][0:3]=='cas' and not [i[2],i[3]] in check and  i[1]!='castle circle':
                    check.append([i[2],i[3]])
    for i in [['up',world[coor(x-1)][coor(y)].down[0],x-1,y,'down'],['right',world[coor(x)][coor(y+1)].left[0],x,y+1,'left'],  ['down',world[coor(x+1)][coor(y)].up[0],x+1,y,'up'], ['left',world[coor(x)][coor(y-1)].right[0],x,y-1,'right']]:
         if direction==i[0]:
            visited.append([x,y,'castle circle',i[0]])
            if i[1]=='fog':
                    go='False'
                    break
            elif 'castle circle' in i[1]:
                    visited.append([i[2],i[3],'castle circle',i[4]])
            elif i[1][0:3]=='cas':
                    check.append([i[2],i[3]])
    if go=='True' and len(check)==0:
        endofthecastle(visited)
    elif go=='True':
        castlecheck(check[0][0],check[0][1],check,visited,'center')
def endofthecastle(visited):
    power=[]
    coors=[]
    for i in range(len(players)): power.append(0)
    for i in visited:
        if not [i[0],i[1]] in coors: coors.append([i[0],i[1]])
        for j in [['down',world[coor(i[0])][coor(i[1])].down],['left',world[coor(i[0])][coor(i[1])].left],['up',world[coor(i[0])][coor(i[1])].up],['right',world[coor(i[0])][coor(i[1])].right]]:
            if i[-1]==j[0]:
                if j[1][-1]=='unit':
                    power[j[1][-2].numofplayer]+=funcofdeadmanager(j[1][-2].funcofdeadnum,j[1][-2])
        if len(i)==2:
            if world[coor(i[0])][coor(i[1])].center=='unit':
                    power[world[coor(i[0])][coor(i[1])].center[-2].numofplayer]+=funcofdeadmanager(world[coor(i[0])][coor(i[1])].center[-2].funcofdeadnum,world[coor(i[0])][coor(i[1])].center[-2])
            for j in [['down',world[coor(i[0])][coor(i[1])].down],['left',world[coor(i[0])][coor(i[1])].left],['up',world[coor(i[0])][coor(i[1])].up],['right',world[coor(i[0])][coor(i[1])].right]]:
                if j[1][-1]=='unit' and j[1][0]=='castle':
                    power[j[1][-2].numofplayer]+=funcofdeadmanager(j[1][-2].funcofdeadnum,j[1][-2])
    for i in range(len(players)):
        if power[i]==max(power) and power[i]>0:
            players[i].score+=len(coors*2)
            players[i].money+=len(coors*2)
    invupd(xgl,ygl)
def roadcheck(x,y,check,visited,direction):
    check.remove([x,y])
    if 'road' not in world[coor(x)][coor(y)].center and len(check)==0 and direction=='center':
        print('first exit')
        endoftheroad(visited)
    go='True'
    if direction=='center':
        visited.append([x,y])
        for i in [[world[coor(x)][coor(y)].up,world[coor(x-1)][coor(y)].center,x-1,y,'down'],[world[coor(x)][coor(y)].right,world[coor(x)][coor(y+1)].center,x,y+1,'left'],  [world[coor(x)][coor(y)].down,world[coor(x+1)][coor(y)].center,x+1,y,'up'], [world[coor(x)][coor(y)].left,world[coor(x)][coor(y-1)].center,x,y-1,'right']]:
            if 'road end' in i[1] and 'road' in i[0]:
                    visited.append([i[2],i[3],'road end',i[4]])
            elif 'road' in i[0] and not [i[2],i[3]] in visited:
                if 'fog' in i[1]:
                    go='False'
                    break
                else:
                    check.append([i[2],i[3]])
    for i in [['up',world[coor(x-1)][coor(y)].center,x-1,y,'down'],['right',world[coor(x)][coor(y+1)].center,x,y+1,'left'],  ['down',world[coor(x+1)][coor(y)].center,x+1,y,'up'], ['left',world[coor(x)][coor(y-1)].center,x,y-1,'right']]:
         if direction==i[0]:
            visited.append([x,y,'road end',i[0]])
            if 'fog' in i[1]:
                    go='False'
                    break
            elif 'road end' in i[1]:
                    visited.append([i[2],i[3],'road end',i[4]])
            else:
                    check.append([i[2],i[3]])
    if go=='True' and len(check)==0:
        endoftheroad(visited)
    elif go=='True':
        roadcheck(check[0][0],check[0][1],check,visited,'center')
def endoftheroad(visited):
    power=[]
    coors=[]
    for i in range(len(players)): power.append(0)
    for i in visited:
        if not [i[0],i[1]] in coors: coors.append([i[0],i[1]])
        for j in [['down',world[coor(i[0])][coor(i[1])].down],['left',world[coor(i[0])][coor(i[1])].left],['up',world[coor(i[0])][coor(i[1])].up],['right',world[coor(i[0])][coor(i[1])].right]]:
            if i[-1]==j[0]:
                if j[1][-1]=='unit':
                    power[j[1][-2].numofplayer]+=funcofdeadmanager(j[1][-2].funcofdeadnum,j[1][-2])
        if len(i)==2:
            if world[coor(i[0])][coor(i[1])].center=='unit':
                    power[world[coor(i[0])][coor(i[1])].center[-2].numofplayer]+=funcofdeadmanager(world[coor(i[0])][coor(i[1])].center[-2].funcofdeadnum,world[coor(i[0])][coor(i[1])].center[-2])
            for j in [['down',world[coor(i[0])][coor(i[1])].down],['left',world[coor(i[0])][coor(i[1])].left],['up',world[coor(i[0])][coor(i[1])].up],['right',world[coor(i[0])][coor(i[1])].right]]:
                if j[1][-1]=='unit' and j[1][0]=='road':
                    power[j[1][-2].numofplayer]+=funcofdeadmanager(j[1][-2].funcofdeadnum,j[1][-2])
    for i in range(len(players)):
        if power[i]==max(power) and power[i]>0:
            players[i].score+=len(coors*1)
            players[i].money+=len(coors*1)
    invupd(xgl,ygl)
def unitplaceobjectcheck(visited):
    global G
    for i in visited:
        for j in [['down',world[coor(i[0])][coor(i[1])].down],['left',world[coor(i[0])][coor(i[1])].left],['up',world[coor(i[0])][coor(i[1])].up],['right',world[coor(i[0])][coor(i[1])].right]]: None
def newrow(direction):
    global xshift, yshift
    if direction=='up': xshift-=1
    if direction=='right': yshift+=1
    if direction=='down': xshift+=1
    if direction=='left': yshift-=1
    labelx.config(text=xshift-int(Nbuttons/2))
    labely.config(text=-(yshift-int(Nbuttons/2)))
    if 2*abs(xshift-(int(Nbuttons/2)))+Nbuttons>len(world)-4:
        for i in range(4):
            world.append([])
            for i in range(len(world[0])):
                world[-1].append(tile(['fog'],['fog'],['fog'],['fog'],['fog']))
                world[-1][i].texturenum=0
    if 2*abs(yshift-(int(Nbuttons/2)))+Nbuttons>len(world[0])-4:
        for i in range(4):
            for i in range(len(world)):
                world[i].append(tile(['fog'],['fog'],['fog'],['fog'],['fog']))
                world[i][-1].texturenum=0
    for i in  range(Nbuttons):
        for j in range(Nbuttons):
            ubuttons[i][j].config(image=textures[world[coor(i-xshift)][coor(j-yshift)].texturenum],command=str())
def speed(n):
    interfacebuttons[0].config(command=lambda:multirow(n,'right'),image=otter[7])
    interfacebuttons[1].config(command=lambda:multirow(n,'up'),image=otter[6])
    interfacebuttons[2].config(command=lambda:multirow(n,'left'),image=otter[5])
    interfacebuttons[3].config(command=lambda:multirow(n,'down'),image=otter[4])
    interfacebuttons[4].config(command=lambda:speed(abs(n-Nbuttons)),image=otter[8])
    bindcontrol()
def blockcontrol():
    for i in range(6):
        interfacebuttons[i].config(command=lambda:int(),image=otter[9])
    for i in  range(Nbuttons):
        for j in range(Nbuttons):
            ubuttons[i][j].config(image=textures[world[coor(i-xshift)][coor(j-yshift)].texturenum],command=str())
    bindcontrol()
def multirow(n,direction):
    for i in range(n): newrow(direction)
def nextturn():
    global turn, xgl,ygl
    xgl,ygl='None','None'
    turn=(turn+1)%len(players)
    invupd('None','None')
    givetile()
    #addplayer()
def addplayer():
    name=random.choice(['Отто','Генрих','Конрад','Лотарь','Фридрих','Людвиг',"Карл","Сигизмунд","Максимилиан","Фердинанд","Рудольф","Маттиас","Леопольд","Иосиф","Хильберт","Виллигиз","Адальберт","Арнольд","Альберо","Филип","Герхард","Адольф","Гюнтер","Венцель","Эрнст","Йост","Экберт","Эберхард","Бертольд","Стефан","Иоганн","Вильгельм","Вальдемар"])
    name+=random.choice([' Людольфинг',' Салий', ' Каролинг', ' Суплинбург', ' Гогенштауфен',' Люксембург',' Габсбург',' Лотаринг', " Виттельсбах"," Габсбург-Лотаринг"," Эппенштайн"," Ашпельт"," Барбенберг"," Андекс"," Церинген"," Вигерхид"," Луитпольдинг", " Эццолен"," Вельф"," Баварский"," Гогенцолерн"," Аксаний"," Швабский", " Нассау", " Пассау",])
    name+=random.choice([" Беззубый", " Железный зуб", " Короткий", " Ленивый", " Безземельный"," Бездомный"," Дитя"," Захудалый", " Длинный", " Голодный", " Лысый", " Блестательный", " Смелый"," Трусливый"," Медведь"," Косалапый"," Безумный"," Страстный"," Благочестивый"," Нечестивый"," Неживой"," Достойный"," Толстый"," Грациозный"," Младший"," Дупло", " Немецкий", " Немой"," Птицелов"," Зверобой", " Злой"," Контрастный", " Рыжий", " Конопатый", " «Чудо мира»", " Ужасный", " Святой", " Мрачный", " Голландский", " Хрен"," Перлесос"," Пьянчуга", " Сильный", " Ассорти", " Желанный", " Благородный", " Смертный", " Великодушный", " Мудрый", " Малодушный", " Душный", " Грустный", " Обвиннёный", " Забытый", " Жестокий", " Невежда", " Братоубийца"," Кровавый", " Бессильный", " Верный", " Католик"," Филин"," Болезненный", " Укушенный", " Император", " Простой", " Околдованный", " Грязный", " Щедрый", " Чистый", " Монах", " Честолюбивый", " Завоеватель", "«Всеми любимый»", " Церемонный", " Мирный", " Гуманный", " Душевный", " Справедливый", "Солнешко", " Осторожный", " Острый", " Славный", " Скольский"," Вероломный", " Дикий", " Миролюбивый", " Смеренный", " Неразумный", " Дурной", " Агрессор", " Чумовой"," Неистовый"," Волосатый", " Железнобокий", " Бесхребетный", " Бастард(Незаконнорожденный)", " Замкнутый", " Дурак", " Благоухающий", " Разрушитель"," Ястреб"," Львинное Сердце"," Крысиный нос", " Короткий Плащ"," Языкастый"," Славный", " Порох", " Долгорукий"," Загребущий"," Лев","Жадина"," Дева", " Неуклюжий"," «Девятидневный король»"," Полосатый", " Вольный"," Молниеносный"," Яйцеголвый"," Челеби"," Сносный"," Ангелович"," Мягкий"," Громовержец"," Король Да(у)нов"," Победоносный"," Змееглазый"," Плак-Плак", " Кольцо", " Уроборос", " Синезубый"," Бессмертный"," Тот самый"," Костолом"," Ок"," Вчерашний"," Мощный"," Бесславный"," Вездесущий"," Царь Вселенной"," Бешенный", " Приёмный"," Заика"," Зайка"," Сырный"," Удачливый"," Любезный"," Рыцарь"," Отец народа"," Загадочный"," Ошибка природы"," Брутальный"," Лживый"," Сатанист"," Еретик"," Ехидный Лис"," Пройдоха"," Всеведующий"," Грязный Бюрократ", " Работадатель"," Жиробас"," Кредитор"," Случайный", " Богатый"," Зажравшийся"," Злорадный"," Азартный"," Реформатор"," Бесформатный", ".txt"," Отшельник"," Общительный"," Однородный"," Чистокровный"," Полукровка"," Голубая Кровь"," Блудный сын"," Социопат"," Шут"," Козырный"," Шулер"," Переменчивый"," Грибник"," бесграматный"," Логарифмический"," Любознательный"," Козья бородка"," Волчья Пасть"," Прокажённый"," Волк в овечей шкуре"," Злыдень"," Бяка"," Бука"," Язычник"," Антихрист"," Мученик"," Пророк",""," Казнённый"," Одноглазый"," Тугадумный"," Второй"," Челядь"," Деревенщина"," Пресмыкающийся"," Серебряная ложка"," Летучий"," Висельник"," бьбъд,бьлклд,бьлбд"," Глухарь"," "])
    color='#'+str(random.randint(100000,999999))
    inv=[21,invn]
    nplayer=player(name,color,[],[21,cunum],0,0,len(players))
    for i in range(cunum):
        addcu(nplayer)
    players.append(nplayer)
def startofthecar(n):
    textures.append(otter[1].zoom(z,z))
    global xshift,yshift, interfacebuttons,Nbuttons
    Nbuttons=n
    for i in range(3, len(otter)):
        otter[i]=otter[i].zoom(z,z)
    for i in range(len(unitstextures)):
        unitstextures[i]=unitstextures[i].zoom(z,z)
    for i in range(pln):
        addplayer()
    t=str(int(Nbuttons*45*z)+600*z)+'x'+str(int(Nbuttons*45*z)+40*z)
    unitfield.geometry(t)
    xshift=int(Nbuttons/2)
    yshift=int(Nbuttons/2)
    for i in range(Nbuttons+3):
        world.append([])
    for i in range(len(world)):
        for j in range(Nbuttons+3):
            world[i].append(tile(['fog'],['fog'],['fog'],['fog'],['fog']))
            world[i][j].texturenum=0
    unitfield.im3=tk.PhotoImage(file='fog.png').zoom(z,z)
    for i in range(Nbuttons):
            row = []
            for j in range(Nbuttons):
                ubutton = tk.Button(image=unitfield.im3,width=45*z, height=45*z,text='uofhytgduy',fg="#555555",command=lambda: print('alive'),bd=0,relief="flat",highlightthickness=0 )
                ubutton.place(x=j*45*z+20, y=i*45*z+20)
                row+=[ubutton]
            ubuttons.append(row)
    tilebutton.config(width=45*z, height=45*z,)
    tilebutton.place(x=(Nbuttons*45+10)*z+20, y=(40)*z)
    tbutton2=tk.Button(image=unitfield.im3,width=45*z, height=45*z)
    tbutton2.place(x=(Nbuttons*45+10+47)*z+20, y=(40)*z)
    tbutton3=tk.Button(image=unitfield.im3,width=45*z, height=45*z)
    tbutton3.place(x=(Nbuttons*45+10+94)*z+20, y=(40)*z)
    rotatebutton.config(width=27*z, height=27*z,command=lambda:givetile(),bd=0,relief="flat",highlightthickness=0)
    rotatebutton.place(x=(Nbuttons*45+57+10-29)*z+20, y=(95)*z)
    leftbutton = tk.Button(image=otter[7],fg="#555555", width=27*z, height=27*z,command=lambda:newrow('right'),bd=0,relief="flat",highlightthickness=0)
    leftbutton.place(x=(Nbuttons*45+57+10-29)*z+20, y=(95+29)*z)
    downbutton = tk.Button(image=otter[6],fg="#555555", width=27*z, height=27*z,command=lambda:newrow('up'),bd=0,relief="flat",highlightthickness=0)
    downbutton.place(x=(Nbuttons*45+57+10)*z+20, y=(95+29)*z)
    rightbutton = tk.Button(image=otter[5],fg="#555555", width=27*z, height=27*z,command=lambda:newrow('left'),bd=0,relief="flat",highlightthickness=0)
    rightbutton.place(x=(Nbuttons*45+57+10+29)*z+20, y=(95+29)*z)
    upbutton = tk.Button(image=otter[4],fg="#555555", width=27*z, height=27*z,command=lambda:newrow('down'),bd=0,relief="flat",highlightthickness=0)
    upbutton.place(x=(Nbuttons*45+57+10)*z+20, y=(95)*z)
    speedbutton = tk.Button(image=otter[8],fg="#555555", width=27*z, height=27*z,command=lambda:speed(Nbuttons-1),bd=0,relief="flat",highlightthickness=0)
    speedbutton.place(x=(Nbuttons*45+57+10+29)*z+20, y=(95)*z)
    unitfield.bind('<w>', lambda event: newrow('down'))
    unitfield.bind('<s>', lambda event: newrow('up'))
    unitfield.bind('<a>', lambda event: newrow('right'))
    unitfield.bind('<d>', lambda event: newrow('left'))
    endturnbutton = tk.Button(image=otter[15],fg="#555555", width=(29*3-2)*z, height=27*z,command=lambda:nextturn(),bd=0,relief="flat",highlightthickness=0)
    endturnbutton.place(x=(Nbuttons*45+57+10-29)*z+20, y=(95+29+29)*z)
    addcubutton=tk.Button(image=otter[16],fg="#555555", width=27*z, height=27*z,command=lambda:buycu(),bd=0,relief="flat",highlightthickness=0)
    addcubutton.place(x=(Nbuttons*45+180+90)*z+20, y=(73)*z)
    namelabel.place(x=(Nbuttons*45+10+200-30)*z+20, y=(40)*z-10/z)
    moneylabel.place(x=(Nbuttons*45+10+200-30)*z+20, y=(40+15)*z-10/z)
    scorelabel.place(x=(Nbuttons*45+10+200+30)*z+20, y=(40+15)*z-10/z)
    for j in range(21):
            invbutton = tk.Button(image=otter[9],fg="#555555", width=27*z, height=27*z,command=lambda:newrow('right'),bd=0,relief="flat",highlightthickness=0)
            invbutton.place(x=((Nbuttons*45+180+(j%3)*30))*z+20, y=(73+(j//3)*30)*z)
            invbuttons.append(invbutton)
    interfacebuttons+=[leftbutton,downbutton,rightbutton,upbutton,speedbutton,rotatebutton,endturnbutton]
    placetilewithoutcheck(tile(['road end'],['castle circle'],['road'],['castle circle'],['Field']),0,0,)
    givetile()
    invupd('None','None')
    #newtile(tile(['road',],['castle circle'],['road'],['Field'],['road']),0,1,"True",)
#startofthecar(int(input("кол-во видемых клеток?")))
z,n,invn,cunum,pln=2,6,21,6,2
z,n,invn,cunum,pln=(int(input('масштаб?')),int(input('кол-во видемых клеток?')),21,int(input('стартовое кол-во юнитов?')),int(input('кол-во игроков?')))
startofthecar(n)
#winsound.PlaySound("sound11-109.wav", winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
unitfield.mainloop()

#summons
import os
import msvcrt
import sys
import time
import random
import builtins
import math

"""Plant gallery"""
black = "\033[0;30m"
red = "\033[0;31m"
green = "\033[0;32m"
brown = "\033[0;33m"
blue = "\033[0;34m"
magenta = "\033[0;35m"
cyan = "\033[0;36m"
light_grey = "\033[0;37m"
dark_grey = "\033[1;30m"
light_red = "\033[1;31m"
light_green = "\033[1;32m"
yellow = "\033[1;33m"
light_blue = "\033[1;34m"
light_magenta = "\033[1;35m"
light_cyan = "\033[1;36m"
white = "\033[1;37m"
bold = "\033[1m"
faint = "\033[2m"
italic = "\033[3m"
underline = "\033[4m"
blink = "\033[5m"
negative = "\033[7m"
crossed = "\033[9m"
reset = "\033[0m"

plantart = {
    'dead_forb' : yellow + r"""



                   
          _-_                
         // \\   R.I.P      
         \\  \\,__ _        
         //  {_-\_\-\\_     
    """,
    'seed' : red + r"""



                  
                 
               
               
                 
    ___  _-""" + green + r"""^""" + red + r"""-___
    """,
    'sprout' : green + r"""



                _       
           _  /#/       
         <##, \         
              /         """ + red + r"""
          _  ^  _       
    """,
    'Garden Pea' : green + r"""
        ||_             
        ||`\)           
        /\  \)          
        \ )  v          
        |\ )            
        ||\ )           
        || ´            
    """,
    'Garden Pea+' : green + bold + r"""
        ||_             
        ||`\)           
        /\  \)          
        \c)  v          
        |\c)            
        ||\c)           
        || ´            
    """,
    "Lavender" : magenta + r"""

        ,
      & ¤ ¤       %     
       &¤ ¤   %  %      
        & ¤  %  %       
        ¤ & %  %        """ + green + r"""
        | |X  /         
        | / \/          
        |/|/|\          
       _4_4_|-\_        
       """,
       "Lavender+" : magenta + bold + r"""

        ,
      & ¤ ¤       %     
       &¤ ¤   %  %      
        & ¤  %  %       
        ¤ & %  %        """ + green + r"""
        | |X  /         
        | / \/          
        |/|/|\          
       _4_4_|-\_        """
}

def wipe(what = "all"):
    """Wipes # of lines, or characters if # is negative; '' or 'all' wipes screen"""
    linewidth = 90
    if what == "all":
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")
    elif int(what) >= 0:
        for _ in range(what):
            print("\r" + linewidth*" " + "\r", "\033[1A", end = '')
        print(end = '\n')
    elif int(what) <= -1:
        what = what*(-1)
        print(what*('\b' + ' ' + '\b'), end = '', flush = True)
    else:
        print("Error: function 'wipe()' did not accept argument")

def tprint(txt, speed = 0.02, final = '\n'):
    """sleepy print, optionally set speed as second argument; skips spaces"""
    #evokes time
    for i in list(txt):
        if i != ' ':
            print(i, end='', flush=True)
            time.sleep(speed)
        else:
            print(i, end='')
    print('', end = final)

def jump(num = 1):
    """moves up # of lines, erases line if negative"""
    if num >= 0:
        print(f"\033[{num}A" + 140*" " + "\r", end = '')
    elif num <= -1:
        print()
    else:
        print("Error: function 'jump()' did not accept argument")

def smp(key):
    """allows 'special' keys to be read as their second byte only"""
    #evokes msvcrt
    if key in (b'\x00', b'\xe0'):
        key = msvcrt.getch()
    """
    b'\H' = '↑'
    b'\P'= '↓'
    b'\K' = '←'
    b'\M' = '→'
    b'\r' = [Enter]
    """
    return key

def cycle_num(length, position, selected = False):
    """allows the adjustment of a variable through cycling"""
    key = smp(msvcrt.getch())
    move_up = b'H'
    move_down = b'P'
    select = b'\r'
    inpnt = False
    if key in move_down:
        position += 1
        if position > length:
            position = 0
    elif key in move_up:
        position -= 1
        if position < 0:
            position = length
    elif key in select:
        selected = True
    else:
        inpnt = True
    return [position, selected, inpnt]

def menu(prompt, options = ("Yes", "No"), indent = 3, icon = 3):
    """A slick menu that returns the selected value"""
    inpnt = False
    position = 0
    options = list(options)
    defaults = [('►','◄'), ('→','←'), ('>','<'), '☼ ', '♦']
    if int(icon) in range(len(defaults)):
        icon = defaults[int(icon)]
    if type(icon) in (list, tuple):
        pre = indent*' ' + icon[0]
        post = icon[1]
    else:
        pre = (indent-1)*' ' + icon
        post = ''
    length = len(options)-1
    selected = False
    print(prompt)
    while selected != True:
        if inpnt == True: print("  [↑][↓] to navigate, [enter] to select", flush = True)
        else: print(flush=True)
        for i in range(len(options)):
            if i == position:
                print(pre + options[i] + post)
            else:
                print(indent*' ' + options[i])
        print(end = '\033[1A')

        action = cycle_num(length, position, selected)
        position = action[0]
        selected = action[1]
        inpnt = action[2]
        #O.G. cycle_select was borne here:
        """
        key = smp(msvcrt.getch())
        move_up = b'H'
        move_down = b'P'
        select = b'\r'
        if key in move_down:
            position += 1
        elif key in move_up:
            position -= 1
        elif key in select:
            choosing = False
            break
        if position < 0:
            position = length
        elif position > length:
            position = 0
        """
        wipe(len(options)+1)
    wipe(2)
    return options[position]

def cycle_txt(options, after = ''):
    """Allows the use of arrow keys to cycle print options"""
    position = 0
    current = ''
    lock = False
    while lock == False:
        print(len(list(current))*('\b' + ' ' + '\b'), end = '', flush = True)
        current = "↑↓" + options[position] + after
        print(current, end = '', flush = True)
        key = smp(msvcrt.getch())
        move_up = b'H'
        move_down = b'P'
        select = b'\r'
        if key in move_down:
            position += 1
        elif key in move_up:
            position -= 1
        elif key in select:
            lock = True
            break
        if position < 0:
            position = len(options)-1
        elif position > len(options)-1:
            position = 0
    print(len(list(current))*('\b' + ' ' + '\b'), end = '', flush = True)
    print(options[position] + after, end = '', flush = True)
    return options[position]
        
def drama_shift(name, value, change, distance = 8, duration = 5):
    """ Shows a value's count, then changes it one at a time"""
    speed = duration/(6)
    wipe()
    #check direction
    if change < 0:
        direction = -1
        change = change*(-1)
    else:
        direction = 1
    #slide out
    this = f"{value}"
    for n in range(distance):
        print('\r' + n*' ' + f"{name} " + this, end = '')
        time.sleep(speed/distance)
    time.sleep(speed*0.4)
    #change
    for c in range(change):
        digits = len(list(this))
        print(digits*('\b' + '  ' + 2*'\b'), end='')
        value += direction
        this = f"{value}"
        print(this, flush = True, end='')
        time.sleep((0.5*speed)/change)
    #return slide
    time.sleep(speed*0.4)
    for n in range (distance):
        print('\r' + (6-n)*' ' + f"{name} " + this, end=(n+1)*' ' + (n+1)*'\b', flush = True)
        time.sleep(speed/distance)
    time.sleep(speed)
    return value

#Classes
class patch:
    def __init__(self, patchname, slots, sun, moist, chef=50, food=1):
        self.id = self
        self.name = patchname
        self.slots = slots
        self.sun = sun
        self.moist = moist
        self.chef = chef
        self.food = food
        self.plants = {}
        for s in range(slots):
            self.plants[s] = s

    def addplant(self, planted, replacement = None):
        for s in range(self.slots):
            if self.plants[s] == replacement:
                self.plants[s] = planted
                print("plant replaced")
                time.sleep(1)
                return
        for s in range(self.slots):
            if type(self.plants[s]) == int:
                self.plants[s] = planted
                print("plant added")
                time.sleep(1)
                return
        print("Error: no slot available")
        time.sleep(1)


    def cook(self):
        roll = random.randint(1,100)
        if roll <= self.chef:
            self.food += 1
        if roll == 1:
            self.food += 1

    def water(self, amount):
        self.moist += int(amount)

class plant:
    def __init__(self, name, type, radiance, thirst, info = "No entry yet", glamor = 2, basehp = 8):
        self.id = self
        self.name = name
        self.type = type
        self.rad = radiance
        self.thirst = thirst
        self.info = info
        #self.glamor = glamor
        self.basehp = basehp
        self.stagenames = [f"dead_{self.type}", "seed", "sprout", f"{self.name}", f"{self.name}+"]
        self.stages = {
            self.stagenames[0] : 0,
            self.stagenames[1] : 8,
            self.stagenames[2] : 16,
            self.stagenames[3] : 24,
            self.stagenames[4] : 32
        }

    def show(self,stage):
        art = plantart[self.stagenames[stage]]
        print(art)
        print(white, end = '')

class planted:
    def __init__(self, name, patch, plant, stage = 1):
        self.name = name
        self.where = patch  #where is it?
        self.what = plant   #what is it?
        self.stage = stage  #what stage is it at?
        self.stagename = self.what.stagenames[self.stage]
        self.growth = self.what.stages[self.stagename]   #how is it doing?
        self.maxhp = self.what.basehp + ((self.what.stages[self.stagename])/4)
        self.how = self.maxhp

    def grow(self):
        if self.stage == 0:
            return
        growth = 0
        #Photosynthesis:
        if self.where.sun >= self.what.rad:
            pow = 2
            self.how -= self.what.rad - self.where.sun    #solar damage
        else:
            pow = float(self.where.sun/self.what.rad)
        if self.where.moist > self.what.thirst*60:
            pow = pow/10    #drowning
            self.how -= 1
        else:
            if self.where.moist >= self.what.thirst and self.how <= self.maxhp/2:
                self.how += pow/2
                pow -= pow/2
                self.where.moist -= self.what.thirst
        #Growth
        if self.where.moist < self.what.thirst:
            self.how += self.where.moist - self.what.thirst
        eating = 0
        for n in range(self.where.food):
            if self.where.moist >= self.what.thirst:
                if self.what.stages[self.stagename] >= self.growth:
                    growth += pow
                    eating += 1
        self.where.food -= eating
        if self.where.moist > self.what.thirst:
            if self.how < self.maxhp:
                self.how += pow
                self.where.moist -= self.what.thirst

        self.growth += growth * (self.how/self.maxhp)
        if self.how - self.maxhp > 2:
            self.how -= 2
            self.maxhp += 1

        self.where.moist -= 1

        if self.how < 0:
            self.stage = 0 #yasd
        elif self.growth >= self.what.stages[self.what.stagenames[self.stage]] and self.stage !=4:
            self.stage += 1 #your plant is evolving!
            self.stagename = self.what.stagenames[self.stage]
            self.growth = 0 #reset xp
        
    def draw(self):
        art = plantart[self.what.stagenames[self.stage]]
        print(art)
        print(white, end = '')

def main():
    wipe()
    print(white)
    newy = 1
    today = 0
    garden_pea = plant("Garden Pea", "forb", 5, 3,
    "The garden pea knows it belongs in your garden, and has a storied history\n"
    +"as being a 'first plant' for many gardening enthusiasts. Apart from the\n"
    +"obvious benefits of having a plant that grows edible food, the peastalk\n"
    +"is also a great candidate for 'green fertilizer' which is when you use a\n"
    +"dead plant chopped into PEAces to fertilize soil, aPEAsing other plants.\n"
    +"It may seem violent, but it's a natural and quite PEAcefull clutivation\n"
    +"method"
    )
    lavender = plant("Lavender", "forb", 6, 2,
    "This beautiful flower is thought to be the source of the name for the\n"
    +"beautiful purple hue it is known for. While having limited practical\n"
    +"uses, beautiful flowers in your garden attracts just the right kind of\n"
    +"attention, by which I am obviously referring to bees. Lavender also\n"
    +"famously smells nice"
    )
    quadpot = patch("Quadpot", 4, 10, 4, 75, 1)
    starters = [garden_pea, lavender]
    starternames = []
    for s in starters:
        starternames.append(s.name)
    picking_starter = True
    while picking_starter == True:
        wipe()
        starterpick = menu("Choose what seed to plant first", starternames)
        for s in range(len(starters)):
            if starternames[s] == starterpick:
                starterplant = starters[s]
        print(starterplant.name)
        starterplant.show(4)
        print(starterplant.info)
        print()
        if "Yes" == menu(f"Make {starterplant.name} your first plant?"):
            picking_starter=False

    plantname = input("Name your first plant: ")
    first_plant = planted(plantname, quadpot, starterplant)
    arrival = first_plant
    quadpot.addplant(arrival)
    plantcount = 1
    playing = True
    slot_view = 0
    while playing == True:
        wipe()
        print(white, end = '')
        print(f"Day {today}")
        try:
            quadpot.plants[slot_view].draw()
        except AttributeError:
            print(3*'\n')
            print(10*' ' + "there is no plant")
            print(2*'\n')
            print(red + "____  _ __  _____ __")

        if quadpot.moist <= 3:
            print(red, end='')
            wet = "completely dry"
        elif quadpot.moist < 8:
            print(yellow, end='')
            wet = "a little dry"
        if quadpot.moist > 100:
            print(blue, end='')
            wet = "...more of a puddle really"
        elif quadpot.moist > 40:
            print(cyan, end='')
            wet = "soaking wet"
        elif quadpot.moist > 18:
            print(green, end='')
            wet = "quite wet"
        elif quadpot.moist <= 18 and quadpot.moist >= 8:
            print(green, end='')
            wet = "damp"
        print(f"The soil is {wet}" + white)
        try:
            if quadpot.plants[slot_view].how < quadpot.plants[slot_view].maxhp/5:
                print(blue + f"{quadpot.plants[slot_view].name}" +red+ " is looks pretty dead...")
            elif quadpot.plants[slot_view].how < quadpot.plants[slot_view].maxhp/2:
                print(blue+ f"{quadpot.plants[slot_view].name}"+yellow+" looks a little sad and withered")
            elif quadpot.plants[slot_view].how > quadpot.plants[slot_view].maxhp:
                print(green + f"{quadpot.plants[slot_view].name}"+green+" is vibrant and lively looking")
            else:
                print(blue + f"{quadpot.plants[slot_view].name}"+green+" is looking alive and well")
        except AttributeError:
            print("This slot of the quadpot is empty")
        print(white, end = '')
        options = ["Pass the time", "View a different slot", "Water Quadpot(tm)", "Plant a new seed", "Remove a plant"]
        #options.append("debug")
        print()
        opt = menu("   CULTIVATION ACTIONS:", options)

        if opt == "Pass the time":
            print("   PASS THE TIME:")
            print("Wait for ")
            alts = ("1","Don't wait any", "7", "6", "5", "4", "3", "2")
            days = cycle_txt(alts, " days" + reset)
            if days == "Don't wait any":
                days = 0
            else:
                days = int(days)
                for d in range(days):
                    quadpot.cook()
                    for p in range(quadpot.slots):
                        try:
                            quadpot.plants[p].grow()
                        except AttributeError:
                            pass
                today = drama_shift("Day", today, days)        

        elif opt == "Water Quadpot(tm)":
            print("   WATER QUADPOT(tm):")
            print(f"Add  ", end = '')
            pick = cycle_txt(["1", "10", "9", "8", "7", "6", "5", "4", "3", "2"], " dl of water to quadpot")
            print()
            quadpot.water(pick)
            print(blue + "Watering...", end = '')
            for _ in range(int(pick)):
                print(3*'\b' + 3*' ' + 3*'\b', end = '')
                tprint("...", 0.5/int(pick)+0.02,'')
                time.sleep(0.5/int(pick)+0.02)
            print("done!")
            time.sleep(1.5)

        elif opt == "Plant a new seed":
            print("   PLANT A NEW SEED:")
            if "Yes" == menu("Plant a new seed? (Note that all plants share resources)"):
                if plantcount > 3:
                    full_patch=(
                        f"{quadpot.name} does not have any more free slots available\n"
                        +"Would you like to replace one of the plants of this patch to\n"
                        +"to make room for a new one?"
                        )
                    if "No" == menu(full_patch):
                         skip = True
                    else:
                        candidates = []
                        for k in quadpot.plants.keys():
                            candidates.append(quadpot.plants[k].name)
                        candidates.append("Nevermind")
                        replacement = menu("Which plant do you wish to replace?", candidates)
                        if replacement == "Nevermind": skip = True
                        else:
                            skip = False
                            for pk in quadpot.plants.keys():
                                if quadpot.plants[pk].name == replacement:
                                    replacement = quadpot.plants[pk]
                                    break
                else:
                    skip = False
                    replacement = None
            if skip == False:
                shelf = []
                for s in starters:
                    shelf.append(s.name)
                seedpick = menu("Select your seed", shelf)
                for n in range(len(shelf)):
                    if seedpick == shelf[n-1]:
                        seedpick = starters[n-1]
                newname = input("Name your new plant: ")
                plantcount += 1
                arrival = globals() ["newplant_" + str(plantcount)] = planted(newname, quadpot, seedpick)
                quadpot.addplant(arrival, replacement)
                for pk in quadpot.plants.keys():
                    if quadpot.plants[pk] == arrival:
                        slot_view = int(pk)

        elif opt == "View a different slot":
            print("   VIEW A DIFFERENT SLOT:")
            choices = []
            for s in range(quadpot.slots):
                try:
                    choices.append(quadpot.plants[s].name)
                except AttributeError:
                    choices.append(f"Empty_{s}")
            selection = menu("Which slot in your Quadpot(tm) do you wish to display?", choices)
            for p in range(quadpot.slots):
                if type(quadpot.plants[p]) == int:
                    input("You haven't planted anything in that slot yet")
                    break
                elif quadpot.plants[p].name == selection:
                    selection = p
                    slot_view = selection
                    break

        elif opt == "Remove a plant":
            print("   REMOVE A PLANT:")
            if "Yes" == menu("Are you sure you want to remove one of your plants?"):
                suspects = []
                newy = newy +1
                for pk in quadpot.plants.keys():
                    if type(quadpot.plants[pk]) != int:
                        suspects.append(quadpot.plants[pk].name)
                culprit = menu("Which plant do you wish to remove?", suspects)
                for pk in quadpot.plants.keys():
                    if quadpot.plants[pk].name == culprit:
                        quadpot.addplant(newy,quadpot.plants[pk])
                        tprint("Plant removed")
                        time.sleep(1)
                        break
            else:
                pass

        elif opt == "debug":
            print("plant how: " + f"{arrival.how}")
            print("patch moist: " + f"{quadpot.moist}")
            print("patch content: " + f"{quadpot.plants}")
            print("growth: " + f"{arrival.growth}")
            print(f"{lavender.stagenames}")
            print(f"{lavender.stages}")
            print(plantart["Garden Pea"])
            input("[return]")

if __name__ == "__main__":
    main()
# Вы можете расположить сценарий своей игры в этом файле.

# Определение персонажей игры.
define vi = Character("Вика")
define fo = Character("Биг")
define bab = Character("Бэб")
define sch = Character("Ску")
define pho = Character("Фо")
define hot = Character("Хот")
define hom = Character("Хом")
define cac = Character("Как")
define vis = Character("Вис")
define med = Character("Мед")
define wish = Character("Виш")
define wor = Character("Вор")
define wok = Character("Вкок")
define me = Character("Сме")
define kom = Character("Кома")

image vika normal:
    "vika1"
    pause 0.5
    "vika2"
    pause 0.5
    "vika3"
    pause 0.5
    "vika4"
    pause 0.5
    "vika_blink"
    pause 0.5
    "vika2"
    pause 0.5
    "vika3"
    pause 0.5
    "vika4"
    pause 0.5
    repeat

image vika speech:
    "vika_speech1"
    pause 0.5
    "vika_speech2"
    pause 0.5
    "vika_speech3"
    pause 0.5
    "vika_speech4"
    pause 0.5
    "vika_speech_blink4"
    pause 0.5
    "vika_speech2"
    pause 0.5
    "vika_speech3"
    pause 0.5
    "vika_speech4"
    pause 0.5
    repeat

image bigfoot normal2:
    "ladybigfoot1"
    pause 0.6
    "ladybigfoot2"
    pause 0.6
    repeat

image bigfoot speech2:
    "ladybigfoot_speech1"
    pause 0.2
    "ladybigfoot_speech2"
    pause 0.2
    repeat
    
image bigfoot normal:
    "armless_idle1"
    pause 0.4
    "armless_idle2"
    pause 0.3
    "armless_idle3"
    pause 0.4
    "armless_idle2"
    pause 0.2
    repeat

image bigfoot speech:
    "armless_idle1"
    pause 0.2
    "armless_sp1"
    pause 0.2
    "armless_sp2"
    pause 0.2
    repeat
    

image baby1 normal:
    "baby_speech1"
    pause 0.3
    "baby_idle1"
    pause 0.3
    repeat

image baby2 normal:
    "baby_speech1b"
    pause 0.3
    "baby_idle1b"
    pause 0.3
    repeat

image baby3 normal:
    "baby_speech1c"
    pause 0.3
    "baby_idle1c"
    pause 0.3
    repeat

image baby4 normal:
    "baby_speech1h"
    pause 0.3
    "baby_idle1h"
    pause 0.3
    repeat
    
image baby1 speech:
    "baby_speech1"
    pause 0.1
    "baby_speech2"
    pause 0.2
    repeat

image baby2 speech:
    "baby_speech1b"
    pause 0.1
    "baby_speech2b"
    pause 0.2
    repeat
    
image baby3 speech:
    "baby_speech1c"
    pause 0.1
    "baby_speech2c"
    pause 0.2
    repeat

image baby4 speech:
    "baby_speech1h"
    pause 0.1
    "baby_speech2h"
    pause 0.2
    repeat

image baby1 normalhand:
    "baby_speech1hand"
    pause 0.3
    "baby_idle1hand"
    pause 0.3
    repeat

image baby2 normalhand:
    "baby_speech1handb"
    pause 0.3
    "baby_idle1handb"
    pause 0.3
    repeat

image baby3 normalhand:
    "baby_speech1handc"
    pause 0.3
    "baby_idle1handc"
    pause 0.3
    repeat

image baby4 normalhand:
    "baby_speech1handh"
    pause 0.3
    "baby_idle1handh"
    pause 0.3
    repeat
    
image baby1 speechhand:
    "baby_speech1hand"
    pause 0.1
    "baby_speech2hand"
    pause 0.2
    repeat

image baby2 speechhand:
    "baby_speech1handb"
    pause 0.1
    "baby_speech2handb"
    pause 0.2
    repeat

image baby3 speechhand:
    "baby_speech1handc"
    pause 0.1
    "baby_speech2handc"
    pause 0.2
    repeat

image baby4 speechhand:
    "baby_speech1handh"
    pause 0.1
    "baby_speech2handh"
    pause 0.2
    repeat
    
    
default baby_type = 1
    
image baby normalhand:
    "baby_speech1hand"
    pause 0.3
    "baby_idle1hand"
    pause 0.3
    repeat
    
image baby speechhand:
    "baby_speech1hand"
    pause 0.1
    "baby_speech2hand"
    pause 0.2
    repeat
    
image schoolboy normal:
    "schoolboynormal1"
    pause 0.4
    "schoolboynormal2"
    pause 0.4
    repeat
    
image schoolboy speech:
    "schoolboynormal1"
    pause 0.2
    "schoolboyspeech1"
    pause 0.2
    "schoolboyspeech2"
    pause 0.2
    repeat
    
image phone:
    "phonecall"
    
image bag:
    "leggamebag"

image hotdoug normal:
    "hotdoug1"
    pause 0.2
    "hotdougl"
    pause 0.2
    "hotdoug1"
    pause 0.2
    "hotdougr"
    pause 0.2
    repeat
    
image hotdoug speech:
    "hotdoug_speak1"
    pause 0.3
    "hotdoug1"
    pause 0.2
    "hotdoug_speak2"
    pause 0.3
    repeat
    
image homeless normal:
    "homeless1"
    pause 0.4
    "homeless12"
    pause 0.4
    repeat

image homeless speech:
    "homeless1"
    pause 0.2
    "homeless2"
    pause 0.2
    "homeless3"
    pause 0.2
    repeat
    

    
image cacti normal:
    "cactispeak1"
    pause 0.3
    "cacti2"
    pause 0.3
    "cactispeak1"
    pause 0.3
    "cacti1"
    pause 0.3
    repeat

image cacti speech:
    "cactispeak1"
    pause 0.3
    "cactispeak2"
    pause 0.3
    repeat

image cacti art:
    "cactiart"
    pause 0.3
    "cactiart2"
    pause 0.3
    repeat



image medic normal:
    "medic1"
    pause 0.4
    "medic2"
    pause 0.4
    repeat
    
image medic eye:
    "medic1e"
    pause 0.3
    "medic2e"
    pause 0.3
    repeat
    
image medic speech:
    "medictalk"
    pause 0.3
    "medic1"
    pause 0.3
    repeat

image wish normal:
    "wish1"
    
image wish speech:
    "wish1"
    pause 0.2
    "wish2"
    pause 0.2
    repeat

image wor normal:
    "worm1"
    pause 0.3
    "worm2"
    pause 0.3
    repeat

image wor speech:
    "worm2s"
    pause 0.2
    "worm2"
    pause 0.2
    repeat

image wok normal:
    "wcock1"

image wok speech:
    "wcock1"
    pause 0.4
    "wcock2"
    pause 0.4
    repeat    
    
image legydamagescrn:
    "legydamage"

image colba full:
    "colbafull1" 
    pause 0.1
    "colbafull2" 
    pause 0.1
    "colbafull3" 
    pause 0.1
    repeat   

image cooler full:
    "cooler1" 
    pause 0.05
    "cooler2" 
    pause 0.05
    "cooler3" 
    pause 0.05
    repeat        
    
image telekfull:
    "telek1" 
    pause 0.05
    "telek2" 
    pause 0.1
    "telek3" 
    pause 0.05
    repeat        

image smok:
    "smok1" 
    pause 0.1
    "smok2" 
    pause 0.1
    "smok3" 
    pause 0.1
    repeat 

image sparky:
    "spark1" 
    pause 0.1
    "spark2" 
    pause 0.1
    "spark3" 
    pause 0.1
    repeat          

image skeletik:
    "skeletik1"
    pause 0.5
    "skeletik2"
    pause 0.5
    repeat   
    
image mocha:
    "mocha1"
    pause 0.1
    "mocha2"
    pause 0.1
    "mocha3"
    pause 0.1
    "mocha4"
    pause 0.1
    repeat   
    
image moscitosidle:
    "moscito1"
    pause 0.1
    "moscito2"
    pause 0.1
    "moscito3"
    pause 0.1
    "moscito4"
    pause 0.1
    repeat  
    
image moscitosfat1:
    "images/sprite/moscito/moscitofat11.png"
    pause 0.2
    "images/sprite/moscito/moscitofat12.png"
    pause 0.2
    repeat

image moscitosfat2:
    "images/sprite/moscito/moscitofat21.png"
    pause 0.2
    "images/sprite/moscito/moscitofat22.png"
    pause 0.2
    repeat

image moscitosfat3:
    "images/sprite/moscito/moscitofat31.png"
    pause 0.2
    "images/sprite/moscito/moscitofat32.png"
    pause 0.2
    repeat

image moscitosfat4:
    "images/sprite/moscito/moscitofat41.png"
    pause 0.2
    "images/sprite/moscito/moscitofat42.png"
    pause 0.2
    repeat

image moscitosfat5:
    "images/sprite/moscito/moscitofat51.png"
    pause 0.2
    "images/sprite/moscito/moscitofat52.png"
    pause 0.2
    repeat
    
image deadsquito = ConditionSwitch(
    "not ojogh", "deadsquito_anim1",
    "ojogh", "deadsquito_anim2"
)

image deadsquito_anim1:
    "deadsquito1"
    pause 0.2
    "deadsquito2"
    pause 0.2
    repeat

image deadsquito_anim2:
    "deadsquito3"
    pause 0.3
    "deadsquito4"
    pause 0.3
    repeat
 
image cactusdamage1:
    "redly1"
    pause 0.1
    "redly2"
    pause 0.1
    repeat   
    
image bg stairsidle = Movie(size=(1440, 1080),
                            play="images/animation/stairsidle.ogv",
                            loop=True)
                            
image walker:
    "walker1"
    pause 0.15
    "walker2"
    pause 0.15
    "walker3"
    pause 0.15
    "walker4"
    pause 0.15
    "walker3"
    pause 0.15
    "walker2"
    pause 0.15
    repeat

image exitleft:
    "exitlef1"
    pause 0.3
    "exitlef2"
    pause 0.3
    repeat 
    
image exitup:
    "exitup1"
    pause 0.3
    "exitup2"
    pause 0.3
    repeat 
    
image tabachka = ConditionSwitch(
    "grob == False", "tabachkaemp",
    "grob == True",  "tabachkagrob"
)

image tabachkaart2 = ConditionSwitch(
    "grob == False", "tabachkaart2emp",
    "grob == True",  "tabachkaart2grob"
)
    
image doc = ConditionSwitch(
    "letter == 1", "doc2",
    "True", "doc1"
)

image doceng = ConditionSwitch(
    "letter == 1", "doc2eng",
    "True", "doc1eng"
)

image docua = ConditionSwitch(
    "letter == 1", "doc2ua",
    "True", "doc1ua"
)

    
# Ручки ручкм ручкм
define sumka = False
define sumkah = False

define ojog = False
define ojogh = False

define sticker = False
define stickere = False

define ukus = False
define ukush = False
define smash = False
define blu = False

define ampu = False
define ampuh = False


define pen = False
define penh = False

define broke = False
define brokeh = False

define cacti = False
define cactih = False

define menupause = True
define grob = False
default letter = 0


init python:
      def show_lhand():
        if not ojog and not ampu:
            renpy.show("lhanddefault1", at_list=[Position(ypos=1110)], layer="inyourface")
        if ojog and not ampu:
            renpy.show("lhanddefault2", at_list=[Position(ypos=1110)], layer="inyourface")
        if ampu and not ampuh:
            renpy.show("lhanddefault3", at_list=[Position(ypos=1110)], layer="inyourface")
        if ampuh:
            renpy.show("lhanddefault4", at_list=[Position(ypos=1110)], layer="inyourface")
            
        
        if ojogh and not ampu:
            renpy.show("laddhea3", at_list=[Position(ypos=1110)], layer="inyourface")
        if blu:
            renpy.hide("ladd7", layer="inyourface")
            renpy.show("ladd7", at_list=[Position(ypos=1110)], layer="inyourface")
        if ukus:
            renpy.hide("ladd5", layer="inyourface")
            renpy.show("ladd5", at_list=[Position(ypos=1110)], layer="inyourface")
        if ukush:
            renpy.hide("laddhea5", layer="inyourface")
            renpy.show("laddhea5", at_list=[Position(ypos=1110)], layer="inyourface")
        if sumka:
            renpy.hide("ladd1", layer="inyourface")
            renpy.show("ladd1", at_list=[Position(ypos=1110)], layer="inyourface")
        if sumkah:
            renpy.hide("laddhea1", layer="inyourface")
            renpy.show("laddhea1", at_list=[Position(ypos=1110)], layer="inyourface")
        if sticker:
            renpy.hide("ladd2", layer="inyourface")
            renpy.show("ladd2", at_list=[Position(ypos=1110)], layer="inyourface")
        if stickere:
            renpy.hide("ladd4", layer="inyourface")
            renpy.show("ladd4", at_list=[Position(ypos=1110)], layer="inyourface")
        if smash and ojogh and not ampu:
            renpy.hide("laddhea3", layer="inyourface")
            renpy.show("ladd6", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("laddhea3", at_list=[Position(ypos=1110)], layer="inyourface")
        if smash and not ojogh and not ampu:
            renpy.show("ladd6", at_list=[Position(ypos=1110)], layer="inyourface")
        
        
init python:
    def hide_lhand():
        images_to_hide = [
            "lhanddefault1", "lhanddefault2", "lhanddefault3", "lhanddefault4",
            "ladd1", "ladd2", "laddhea1", "laddhea3", "ladd4", "ladd5", "laddhea5, ladd6"
        ]
        for image in images_to_hide:
            renpy.hide(image, layer="inyourface")            

        
init python:
    def show_rhand():
        
        if pen and penh and broke and brokeh and cacti and cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("addhea2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("addhea3.2", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and not penh and broke and brokeh and cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("addhea2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.2", at_list=[Position(ypos=1110)], layer="inyourface")

            
        elif pen and penh and broke and not brokeh and cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.2", at_list=[Position(ypos=1110)], layer="inyourface")

            
        elif pen and not penh and broke and not brokeh and cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.2", at_list=[Position(ypos=1110)], layer="inyourface")
 
            
        elif pen and penh and not broke and not brokeh and cacti and not cactih:
            renpy.show("handdefault1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("addhea1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.1", at_list=[Position(ypos=1110)], layer="inyourface")

            
        elif pen and not penh and not broke and not brokeh and cacti and not cactih:
            renpy.show("handdefault1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.1", at_list=[Position(ypos=1110)], layer="inyourface")

                      
        elif pen and penh and broke and brokeh and cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("addhea2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.2", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and not penh and broke and brokeh and cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("addhea2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.2", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and penh and broke and not brokeh and cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.2", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and not penh and broke and not brokeh and cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.2", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and penh and not broke and not brokeh and cacti and not cactih:
            renpy.show("handdefault1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("addhea1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.1", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and not penh and not broke and not brokeh and cacti and not cactih:
            renpy.show("handdefault1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add3.1", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and penh and broke and brokeh and not cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("addhea2", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and not penh and broke and brokeh and not cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("addhea2", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and penh and broke and not brokeh and not cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and not penh and broke and not brokeh and not cacti and not cactih:
            renpy.show("handdefault2", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and penh and not broke and not brokeh and not cacti and not cactih:
            renpy.show("handdefault1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("addhea1", at_list=[Position(ypos=1110)], layer="inyourface")
            
        elif pen and not penh and not broke and not brokeh and not cacti and not cactih:
            renpy.show("handdefault1", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("add1", at_list=[Position(ypos=1110)], layer="inyourface")
        
        elif not pen and not penh and not broke and not brokeh and not cacti and not cactih:
            renpy.show("handdefault1", at_list=[Position(ypos=1110)], layer="inyourface")
        
        else:
             renpy.show("handdefault1", at_list=[Position(ypos=1110)], layer="inyourface")
        
init python:
    
    def hide_rhand():
        image_tags = [
            "handdefault1",
            "handdefault2",
            "add1",
            "addhea1",
            "add3.1",
            "addhea3.1",
            "add3.2",
            "addhea3.2",
            "addhea2",
            "add2",  # На всякий случай, если он есть
        ]
        
        for tag in image_tags:
            renpy.hide(tag, layer="inyourface")  






define homehand = False
init python:
    def show_lhandcig():
        # Сначала рука
        if ojog and not ampu:
            renpy.show("ciglhanddefault2", at_list=[Position(ypos=1110)], layer="inyourface")
        if ojog and homehand and not ampu:
            renpy.show("ciglhanddefault3", at_list=[Position(ypos=1110)], layer="inyourface")

        # Теперь остальные элементы
        if sumka:
            renpy.hide("ladd1", layer="inyourface")
            renpy.show("ladd1", at_list=[Position(ypos=1110)], layer="inyourface")
        if sumkah:
            renpy.hide("laddhea1", layer="inyourface")
            renpy.show("laddhea1", at_list=[Position(ypos=1110)], layer="inyourface")
        if ojogh and not ampu:
            renpy.hide("laddhea3", layer="inyourface")
            renpy.show("laddhea3", at_list=[Position(ypos=1110)], layer="inyourface")
        if ukus:
            renpy.hide("ladd5", layer="inyourface")
            renpy.show("ladd5", at_list=[Position(ypos=1110)], layer="inyourface")
        if ukush:
            renpy.hide("laddhea5", layer="inyourface")
            renpy.show("laddhea5", at_list=[Position(ypos=1110)], layer="inyourface")
        if sticker:
            renpy.hide("ladd2", layer="inyourface")
            renpy.show("ladd2", at_list=[Position(ypos=1110)], layer="inyourface")
        if stickere:
            renpy.hide("ladd4", layer="inyourface")
            renpy.show("ladd4", at_list=[Position(ypos=1110)], layer="inyourface")
        if smash and ojogh and not ampu:
            renpy.hide("laddhea3", layer="inyourface")
            renpy.show("ladd6", at_list=[Position(ypos=1110)], layer="inyourface")
            renpy.show("laddhea3", at_list=[Position(ypos=1110)], layer="inyourface")
        if smash and not ojogh and not ampu:
            renpy.hide("ladd6", layer="inyourface")
            renpy.show("ladd6", at_list=[Position(ypos=1110)], layer="inyourface")
        if homehand:
            renpy.hide("ciglhanddefault3", layer="inyourface")
            renpy.show("ciglhanddefault3", at_list=[Position(ypos=1110)], layer="inyourface")
            
init python:
    def hide_lhandcig():
        images_to_hide = [
            "lhanddefault1", "lhanddefault2", "lhanddefault3", "lhanddefault4",
            "ladd1", "ladd2", "laddhea1", "laddhea3", "ladd4", "ladd5", "laddhea5, ladd6, ciglhanddefault3, ciglhanddefault2"
        ]
        for image in images_to_hide:
            renpy.hide(image, layer="inyourface")   
        renpy.hide("ciglhanddefault3", layer="inyourface")
        renpy.hide("ciglhanddefault2", layer="inyourface")
        renpy.hide("ladd6", layer="inyourface")
        renpy.hide("laddhea3", layer="inyourface")
            

init python:
    def show_lhandcig2():
        pos = Position(xpos=0.55, ypos=1050)  # смещаем все изображения
        # Сначала рука
        if ojog and homehand:
            renpy.show("ciglhanddefault4", at_list=[pos], layer="inyourface")

        # Теперь остальные элементы
        if smash and ojogh:
            renpy.hide("laddhea3", layer="inyourface")
            renpy.show("ladd6", at_list=[pos], layer="inyourface")
            renpy.show("laddhea3", at_list=[pos], layer="inyourface")
        if ojogh and not smash:
            renpy.hide("laddhea3", layer="inyourface")
            renpy.show("laddhea3", at_list=[pos], layer="inyourface")
        if homehand:
            renpy.hide("ciglhanddefault3", layer="inyourface")
            renpy.show("ciglhanddefault3", at_list=[pos], layer="inyourface")
            
init python:
    def hide_lhandcig2():
        images_to_hide = [
            "lhanddefault1", "lhanddefault2", "lhanddefault3", "lhanddefault4",
            "ladd1", "ladd2", "laddhea1", "laddhea3", "ladd4", "ladd5", "laddhea5, ladd6, ciglhanddefault3, ciglhanddefault2"
        ]
        for image in images_to_hide:
            renpy.hide(image, layer="inyourface")   
        renpy.hide("ciglhanddefault3", layer="inyourface")
        renpy.hide("ciglhanddefault2", layer="inyourface")
        renpy.hide("ladd6", layer="inyourface")
        renpy.hide("laddhea3", layer="inyourface")
        renpy.hide("ciglhanddefault4", layer="inyourface")
        
        
# Вместо использования оператора image можете просто
# складывать все ваши файлы изображений в папку images.
# Например, сцену bg room можно вызвать файлом "bg room.png",
# а eileen happy — "eileen happy.webp", и тогда они появятся в игре.

# Музыка и звуки
define audio.clock = "sound/clock.ogg"
define audio.heal = "sound/heal.ogg"
define audio.damage = "sound/damage.ogg"
define audio.tdamage = "sound/takendamage.ogg"
define audio.bagsound = "sound/bagsound.ogg"
define audio.boxdrop= "sound/boxdrop.ogg"
define audio.cash= "sound/cash.ogg"
define audio.harcho= "sound/harcho.ogg"
define audio.fart= "sound/fart.ogg"
define audio.openhorse= "sound/openhorse.ogg"
define audio.bulb= "sound/bulb.ogg"
define audio.bulbcomplete= "sound/bulbcomplete.ogg"
define audio.coolerstart= "sound/coolerstart.ogg"
define audio.coolerend= "sound/coolerend.ogg"
define audio.train= "sound/train.ogg"


define audio.vikaost = "music/cumshaft.ogg"
define audio.footost = "music/stinkyfeet.ogg"
define audio.babyost = "music/wawawawa.ogg"
define audio.schoolost = "music/tomas.ogg"
define audio.alert = "music/alert.ogg"
define audio.rain1 = "music/rain1.ogg"
define audio.hotdougost = "music/sosiska.ogg"

# Игра начинается здесь:
label start:
    $ _preferences.fullscreen = False
    $ handdamage = 0
    $ handheal = 0
    
    $ persistent.parallax_on = True
    show screen esc_quit_overlay
    show screen block_right_click
    
    $ mouse_visible = False
    scene black
    pause(9)
    
    
    play music loser fadein 2.0
    jump street
    
label tabbie:
    show screen slon with fade
    show screen custom_cursor 
    while menupause:
        $ renpy.pause(0.1, hard=True)
    return
    
label tabbie2:
    show screen slon
    show screen custom_cursor 
    while menupause:
        $ renpy.pause(0.1, hard=True)
    return
    
label language_choiceeng:

    menu(prefix="choice_right"):
        "Set english{image=images/icons/engls.png}{image=images/icons/engls2.png} language?"

        " Yes{image=images/icons/yep.png}":
            scene black
            $ renpy.change_language("english")
            jump street

        " No{image=images/icons/nope.png}":
            scene black
            jump tabbie2
    return
    
label language_choiceru:

    menu(prefix="choice_right"):
        "Установить русский{image=images/icons/ruski.png} язык?"

        " Да{image=images/icons/yep.png}":
            $ renpy.change_language("None")
            scene black
            
            jump street

        " Нет{image=images/icons/nope.png}":
            scene black
            jump tabbie2
    return
    
label language_choiceua:

    menu(prefix="choice_right"):
        "Установити українську{image=images/icons/ukrainski.png} мову?"

        " Так{image=images/icons/yep.png}":
            $ renpy.change_language("ukrainian")
            scene black
            
            jump street

        " Ні{image=images/icons/nope.png}":
            scene black
            jump tabbie2
    return
    
label street:
    hide screen slon
    hide screen custom_cursor 
    stop music fadeout 2.0
    hide screen custom_cursor 
    scene black
    pause(1.5)
    if _preferences.language == "None":
        scene intro0eng with fade
        $ renpy.pause(6, hard=True)
    
        scene intro1eng with fade
        $ renpy.pause(6, hard=True)
    
        scene intro2eng with fade
        $ renpy.pause(6, hard=True)
        
    elif _preferences.language == "ukrainian":
        scene intro0ua with fade
        $ renpy.pause(6, hard=True)
    
        scene intro1ua with fade
        $ renpy.pause(6, hard=True)
    
        scene intro2ua with fade
        $ renpy.pause(6, hard=True)
    else: 
        scene intro0eng with fade
        $ renpy.pause(6, hard=True)
    
        scene intro1eng with fade
        $ renpy.pause(6, hard=True)
    
        scene intro2eng with fade
        $ renpy.pause(6, hard=True)
    
    jump outside
    
label outside:
    play music nosy
    $ mouse_visible = True
    show screen vikusik_screen
    scene onlayer farback
    scene onlayer back
    scene onlayer hand
    scene onlayer front
    scene onlayer inyourface
    scene onlayer addon
    $ handdamage = 0
    $ handheal = 0
    $ sumka = False
    $ sumkah = False

    $ ojog = False
    $ ojogh = False

    $ sticker = False
    $ stickere = False

    $ ukus = False
    $ ukush = False
    $ smash = False
    $ blu = False

    $ ampu = False
    $ ampuh = False


    $ pen = False
    $ penh = False

    $ broke = False
    $ brokeh = False

    $ cacti = False
    $ cactih = False
    hide screen block_mouse_clicks

    $ config.keymap['dismiss'] = [ 'mouseup_1', 'K_RETURN', 'K_SPACE', 'K_KP_ENTER' ]
    
    while menupause:
        $ renpy.pause(0.1, hard=True)
    jump vikusik
    
    return
        

    
label vikusik:
    
    $ mouse_visible = False
    stop music
    play sound clock
    scene time1600
    $ renpy.pause(1.1, hard=True)
    $ mouse_visible = True
    
    scene tabachka onlayer farback at Position(ypos = 1080)
    show vika normal onlayer back at Position(ypos = 1100)
    show kassa onlayer front at Position(ypos = 1110)
    play music vikaost
    $ show_lhand()
    $ show_rhand() 

        
    window hide
    $ renpy.pause ()
    window show
    show vika speech onlayer back at Position(ypos = 1100)
    vi "{cps=20}'Oh, hello!'{/cps}"
    vi "{cps=20}'Welcome back! {w=0.5}\nI'm glad to see you're \nworking with us again.'{/cps}"
    show vika normal onlayer back at Position(ypos = 1100)

    menu(prefix="choice_right"):
        "'Welcome back! \nI'm glad to see you're \nworking with us again.'"

        "Me too":
            jump miss

        "...":
            jump silent


label miss:
    me "{cps=20}'I'm glad to see you too.'{/cps}"
    jump paper
    return

label silent:
    "{cps=8}'...'{/cps}"
    jump paper
    return

label paper:
    show vika speech onlayer back at Position(ypos = 1100)
    vi "{cps=20}'I didn't think you'd decide to come back.'{/cps}"
    vi "{cps=20}'Though... {w=0.4} I guess nobody comes back here by choice.'{/cps}"
    vi "{cps=20}'But you've worked here before, so you know how things work.'{/cps}"
    show vika_paper onlayer back at Position(ypos = 1100)
    vi "{cps=20}'Even so, you'll have to sign the contract again.'{/cps}"
    vi "{cps=20}'Here, I've prepared \nall the necessary paperwork.'{/cps}"
    $ mouse_visible = False
    $ renpy.pause(0.01, hard=True)
    if _preferences.language == "None":
        scene doceng onlayer inyourface at Position(ypos = 1080)
        
    elif _preferences.language == "ukrainian":
        scene docua onlayer inyourface at Position(ypos = 1080)
        
    else:
        scene doceng onlayer inyourface at Position(ypos = 1080)
    
    show screen custom_cursor1

    window hide
    
    "Leave your signature."
    show screen mouse_draw
    $ renpy.pause()
    hide screen mouse_draw
    jump vika2
    return
    

label vika2:
    $ handdamage += 1

    $ mouse_visible = True
    scene onlayer inyourface
    hide screen custom_cursor1
    window hide
    scene tabachka onlayer farback at Position(ypos = 1080)
    show vika normal onlayer back at Position(ypos = 1100)
    show kassa onlayer front at Position(ypos = 1110)
    $ pen = True
    $ show_lhand()
    $ show_rhand()   
    show vika_paper onlayer back at Position(ypos = 1100)
    play sound tdamage
    show screen damage_flash1
    pause 0.07
    show screen damage_flash2
    pause 0.07
    show screen damage_flash3
    $ renpy.pause (2)
    window show
    
    menu(prefix="choice_right"):
        "{cps=20}You accidentally cut yourself on a piece of paper. \nApply a bandage?{/cps}"

        "No":
            jump porez

        "Yes":
            jump porezh
            
    
    
label porezh:
    $ handheal += 1
    
    "{cps=20}You applied a bandage. \nHope that helps.{/cps}"
    play sound heal
    $ penh = True
    $ show_rhand()  
    window hide
    pause 2 
    jump vika_final
    return
    
label porez:
    "{cps=20}You don't care about your own health.{/cps}"
    play sound damage
    window hide
    pause 2
    jump vika_final
    return
    
label vika_final:
    scene tabachka onlayer farback at Position(ypos = 1080)
    show vika speech onlayer back at Position(ypos = 1100)
    show kassa onlayer front at Position(ypos = 1110)
    $ pen = True
    $ show_lhand()
    $ show_rhand()   
    show vika_paper onlayer back at Position(ypos = 1100)
    
    vi "{cps=20}'Now you're part of \nour little family again.'{/cps}"
    vi "{cps=20}'Everything's familiar by now, right?'{/cps}"
    vi "{cps=20}'Have a good shift.'{/cps}"
    $ letter += 1
    
    
    
    
    
    jump footintro
    
    return




label footintro:
    $ mouse_visible = False
    stop music
    play sound clock
    window hide
    scene time1623 onlayer inyourface 
    $ renpy.pause(1.1, hard=True)
    hide vika_paper onlayer back at Position(ypos = 1100)
    hide vika normal onlayer back at Position(ypos = 1100)
    $ mouse_visible = True
    scene onlayer inyourface
    scene tabachka onlayer farback at Position(ypos = 1080)
    show bigfoot normal onlayer back at Position(ypos = 1100)
    show kassa onlayer front at Position(ypos = 1110)
    play music footost
    $ show_lhand()
    $ show_rhand() 

        
    window hide
    $ renpy.pause ()
    window show
    show bigfoot speech onlayer back at Position(ypos = 1100)
    fo "{cps=20}'Well, hello there, youngsters!'{/cps}"
    fo "{cps=20}'Still hanging around in this shitty little kiosk?'{/cps}"
    hide bigfoot speech onlayer back at Position(ypos = 1100)
    show bigfoot normal onlayer back at Position(ypos = 1100)
    menu(prefix="choice_right"):
        "'Still hanging around in this shitty little kiosk?'"

        "Yes":
            jump foothello

        "...":
            jump footsilent
            
    
    
label foothello:
    me "{cps=20}'Hello. Yes, still here.'{/cps}"
    jump footmain
    return
    
label footsilent:
    "{cps=8}'...'{/cps}"
    jump footmain
    return
    
label footmain:
    hide bigfoot normal onlayer back at Position(ypos = 1100)
    show bigfoot speech onlayer back at Position(ypos = 1100)
    fo "{cps=20}'I thought you'd found yourself \na decent job by now.'{/cps}"
    fo "{cps=20}'Guess it wasn't meant to be.'{/cps}"
    fo "{cps=10}{sc=7}'HAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHA'{/sc}{/cps}"
    fo "{cps=20}'Well, I missed your stupid face.'{/cps}"
    fo "{cps=20}'Grab me a pack of Milder Extra, \nwhile I'm still being nice.'{/cps}"

    scene sigi onlayer inyourface
    $ mouse_visible = False
    $ renpy.pause(0.01, hard=True)
    window hide None
    
    show screen custom_cursor 
    
    
    
    $ correct_choice = False
    $ invalid_pressed = False
    

       
    label map_loop:

    call screen map_with_choices

    #  Повторно показать кастомный курсор, потому что call screen его убирает


    if correct_choice:
        play sound cash
        jump footbuy

    if invalid_pressed:
        "{cps=20}That's not what the customer asked for.{/cps}"
        $ invalid_pressed = False
        jump map_loop


    return

label footbuy:
    $ mouse_visible = True
    hide screen custom_cursor 
    scene onlayer inyourface
    scene tabachka onlayer farback at Position(ypos = 1080)
    show bigfoot normal onlayer back at Position(ypos = 1100)
    show kassa onlayer front at Position(ypos = 1110)
    $ show_lhand()
    $ show_rhand() 
    window show
    show bigfoot speech onlayer back at Position(ypos = 1100)
    fo "{cps=20}'Are you always this slow,\nor am I making you nervous?'{/cps}"
    show ladybigfootbag onlayer back at Position(ypos = 1100)
    fo "{cps=20}'Here's my bag,\nput the cigarettes and the change in here.'{/cps}"
    fo "{cps=20}'And hurry up! {w=0.5}\nI've got people waiting for me at the counter.'{/cps}"
    jump legygame
    return
    
    
label legygame:
    window hide None
    
    hide screen block_right_click
    $ mouse_visible = False
    $ renpy.pause(0.01, hard=True)
    show screen mouse_mover
    show screen custom_cursorbag
    
    
    
    show screen baggame
    show screen baggy
    
    pause
    return
    
    
label legygamefail:
    show screen block_right_click
    hide screen custom_cursorbag
    hide screen baggame
    hide screen baggy

    play sound boxdrop
    scene legyfail1 onlayer inyourface at Position(ypos = 1080)
    $ renpy.pause (0.07)

    scene legyfail4 onlayer inyourface at Position(ypos = 1080)
    $ renpy.pause (4)
    "{cps=20}You dropped the pack of cigarettes. \nWhat a shame.{/cps}"
    window hide
    $ renpy.pause (2)
    
    jump legy_final2
    return
    
label legygamefail2:
    show screen block_right_click
    hide screen custom_cursorbag
    hide screen baggame
    hide screen baggy

    play sound boxdrop
    scene legyfail2 onlayer inyourface at Position(ypos = 1080)
    $ renpy.pause (0.07)

    scene legyfail3 onlayer inyourface at Position(ypos = 1080)
    $ renpy.pause (4)
    "{cps=20}You dropped the pack of cigarettes. \nWhat a shame.{/cps}"
    window hide
    $ renpy.pause (2)
    
    jump legy_final2
    return
    
label legygamesuccess:
    $ handdamage += 1
    
    show screen block_right_click
    show legydamagescrn
    hide screen custom_cursorbag
    hide screen baggame
    hide screen baggy

    play sound tdamage
    show screen damage_flash4
    pause 0.07
    show screen damage_flash5
    pause 0.07
    show screen damage_flash6
    scene legydamagescrn onlayer inyourface at Position(ypos = 1080)
    play sound bagsound
    $ renpy.pause (6)
    hide legydamagescrn onlayer inyourface at Position(ypos = 1080)
    hide bigfoot speech onlayer back at Position(ypos = 1100)
    show bigfoot normal onlayer back at Position(ypos = 1100)
    show ladybigfootbag2 onlayer back at Position(ypos = 1100)
    $ mouse_visible = True
    $ sumka = True
    $ show_lhand()
    $ show_rhand()
    $ renpy.pause (2)
    menu(prefix="choice_right"):
        "{cps=20}Your hand got caught in the zipper. \nApply some bandages?{/cps}"

        "No":
            jump sumka

        "Yes":
            jump sumkah
            
    
    
label sumkah:
    $ handheal += 1
    
    "{cps=20}You applied some bandages. \nHope that helps.{/cps}"
    play sound heal
    $ sumkah = True
    $ show_lhand()  
    window hide
    pause 2 
    jump legy_final
    return
    
label sumka:
    "{cps=20}You don't care about your own health.{/cps}"
    play sound damage
    window hide
    pause 2
    jump legy_final
    return
    
label legy_final:
    hide bigfoot normal onlayer back at Position(ypos = 1100)
    show bigfoot speech onlayer back at Position(ypos = 1100)
    show ladybigfootbag2 onlayer back at Position(ypos = 1100) zorder 500
    $ mouse_visible = True
    fo "{cps=20}'Son of a bitch!!!'{/cps}"
    fo "{cps=20}'You've gotten blood all over my bag. {w=0.5}\nHow am I supposed to clean this now?'{/cps}"
    fo "{cps=20}'Pathetic. {w=0.5}\nWhere do they even find idiots like you?'{/cps}"
    jump baby_intro
    return
    
label legy_final2:
    hide bigfoot normal onlayer back at Position(ypos = 1100)
    hide legyfail1 onlayer inyourface at Position(ypos = 1080)
    hide legyfail2 onlayer inyourface at Position(ypos = 1080)
    hide legyfail3 onlayer inyourface at Position(ypos = 1080)
    hide legyfail4 onlayer inyourface at Position(ypos = 1080)
    show bigfoot speech onlayer back at Position(ypos = 1100)
    show ladybigfootbag onlayer back at Position(ypos = 1100) zorder 500
    $ mouse_visible = True
    fo "{cps=20}'Pathetic.'{/cps}"
    fo "{cps=20}'It's hard to find an idiot as useless as you.'{/cps}"
    fo "{cps=20}'I'm speechless.'{/cps}"
    
    jump baby_intro
    return
    
label baby_intro:
    $ baby_type = renpy.random.randint(1,4)
    hide legydamagescrn
    hide tabachka onlayer farback at Position(ypos = 1080)
    hide kassa onlayer front at Position(ypos = 1110)
    hide bigfoot speech onlayer back at Position(ypos = 1100)
    hide ladybigfootbag onlayer back at Position(ypos = 1100) zorder 500
    hide ladybigfootbag2 onlayer back at Position(ypos = 1100) zorder 500
    $ mouse_visible = False
    stop music
    play sound clock
    scene time1736 onlayer inyourface
    $ renpy.pause(1.1, hard=True)
    $ mouse_visible = True
    hide time1736 onlayer inyourface
    scene tabachka onlayer farback at Position(ypos = 1080)
    show expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    show kassa onlayer front at Position(ypos = 1110)
    play music babyost
    $ show_lhand()
    $ show_rhand() 

        
    window hide
    $ renpy.pause ()
    window show
    show expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    bab "{cps=20}'Hey, kid.'{/cps}"
    
    hide expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    menu(prefix="choice_right"):
        "'Hey, kid.'"

        "Hello":
            jump babhello

        "...":
            jump babsilent
            
    
    
label babhello:
    me "{cps=20}'Hello. \nHow can I help you?'{/cps}"
    hide expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    
    bab "{cps=20}'Are you always this formal? {w=0.5}\nI'm not the damn tax office.'{/cps}"
    jump babmain
    return
    
label babsilent:
    "{cps=8}'...'{/cps}"
    hide expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    bab "{cps=20}'Didn't anyone teach you how to say hello?'{/cps}"
    jump babmain
    return
    
label babmain:
    bab "{cps=20}'Man, you've really got it all figured out. {w=0.5}Seriously.'{/cps}"
    bab "{cps=20}'You know how it goes. {w=0.5}Sometimes you're sitting there after a workout,\neating your bland-ass chicken breast, and you start thinking:'{/cps}"
    bab "{cps=20}'What the fuck am I even doing all this for?'{/cps}"
    bab "{cps=20}'Everyone around you just lives however the hell they want.'{/cps}"
    bab "{cps=20}'They're clueless, lazy, eating garbage,\nand they're perfectly happy.'{/cps}"
    bab "{cps=20}'And here I am, busting my ass,\nwith goals, ambitions, always chasing progress.'{/cps}"
    bab "{cps=20}'And you? Just standing here,\nbreathing dust and scratching your balls.'{/cps}"
    bab "{cps=20}'Employee of the fucking year.'{/cps}"
    bab "{cps=20}'Ever thought about hanging\nyour portrait on the wall?'{/cps}"

    bab "{cps=20}'So this is really as far as\nyou're ever gonna get in life?'{/cps}"
    bab "{cps=20}'Get back to work, bro. Don't get distracted. {w=0.5}\nCustomers, schedules, efficiency.'{/cps}"
    bab "{cps=20}'If not you, who's gonna put up\nwith all this shit?'{/cps}"
    bab "{cps=20}'Alright, I've been running my mouth long enough.'{/cps}"
    bab "{cps=20}'Give me a pack of Sentel Premium.'{/cps}"
    scene sigi onlayer inyourface
    $ mouse_visible = False
    $ renpy.pause(0.01, hard=True)
    show screen custom_cursor  
    window hide
    
    
    
    $ correct_choice = False
    $ invalid_pressed = False
    

      
    label map_loopbab:

    call screen map_with_choicesbab

    #  Повторно показать кастомный курсор, потому что call screen его убирает


    if correct_choice:
        play sound cash
        jump babcrush

    if invalid_pressed:
        "{cps=20}That's not what the customer asked for.{/cps}"
        $ invalid_pressed = False
        jump map_loopbab


    return
    
label babcrush:
    $ mouse_visible = True
    hide screen custom_cursor 
    scene onlayer inyourface
    scene tabachka onlayer farback at Position(ypos = 1080)
    
    show kassa onlayer front at Position(ypos = 1110)
    $ show_lhand()
    $ show_rhand() 
    window show

    bab "{cps=20}'Thanks, man. {w=0.5}\nYou're really at the top of your game today.'{/cps}"
    bab "{cps=20}'I actually felt successful\nstanding next to you.'{/cps}"
    bab "{cps=20}'Come on, don't cry.'{/cps}"
    bab "{cps=20}'Let's make peace. {w=0.5}\nYou know, be friends and all that. {w=0.5}Here, take this.'{/cps}"
    hide expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    hide expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d normalhand" % baby_type onlayer back at Position(ypos=1100)
    
    
    show baby_handshake onlayer addon at Position(ypos = 1100) 
    window hide
    pause 2
    hide expression "baby%d normalhand" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d speechhand" % baby_type onlayer back at Position(ypos=1100)
    bab "{cps=20}'So?'{/cps}"
    hide expression "baby%d speechhand" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d normalhand" % baby_type onlayer back at Position(ypos=1100)
    menu(prefix="choice_right"):
        "'So?'"

        "Shake hands":
            jump babhandshake

        "Refuse ":
            jump babreject
            
    
    
label babhandshake:
    $ handdamage += 2

    window hide
    pause 2
    hide baby_handshake onlayer addon at Position(ypos = 1100) 
    $ hide_rhand()
    show handshake1 onlayer addon at Position(ypos = 1100) 
    pause 3
    hide handshake1 onlayer addon at Position(ypos = 1100) 
    hide expression "baby%d normalhand" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    play sound tdamage
    show screen damage_flash7
    pause 0.07
    show screen damage_flash8
    pause 0.07
    show screen damage_flash9
       
    
    
    $ broke = True
    $ show_rhand()
    pause 2
    menu(prefix="choice_right"):
        "{cps=20}Your hand has been broken. \nApply a bandage?{/cps}"

        "No":
            jump broke

        "Yes":
            jump brokeh
            
    
    
label brokeh:
    $ handheal += 2
    
    "{cps=20}You applied a bandage. \nHope that helps.{/cps}"
    play sound heal
    $ brokeh = True
    $ show_rhand()  
    window hide
    pause 2 
    jump babyfinal
    return
    
label broke:
    "{cps=20}You don't care about your own health.{/cps}"
    play sound damage
    window hide
    pause 2
    jump babyfinal
    return
    
label babyfinal:
    hide expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    bab "{cps=20}'God, I'm fucking awesome.'{/cps}"
    
    hide expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    hide expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    jump vapeintro
    return
    
label babreject:
    hide expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    hide baby_handshake onlayer addon at Position(ypos = 1100) 
    bab "{cps=20}'Whoa. Did I hurt your feelings?'{/cps}"
    pause 1
    play sound harcho
    hide expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    show screen harchok
    
    pause 3
    hide expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    show expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    bab "{cps=20}'God, I'm fucking awesome.'{/cps}"
    
    hide screen harchok
    hide expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    hide expression "baby%d speech" % baby_type onlayer back at Position(ypos=1100)
    hide expression "baby%d normal" % baby_type onlayer back at Position(ypos=1100)
    
    jump vapeintro
    return

label vapeintro:
    hide expression "baby%d normalhand" % baby_type onlayer back at Position(ypos=1100)
    hide tabachka onlayer farback at Position(ypos = 1080)
    hide kassa onlayer front at Position(ypos = 1110)
    
    $ mouse_visible = False
    stop music
    play sound clock
    scene time1818 onlayer inyourface
    $ renpy.pause(1.1, hard=True)
    $ mouse_visible = True
    hide time1818 onlayer inyourface
    scene tabachka onlayer farback at Position(ypos = 1080)
    show schoolboy normal onlayer back at Position(ypos = 1100)
    show kassa onlayer front at Position(ypos = 1110)
    play music schoolost
    $ show_lhand()
    $ show_rhand() 
    
    $ renpy.pause ()
    window show
    hide schoolboy normal onlayer back at Position(ypos = 1100)
    show schoolboy speech onlayer back at Position(ypos = 1100)
    sch "{cps=20}'Uhhh... H-hello.'{/cps}"
    
    hide schoolboy speech onlayer back at Position(ypos = 1100)
    show schoolboy normal onlayer back at Position(ypos = 1100)
    menu(prefix="choice_right"):
        "'Uhhh... H-hello.'"

        "Hey":
            jump schoolhi
            return

        "...":
            jump schoolignor
            return
            
label schoolhi:
    me "{cps=20}'Hey!'{/cps}"
    jump schoolmain
    return
    
label schoolignor:
    "{cps=8}'...'{/cps}"
    jump schoolmain
    return
    
label schoolmain:
    hide schoolboy normal onlayer back at Position(ypos = 1100)
    show schoolboy speech onlayer back at Position(ypos = 1100)
    sch "{cps=20}'Listen, so... I've got,\nuh, kind of a problem.'{/cps}"
    sch "{cps=20}'So, I bought something here...\nlike, about a month ago, I think...'{/cps}"
    sch "{cps=20}'A Smokeon Zero.{w=0.5}\nYou know, that little colorful one,\nwith the glitter and everything.'{/cps}"
    sch "{cps=20}'So, yeah. {w=0.5}\nIt... well... I think it's dead.'{/cps}"
    sch "{cps=20}'I press the button — it kinda blinks,\nbut... well, nothing happens.'{/cps}"
    sch "{cps=20}'No smoke, no vapor...\njust, uh... like a flashlight.'{/cps}"
    sch "{cps=20}'It's just, damn...\nit's practically brand new.'{/cps}"
    sch "{cps=20}'It was still under warranty. {w=0.5}\nWell, I think it was.'{/cps}"
    sch "{cps=20}'Anyway, it started acting up\nlast week.'{/cps}"
    sch "{cps=20}'And yesterday it just completely died. {w=0.5}\nLike, totally dead.'{/cps}"
    sch "{cps=20}'Is there any way you could replace it?{w=0.5}\nOr at least fix it...?'{/cps}"
    hide schoolboy speech onlayer back at Position(ypos = 1100)
    show schoolboy normal onlayer back at Position(ypos = 1100)
    menu(prefix="choice_right"):
        "'Is there any way you could replace it?{w=0.5}\nOr at least fix it...?'"

        "Receipt?":
            jump schoolchek
            return

        "Damage? ":
            jump schoolcrush
            return
            
label schoolchek:
    me "{cps=20}'Do you still have the receipt?'{/cps}"
    hide schoolboy normal onlayer back at Position(ypos = 1100)
    show schoolboy speech onlayer back at Position(ypos = 1100)
    sch "{cps=20}'I think I had it in my pocket,\nbut then I threw my jeans in the wash...'{/cps}"
    sch "{cps=20}'Well, there are, like, some pieces left...\nI could try putting them back together if you really need it.'{/cps}"
    jump schoolrepair
    return
    
label schoolcrush:
    me "{cps=20}'Was it damaged at all?\nDid you maybe drop it somewhere?'{/cps}"
    hide schoolboy normal onlayer back at Position(ypos = 1100)
    show schoolboy speech onlayer back at Position(ypos = 1100)
    sch "{cps=20}'Well, maybe a couple of times...'{/cps}"
    sch "{cps=20}'It's not like it should break\njust from that, right'{/cps}"
    jump schoolrepair
    return
    
transform swipe_down:
      easein 0.5 ypos 2000 
    
label schoolrepair:
    sch "{cps=20}'Maybe I'm just being stupid,\nand it's nothing serious.'{/cps}"
    show schoolboyvape onlayer back at Position(ypos = 1100)
    
    sch "{cps=20}'Here, take a look for yourself...'{/cps}"
    hide schoolboyvape onlayer back at Position(ypos = 1100)
    

    $ bolt1_pressed = False
    $ bolt2_pressed = False
    $ bolt3_pressed = False
    $ bolt4_pressed = False
    $ shmarkli1_pressed = False
    $ shmarkli2_pressed = False
    $ shmarkli3_pressed = False
    $ colba_clicks = 0
    $ colba_stage = 1
    $ colba_last_click_time = time.time()

    $ hide_rhand()
    $ hide_lhand()
    window hide
    show handvape onlayer addon at Position(ypos = 1100)
    show plata onlayer addon at Position(ypos = 1100)
    show telek1 onlayer addon at Position(ypos = 1100)
    
    show cooler1 onlayer addon at Position(xpos=477, ypos=660, anchor=(0.0, 0.0))
    
    show vapecorner onlayer addon at Position(ypos = 1100)
    show screen vapehorse_display onlayer addon zorder 1150
    show screen vape_minigame onlayer addon zorder 1200
    $ mouse_visible = False
    $ renpy.pause(0.01, hard=True)
    show screen custom_cursor2 onlayer addon zorder 9998

    # Ждем, пока все кнопки не нажаты
    while not (bolt1_pressed and bolt2_pressed and bolt3_pressed and bolt4_pressed):
        $ renpy.pause (0.01)

    # После нажатия всех — анимируем исчезновение vapehorse
    show screen colba_minigame onlayer addon zorder 1000
    show screen vape_minigame2 onlayer addon zorder 1010
    show vapehorse onlayer addon at swipe_down
    play sound openhorse
    $ renpy.pause(3)
    hide vapehorse onlayer addon at Position(ypos = 1100) 

    # Убираем экран миниигры
    hide screen vape_minigame
    while not (shmarkli1_pressed and shmarkli2_pressed and shmarkli3_pressed and colba_stage == 7):
        $ renpy.pause(0.1)
    
label colba_completed_transition:
    hide screen colba_minigame onlayer addon
    show colba full onlayer addon at Position(xpos=895, ypos=942) zorder 1200
    play sound "sound/bulbcomplete.ogg"
    show smok onlayer addon at Position(ypos = 1100) with dissolve
    play music alert
    
    
    $ cooler_stage = 1
    $ cooler_clicks = 0
    show screen cooler_clicker onlayer addon zorder 1400
   
    hide cooler1 onlayer addon 
    show skeletik onlayer addon zorder 9999 
    
    
    while cooler_stage < 3:
        $ renpy.pause(0.1)
    
    hide screen cooler_clicker onlayer addon 
    show cooler full onlayer addon at Position(xpos=477, ypos=660, anchor=(0.0, 0.0))
    
    show telekfull onlayer addon at Position(ypos = 1100)
    hide telek1 onlayer addon at Position(ypos = 1100)
    show sparky onlayer addon at Position(ypos = 1100) with dissolve 
    show mocha onlayer addon zorder 10000
    play sound train
    
    $ handdamage += 1

    $ renpy.pause(7.3, hard=True)
    hide schoolboy speech onlayer back at Position(ypos = 1100)
    hide screen custom_cursor2 onlayer addon 
    stop music
    hide skeletik onlayer addon 
    play sound tdamage
    show screen damage_flash10
    pause 0.07
    show screen damage_flash11
    pause 0.07
    show screen damage_flash12
    scene black onlayer farback at Position(ypos = 1080)
    scene black onlayer addon at Position(ypos = 1080)
    hide handvape onlayer addon at Position(ypos = 1100)
    hide plata onlayer addon at Position(ypos = 1100)
    hide telek1 onlayer addon at Position(ypos = 1100)
    hide screen colba_minigame 
    hide mocha onlayer addon
    hide cooler1 onlayer addon at Position(xpos=477, ypos=660, anchor=(0.0, 0.0))
    hide screen vape_minigame2
    hide vapecorner onlayer addon at Position(ypos = 1100)
    hide screen vapehorse_display 
    hide screen vape_minigame 
    hide smok onlayer addon
    hide cooler full onlayer addon
    hide sparky onlayer addon
    hide colba full onlayer addon
    $ ojog = True
    $ renpy.pause (3, hard=True)
    play music loser fadein 2.0
    $ renpy.pause (2.3, hard=True)
    
    
    
    jump siski

    
    return
    
label siski:   
    
    hide kassa onlayer front
    hide black onlayer addon
    scene logopr onlayer inyourface at Position(ypos = 1100) with dissolve
    $ mouse_visible = False
    $ renpy.pause (7, hard=True)
    scene datepr onlayer inyourface at Position(ypos = 1100)
    $ renpy.pause (9, hard=True)
    stop music fadeout 2.0
    pause(1.5)
    
    jump outside
    return
    
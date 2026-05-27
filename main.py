import random
import math


BOARD_SIZE = 5



reversed_direction = {"n":"s","s":"n","e":"w","w":"e"}

def calc_distance(pos1, pos2):
    diff_x = pos1[0] - pos2[0]
    diff_y = pos1[1] - pos2[1]
    
    return math.sqrt(diff_x**2 + diff_y**2)


def generate_position(size):
    x = random.randrange(0, size)
    y = random.randrange(0, size)
    return (x, y)

def direction_to_pos(direction, pos):
    
    current_x, current_y = pos
    
    if direction == "n":
        current_y = current_y - 1
    elif direction == "s":
        current_y = current_y + 1
    elif direction == "w":
        current_x = current_x - 1
    elif direction == "e":
        current_x = current_x + 1

    return (current_x, current_y)


def suika_wari():

    player_pos = generate_position(BOARD_SIZE)
    suika_pos = generate_position(BOARD_SIZE)

    while suika_pos != player_pos:
        distance = calc_distance(suika_pos, player_pos)
        print("スイカまでの距離", distance)

        c = input("n:北に移動 s:南に移動 e:東に移動 w:西に移動")
        player_pos = direction_to_pos(c, player_pos)

    print("スイカを割った")




def real_suika_wari():

    player_pos = generate_position(BOARD_SIZE)
    suika_pos = generate_position(BOARD_SIZE)

    default_player_pos = player_pos
    default_suika_pos = suika_pos

    attack_pos = None

    while True:
        if player_pos == suika_pos:
            print("スイカを踏んでしまった")
            break
            

        distance = calc_distance(suika_pos, player_pos)
        print("スイカまでの距離", distance)

        c = input("n:北に移動 s:南に移動 e:東に移動 w:西に移動 k:叩く")
        if c == "k":
            k = input("どの方向を叩く？ n:北 s:南 e:東 w:西")
            attack_pos = direction_to_pos(k, player_pos)
            if attack_pos == suika_pos:
                print("スイカを割った")
                break
            else:
                k = reversed_direction[k]
                suika_pos = direction_to_pos(k, suika_pos)
                print("スイカが転がった")
        
        else:
            player_pos = direction_to_pos(c, player_pos)

    
    if player_pos == default_player_pos:
        print("実績解除:初期位置でスイカを破壊")

    if suika_pos == default_suika_pos:
        print("実績解除:初期位置のスイカを破壊")

        
real_suika_wari()
    
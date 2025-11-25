import os
import sys
import pygame as pg
import random
import time


WIDTH, HEIGHT = 1100, 650
DELTA = {
    pg.K_UP:(0, -5),
    pg.K_DOWN:(0, +5),
    pg.K_LEFT:(-5, 0),
    pg.K_RIGHT:(+5, 0),
    }
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def check_bound(rct: pg.Rect) -> tuple[bool, bool]:
    """
    引数：こうかとんRectまたは爆弾Rect
    戻り値：判定結果タプル（横方向、縦方向）
    画面内ならTrue、画面外ならFalse
    """
    yoko, tate = True, True
    if rct.left < 0 or WIDTH < rct.right:
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom:
        tate = False
    return yoko, tate


def gameover(screen: pg.Surface) -> None:
    """
    引数：screen
    戻り値：screenに新しいSurfaceをblitしたもの
    新しく作成したSurfaceにテキストとこうかとんの画像をblitし、
    引数のscreenに作成したSurfaceをblitする
    """
    black_box = pg.Surface((WIDTH, HEIGHT))
    black_box.set_alpha(200)

    fonto = pg.font.Font(None, 200)
    txt = fonto.render("Game Over", True, (250, 250, 250))
    txt_rct = txt.get_rect(center=(WIDTH/2, HEIGHT/2))

    black_box.blit(txt, txt_rct)
    kk_bad = pg.image.load("fig/8.png")
    left_rct = kk_bad.get_rect(center=txt_rct.center, right=txt_rct.left - 20)
    right_rct = kk_bad.get_rect(center=txt_rct.center, left=txt_rct.right + 20)
    black_box.blit(txt, txt_rct)
    black_box.blit(kk_bad, left_rct)
    black_box.blit(kk_bad, right_rct)
    screen.blit(black_box, [0, 0])
    pg.display.update()
    time.sleep(5)


def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    """
    引数：設定値なし
    戻り値：時間経過で変更する爆弾の大きさと速度を表すリスト
    10段階の大きさと速度をそれぞれのリストに格納する
    """
    bb_imgs = []
    for r in range(1, 11):
        bb_img = pg.Surface((20*r, 20*r))
        pg.draw.circle(bb_img, (255, 0, 0), (10*r, 10*r), 10*r)
        bb_imgs.append(bb_img)
        bb_acce = [a for a in range(1, 11)]
    return bb_imgs, bb_acce


def get_kk_imgs(kk_img) -> dict[tuple[int, int], pg.Surface]:
    kk_dict = {
        (0, 0): pg.transform.rotozoom(kk_img, 0, 1.0),
        (+5, 0): pg.transform.rotozoom(kk_img, 0, 1.0),
        (+5, -5): pg.transform.rotozoom(kk_img, 45, 1.0),
        (0, -5): pg.transform.rotozoom(kk_img, 90, 1.0),
        (-5, -5): pg.transform.rotozoom(pg.transform.flip(kk_img, True, False), -45, 1.0),
        (-5, 0): pg.transform.flip(kk_img, True, False),
        (-5, +5): pg.transform.rotozoom(pg.transform.flip(kk_img, True, False), +45, 1.0),
        (0, +5): pg.transform.rotozoom(kk_img, -90, 1.0),
        (+5, +5): pg.transform.rotozoom(kk_img, -45, 1.0),
    }
    return kk_dict

def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.transform.flip(pg.image.load("fig/3.png"), True, False), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    clock = pg.time.Clock()
    tmr = 0

    bb_img = pg.Surface((20, 20))
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10) #半径10の赤い円を描画
    bb_rct = bb_img.get_rect()
    bb_rct.center = random.randint(0,WIDTH), random.randint(0, HEIGHT) # 爆弾座標

    # bb_img_2 = pg.Surface((30, 30))
    # pg.draw.circle(bb_img_2, (255, 0, 0), (15, 15), 10) #半径10の赤い円を描画
    # bb_img_2.set_colorkey((0, 0, 0))
    # bb_rct_2 = bb_img_2.get_rect()
    # bb_rct_2.center = random.randint(0,WIDTH), random.randint(0, HEIGHT) # 爆弾座標

    vx, vy = +5, -5
    # vx_2, vy_2 = -5, +5

    bb_imgs, bb_acce = init_bb_imgs()
    kk_dict = get_kk_imgs(kk_img)
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
            
        if kk_rct.colliderect(bb_rct): # こうかとんと爆弾が衝突したら
            gameover(screen)
            print("ゲームオーバー")
            return 
        
        # if kk_rct.colliderect(bb_rct_2): # こうかとんと爆弾が衝突したら
        #     print("ゲームオーバー")
        #     return 
        
        screen.blit(bg_img, [0, 0]) 
        screen.blit(kk_img, kk_rct)
        screen.blit(bb_img, bb_rct)
        # screen.blit(bb_img_2, bb_rct_2)


        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        
        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5
        for key, mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0]  # 横方向の移動
                sum_mv[1] += mv[1]  # 縦方向の移動
                kk_img = kk_dict[tuple(sum_mv)]
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True, True): # 画面外なら
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1]) # 移動をなかったことにする。
            
        yoko, tate = check_bound(bb_rct)
        if not yoko:
            vx *= -1
        if not tate:
            vy *= -1

        # yoko, tate = check_bound(bb_rct_2)
        # if not yoko:
        #     vx_2 *= -1
        # if not tate:
        #     vy_2 *= -1

        avx = vx * bb_acce[min(tmr//500, 9)]
        avy = vy * bb_acce[min(tmr//500, 9)]
        bb_img = bb_imgs[min(tmr//500, 9)]
        bb_rct.width = bb_img.get_rect().width
        bb_rct.height = bb_img.get_rect().height
        bb_img.set_colorkey((0, 0, 0))
        bb_rct.move_ip(avx, avy)
        # bb_rct_2.move_ip(vx_2, vy_2)

        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()

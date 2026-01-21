import pgzrun
import os
os.environ["SDL_VIDEO_CENTERED"]="1"

WIDTH=800
HEIGHT=600


levels=5
level_update=1

game_complete=False
game_over=False

notrecycle_items=["bag","battery", "bottle", "chips"]

level_list=[]


def draw():
	screen.blit("wallpaper",(0,0))

	if game_complete==True:
		screen.draw.text("YOU WON!", (0,0), fontsize=50, color="white")
	elif game_over==True:
		screen.draw.text("GAME OVER", (0,0), fontsize=50, color="white")






pgzrun.go()
import tkinter
import random  

ROWS = 25
COLS = 25
TILE_SIZE = 25

WINDOW_WIDTH = TILE_SIZE * COLS 
WINDOW_HEIGHT = TILE_SIZE * ROWS 

class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y

# Make game window
window = tkinter.Tk()
window.title("Snake")
window.resizable(False, False)

canvas = tkinter.Canvas(window, bg = "black", width = WINDOW_WIDTH, height = WINDOW_HEIGHT, borderwidth = 0, highlightthickness = 0)
canvas.pack()
window.update()

#center the window
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

snake = Tile(TILE_SIZE * 5, TILE_SIZE * 5) 
food = Tile(TILE_SIZE * 10, TILE_SIZE * 10)
velocityX = 0
velocityY = 0
snake_body = [] 
game_over = False
score = 0

#game loop created
def change_direction(e): #e = event
    # print(e)
    # print(e.keysym)

    global velocityX, velocityY, game_over
    if (game_over):
        return

    if (e.keysym == "Up" and velocityY != 1):
        velocityX = 0
        velocityY = -1
        
    elif (e.keysym == "Down" and velocityY != -1):
        velocityX = 0
        velocityY = 1

    elif (e.keysym == "Left" and velocityX != 1):
        velocityX = -1
        velocityY = 0

    elif (e.keysym == "Right" and velocityX != -1):
        velocityX = 1
        velocityY = 0


def move():
    global snake, food, snake_body, game_over, score
    if (game_over): return
    
    if (snake.x < 0 or snake.x >= WINDOW_WIDTH or snake.y < 0 or snake.y >= WINDOW_HEIGHT):
        game_over = True
        return
    
    for tile in snake_body:
        if (snake.x == tile.x and snake.y == tile.y):
            game_over = True
            return

    if (snake.x == food.x and snake.y == food.y): 
        snake_body.append(Tile(food.x, food.y))
        food.x = random.randint(0, COLS-1) * TILE_SIZE
        food.y = random.randint(0, ROWS-1) * TILE_SIZE
        score += 1

    for i in range(len(snake_body)-1, -1, -1):
        tile = snake_body[i]
        if (i == 0):
            tile.x = snake.x
            tile.y = snake.y
        else:
            prev_tile = snake_body[i-1]
            tile.x = prev_tile.x
            tile.y = prev_tile.y
    
    snake.x += velocityX * TILE_SIZE
    snake.y += velocityY * TILE_SIZE


def draw():
    global snake, food, snake_body, game_over, score
    move()

    canvas.delete("all")

    # Soft grid lines
    for i in range(0, WINDOW_WIDTH, TILE_SIZE):
        canvas.create_line(i, 0, i, WINDOW_HEIGHT, fill="#000000")
    for j in range(0, WINDOW_HEIGHT, TILE_SIZE):
        canvas.create_line(0, j, WINDOW_WIDTH, j, fill="#000000")

    # Draw food (circle)
    canvas.create_oval(
        food.x+4, food.y+4, food.x + TILE_SIZE-4, food.y + TILE_SIZE-4,
        fill="#ff4c4c", outline="#ff9999"
    )

    #draw snake
    canvas.create_rectangle(snake.x, snake.y, snake.x + TILE_SIZE, snake.y + TILE_SIZE, fill = 'lime green')

    # Snake body (smooth)
    for tile in snake_body:
        canvas.create_rectangle(
            tile.x, tile.y, tile.x + TILE_SIZE, tile.y + TILE_SIZE,
            fill="#33cc66", outline="#0e5725", width=2
        )

    if (game_over):
        canvas.create_rectangle(
            0, 0, WINDOW_WIDTH, WINDOW_HEIGHT,
            fill="#000000", stipple="gray50"
        )
        canvas.create_text(
            WINDOW_WIDTH/2, WINDOW_HEIGHT/2 - 20,
            font=("Arial", 26, "bold"),
            text="GAME OVER",
            fill="red"
        )
        canvas.create_text(
            WINDOW_WIDTH/2, WINDOW_HEIGHT/2 + 20,
            font=("Arial", 18),
            text=f"Final Score: {score}",
            fill="white"
        )
    else:
        canvas.create_text(
            60, 20,
            font=("Arial", 14, "bold"),
            text=f"Score: {score}",
            fill="white"
        )
    
    window.after(100, draw)

draw()
window.bind("<KeyRelease>", change_direction) #make when press key  move
window.mainloop() #used for listening to window events like key presses

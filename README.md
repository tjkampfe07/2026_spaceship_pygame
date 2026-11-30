# MIDN 3/C Kampfe's Spaceship Game
this is a github repo for ew200

### Description
This is a space invaders esc inspired game built off of the tank lab where the objective is to survive as long as possible and get the high score. As you play every 2 seconds a new asteroid is added and every 20 seconds the asteroids x and y speed up. Do your best to dodge as many asteroids as possible and break the all time high score!

### This is a screenshot from the actual game:
![screenshot of game](<img width="1020" height="793" alt="gameimage" src="https://github.com/user-attachments/assets/1d76587a-bff8-4993-97d2-8f7c257e3eb9/>")

### How to Play:
1. Clone this repositiory
2. Install `pygame-ce` with `pip install pygame-ce`
3. Run game.py, `python3 game.py`
4. Use `WASD` to move spaceship and `Space` to shoot missles
5. Survive as long as you can and score as many points as you can
6. You start with `3 lives` in the form of hearts you can collect power up hearts to gain extra lives 
7. Watch out for asteroids, if you get hit your ship will get damaged before crashing
8. If you reach `100` or `1000` points you will level up your misses gaining more points per hit ensuring you shatter the high score

### Points
Sound Blaster (+2):
Laser shooting sound effects are played every time space (fire button) is pressed or held with a cooldown of 200 ms so it doesnt play every frame

Keyboard King (+2):
Wither your stuck or need to restart pressing q will end the main game loop and restart with space also firing misses and can be held down (pressed) to constantly fire missiles instead of having to individually press space. Also instead of reaching down to the arrow keys, WASD is the move mechanics in this game

Level Up (+4):
As you play every two seconds a new asteroid is added and every 20 seconds the asteroids slowly speed up making this game exponentially more difficult the longer you survive based on time!

Healthy Eater (+4):
Hearts will randomly spawn around space giving you an opportunity to gain more lives and restore your ships damage and health

Looking Weak (+4):
As the ship becomes hit with asteroids every hit will damage the ship creating cracks in the hull eventually resulting in the ship being destroyed

Points R Us (+2):
As the game goes on your score is constantly tracked, reach 100 and 1000 milestones to reach higher levels of points!

Over Achiever (+4):
If you think you could have done better or simply need a break, fear not because every high score is saved and displayed in the game and final score screen even if the game is closed and opened back up at a later date

Shooter (+2):
Missiles area constant projectile and the primary defense mechanism to protect the USS Enterprise

Shifting Screens (+2):
Starting screen, game screen, and finally a score screen displaying both scores and high scores

Tick Tok (+2):
Time is used as a score mechanism for difficulty and increasing points as you reach higher scores. Time increased asteroids as well as increased the speed of them.

Fancy Fonts (+2):
Used the Star Wards font StarJedi font for all three screens

Walls are Hard (+4):
Walls are Hard and will not allow yourself or projectiles to use up memory. Asteroids and missiles unfortunately cannot leave the screen meaning asteroids will be respawned and missiles destroyed upon leaving the screen.

Muzak (+2)
Jumbotron Theme from Rec Room is playing in the background giving you the proper atmosphere you need

Great Graphics (+3)
The USS Enterprise Ship Sprite is changed ultimately depending on its current health with moving or getting hit by rocks/asteroids deducting lives and updating to a damaged ship with cracks until eventually it is destroyed

---


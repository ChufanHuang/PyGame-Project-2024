# Nana's Sweet Adventure

## Game Description
The avatar in the form of a grandmother must complete an obstacle course in her kitchen, where she has to avoid objects such as tables as well as two moving obstacles, a cat and a flying bat. The grandmother will be able to duck, jump over those obstacles and – of course – run. The player's overall goal is to last 50 seconds, timing their actions perfectly to avoid obstacles. The game speeds up every 10 seconds to increase the challenge. After surviving 4 increases (50 seconds), the player wins. However, when an obstacle is not overcome, the round ends and the game restarts. 

## UML Diagram
![pygame (1) (1)](https://github.com/user-attachments/assets/b3a29068-f2c0-4ed3-a646-68c938d17c85)

## Code Structure
The ```Game``` class manages the primary game flow, handling actions such as starting and ending the game and adjusting the game's speed. Every 10 seconds the game speed increases, adding a continuous sense of challenge. The ```Game``` class includes for example a ```check_collision()``` method, allowing it to detect when the player collides with an obstacle. If a collision occurs, the game ends, adding a layer of consequence to every misstep. 

The ```Player``` class includes actions like running, jumping, and ducking, allowing the character to avoid obstacles by either jumping over or ducking under them. This setup requires precise timing to avoid collisions with obstacles. 

The game features various obstacles, represented by the ```Obstacle``` class and its subclasses, such as ```MovingObstacle```. Specific obstacles as instances from the parent class ```Obstacle``` include entities like a ```Cat```, ```Bat```, and ```Table```, some of which move with varying velocities, challenging the player to stay alert and choose the right actions to avoid them. 

## How to play
Open the code in the IDE of your trust and take care that you have installed all the relevant packages.

Use the key "w" on your keyboard to jump and "s" to duck. Try to avoid all obstacles and win the game.


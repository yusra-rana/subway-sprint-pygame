Urban Runner: Python Endless Runner
A high-speed, lane-based endless runner inspired by games like Subway Surfers. Built entirely in Python using the Pygame library, this project demonstrates advanced concepts in sprite scaling, lane logic, and procedural obstacle generation.

🚀 Features
Triple-Lane Mechanic: Smooth movement between three lanes (Left, Center, Right) to dodge oncoming traffic.

Parkour Actions: Fully implemented Jumping and Sliding mechanics with dynamic hitbox adjustments.

Procedural Level Design: Obstacles, barriers, and coins are generated infinitely with increasing frequency.

Pseudo-3D Perspective: Simulated depth and scaling to create the illusion of high-speed forward movement.

Progressive Difficulty: The game velocity increases over time, testing the player's reflexes.

🎮 How to Play
Controls
Change Lanes: Left/Right Arrows or A/D

Jump: Up Arrow or W

Slide / Duck: Down Arrow or S

Restart: Enter

Objective
Navigate through the urban environment for as long as possible. Collect coins to boost your score and avoid crashing into trains or road-blocks.

🛠️ Technical Highlights
Lane Logic: Managed via a state-based system to ensure the player character transitions smoothly without clipping.

Gravity Physics: Custom jump arc calculation using vertical velocity and gravity constants.

Object Pooling: Efficiently handles spawning and deleting obstacles to maintain a high FPS (60+).

Hitbox Precision: Separate hitboxes for "Standing," "Jumping," and "Sliding" states to ensure fair gameplay.

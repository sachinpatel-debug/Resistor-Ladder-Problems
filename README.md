# Resistor-Ladder-Problems
This repo includes a python script that helped me solve the infinite resistor ladder network puzzle shown in the jpeg file

The answer is verified on this circuit simulator here: https://tinyurl.com/2bfzd5ar


Explanation: Here's what the python script does. It starts all the way at the right and gets the resistance of three resistors in series (like 8+8+8 in the photo).
Then, it repeats the following process:
Compute the equivalent parallel resistance of the resistor in parallel with the resistance that was just computed (this would be 4 in parallel to the three 8s).
Add 2x whatever the current resistance that is in parallel with the computed resistance is (here it would be add two 4s) and you have got the new computed resistance
repeat for the number of blocks* you've got



*block is defined as three of the same resistance connected with an upper one, middle one, and lower one. 
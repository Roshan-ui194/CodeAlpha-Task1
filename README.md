# CodeAlpha-Task1
                    										Task-1: HangMan Game

 Introduction of the Project:
						This project is part of the CodeAlpha Python Programming Internship (Task 1: Hangman Game). It is a simple text-based word guessing game where the player has to guess the letters of a hidden word within a maximum of 6 incorrect attempts. The program randomly selects a word from a predefined list and displays underscores for each letter, which are gradually revealed as the user makes correct guesses. The game makes use of Python fundamentals such as variables, strings, lists, loops, conditionals, and the random module. To run the program, simply open the project folder in your terminal and execute the script using python hangman.py. This task demonstrates the use of basic input/output operations, decision-making, iteration, and formatted console output to create an interactive mini-game.


What I done in this  Project:

						For Task 1: Hangman Game, I developed a console-based word guessing game in Python. I created a predefined list of five words and used the random module to select one word at random for each game. The word was displayed as underscores (_ _ _ _) so that the player could guess it letter by letter.

I implemented a loop to continuously take input from the player until they either guessed the word correctly or ran out of attempts (maximum 6 incorrect guesses allowed). Each guess was checked using conditionals (if-else): if the guessed letter was correct, the corresponding underscores were replaced with the letter; if it was wrong, the number of attempts decreased.

To make the game interactive, I displayed progress after every guess, showing the updated word with correctly guessed letters and the number of attempts left. I also tracked already-guessed letters to avoid duplicate entries.

This project helped me apply key Python concepts including variables, strings, lists, loops, conditionals, the random module, and formatted console output. By the end, the program provided a “Congratulations” message if the word was guessed or a “Game Over” message showing the correct word if the attempts ran out.


How to Run:

          STEP-1:	Save the code into a file named hangman.py.
		
          STEP-2:  Open a terminal in the project folder.
	
          STEP-3:     Run the program using:
							" hangman.py"
What are all i used:

				Python Basics

Variables (to store word, attempts, guesses)

Data types (string, list, int)

Modules

random → used to randomly select a word from a predefined list

Control Structures

Loops (while) → to keep the game running until win/loss

Conditionals (if-else) → to check if the guessed letter is correct or wrong

Data Structures

Lists → to represent the word as underscores and update letters

Strings → for word handling and user input

Input & Output

input() for user guesses

print() for game progress and final result

Formatted output (using f-strings) for clear display

Logic & Game Rules

Limited wrong guesses (6 attempts)

Word progress shown with underscores (_)

Tracks already guessed letters


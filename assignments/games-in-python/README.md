
# 📘 Assignment: Hangman Game Challenge

## 🎯 Objective

Build a classic Hangman game using Python strings, loops, conditionals, and user input. You will practice breaking a problem into smaller parts and updating the game state as the player makes guesses.

## 📝 Tasks

### 🛠️ Create the Game Setup

#### Description
Set up the word list, choose a hidden word at random, and prepare the game state for the player.

#### Requirements
Completed program should:

- Randomly select a word from a predefined list
- Track the number of incorrect guesses allowed
- Display the hidden word using underscores for unguessed letters
- Show a clear starting message that explains how to play

### 🛠️ Handle Guesses and End Conditions

#### Description
Prompt the player for letter guesses, update the hidden word display, and end the game when the player wins or runs out of attempts.

#### Requirements
Completed program should:

- Accept one letter guess at a time
- Reveal all matching letters when the guess is correct
- Decrease remaining attempts when the guess is incorrect
- Prevent the game from ending until the word is guessed or attempts reach zero
- Display a win message when the word is solved
- Display a lose message when the player runs out of attempts

#### Example

```text
Word: _ _ _ _ _
Guess a letter: a

Word: a _ _ a _
Remaining attempts: 5
```

# Text Bomber

Simple Python script that repeats a text many times, copies it to the clipboard, and saves it to a JSON file.

Features

Repeats any text N times

Copies the generated text to the clipboard

Saves the result to data.json

Optionally displays the saved log

Requirements

You need Python 3.x.

Install the required library:

pip install pyperclip
## How it works

The program asks the user to enter text.

The user enters a number (l) — how many times the text should repeat.

The script multiplies the text by that number.

The result:

is printed to the console

copied to the clipboard

saved to data.json

## Example output:

Enter your text: hi
Enter your l! 3

hihihi
Usage

### Run the script:

python main.py

Then follow the prompts in the console.

Example data.json
{
    "text": "hihihi"
}

### Project Structure
project/
│
├── main.py
├── Settings.py
├── data.json
└── README.md
## Notes

The script uses pyperclip to copy text to the clipboard.

Settings.randomnum() is called at the end (from Settings.py).

# Blind-Assist

A simple assistive technology tool to help visually impaired users interact with digital content through text-to-speech functionality.

## Features

- Text-to-speech conversion for reading text content aloud
- Simple command-line interface for easy usage
- Cross-platform support (Windows, macOS, Linux)
- Customizable voice settings

## Installation

```bash
# Clone the repository
git clone https://github.com/DoItellInsanity/Blind-Assist.git
cd Blind-Assist

# Install required dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Basic usage
python blind_assist.py "Text to be read aloud"

# Read from a file
python blind_assist.py --file input.txt

# Adjust speech rate
python blind_assist.py --rate 150 "Text to be read aloud"
```

## Requirements

- Python 3.7 or higher
- pyttsx3 library for text-to-speech

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Thanks to the pyttsx3 library developers for providing cross-platform text-to-speech capabilities
- Inspired by the need to make digital content more accessible
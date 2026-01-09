#!/usr/bin/env python3
"""
Blind-Assist: A simple assistive technology tool for text-to-speech conversion.

This module provides functionality to convert text to speech, helping visually
impaired users interact with digital content.
"""

import argparse
import sys
try:
    import pyttsx3
except ImportError:
    print("Error: pyttsx3 library is not installed.")
    print("Please install it using: pip install pyttsx3")
    sys.exit(1)


class BlindAssist:
    """Main class for text-to-speech functionality."""
    
    def __init__(self, rate=150, volume=1.0):
        """
        Initialize the text-to-speech engine.
        
        Args:
            rate (int): Speech rate (words per minute). Default is 150.
            volume (float): Volume level (0.0 to 1.0). Default is 1.0.
        """
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('volume', volume)
    
    def speak(self, text):
        """
        Convert text to speech and play it.
        
        Args:
            text (str): The text to be spoken.
        """
        if not text:
            print("Error: No text provided to speak.")
            return
        
        print(f"Speaking: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def read_file(self, filepath):
        """
        Read text from a file and convert it to speech.
        
        Args:
            filepath (str): Path to the text file to read.
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                content = file.read()
                self.speak(content)
        except FileNotFoundError:
            print(f"Error: File '{filepath}' not found.")
        except Exception as e:
            print(f"Error reading file: {e}")


def main():
    """Main function to handle command-line arguments and execute the program."""
    parser = argparse.ArgumentParser(
        description='Blind-Assist: Text-to-speech assistive tool for visually impaired users.'
    )
    
    parser.add_argument(
        'text',
        nargs='?',
        help='Text to be read aloud'
    )
    
    parser.add_argument(
        '-f', '--file',
        help='Path to a text file to read aloud'
    )
    
    parser.add_argument(
        '-r', '--rate',
        type=int,
        default=150,
        help='Speech rate in words per minute (default: 150)'
    )
    
    parser.add_argument(
        '-v', '--volume',
        type=float,
        default=1.0,
        help='Volume level from 0.0 to 1.0 (default: 1.0)'
    )
    
    args = parser.parse_args()
    
    # Create BlindAssist instance
    assistant = BlindAssist(rate=args.rate, volume=args.volume)
    
    # Process input
    if args.file:
        assistant.read_file(args.file)
    elif args.text:
        assistant.speak(args.text)
    else:
        parser.print_help()
        print("\nError: Please provide either text to speak or a file to read.")
        sys.exit(1)


if __name__ == '__main__':
    main()

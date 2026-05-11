from gtts import gTTs
import os

def create_audio_book( text_file, output_file ):
  with open( text_file, 'r', encoding='utf-8' ) as file:
    text = file.read()

  tts = gTTs( text=text, lang='en' ) 
  tts.save( output_file )

  print( f"Audio book created successfully: {output_file}" )


text_file = 'book.txt'  # Path to your text file
output_file = 'audio_book.mp3'  # Desired output audio file name

create_audio_book( text_file, output_file ) 

os.system( f"start {output_file}" )  # This will open the audio file with the default media player on Windows
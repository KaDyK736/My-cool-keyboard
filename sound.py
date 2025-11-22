# import required module
from playsound import playsound

# for playing note.wav file
def play_sound(letter):
    try:
        playsound(f'./sounds/moanings/{letter}.wav')
        #print('playing sound using  playsound')
    except:
        pass
        

if __name__ =="__main__":
    play_sound("q")
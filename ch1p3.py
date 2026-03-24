#CH1 PROBLEM 3:Download an exernal module and use it to perform an operation of your interest.
import pyttsx3
engine = pyttsx3.init()
# rate = engine.getProperty('rate')
# engine.setProperty('rate', rate - 50)  
# engine.setProperty('volume', 1)  
# voices = engine.getProperty('voices')
# engine.setProperty('voice', voices[0].id)
engine.say("I amlearning coding") #this line should be at last otherwise upper codes will not work
engine.runAndWait()

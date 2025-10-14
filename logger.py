import os;

def initialize() :
    
    f = open("logging.txt", "w");
    f.write("Initialized log\n\n");
    f.close();
    
def log(text) :
    
    f = open("logging.txt", "a");
    f.write(f"{text} \n");
    f.close();
import disc;
import asyncio;
import fb;
import web;
import threading;

async def onReady(c) :
    
    await fb.setAuth("testemail@gmail.com", "13242356");
    
    print("Ready!");
    
async def onMessage(c) : print(c['content']);

if __name__ == '__main__' :
    
    discord = disc.Events();
    
    discord.onMessage = onMessage;
    discord.onReady = onReady;
    
    threading.Thread(target = web.run, name = "webserver thread").start();
    
    try : discord.run();
    except KeyboardInterrupt : print("testMain stopped by user");
# Bad Apple!! in The farmer was replaced

Hello, this is a save for rendering Bad Apple!! into 32*32 farm.  
Feel free to modify and experiment.

## Which is which

`badapple_long` is the original, reads all 6573 frames and render them sequentially.  
It takes about 70 minutes in real time to render everything.  
`badapple_short` contains 1/6th of total frames, and does not compress the data.  
It takes about 10 minutes in real time to render this version.  

Run the `badapple_long` or `badapple_short` script directly, if you want to walk through step by step, or want to watch it slowly.  
Run the `run` script, to use the simulation feature of the game and speed it up dramatically.  
You can modify the `badapple` script's condition, either `True` or `False`, to switch between `badapple_long` and `badapple_short`.  
The default is set to `badapple_short`.

## Where do I place this?

Place the `Bad Apple!!` folder into whereever your save file is located.  
On Windows, it is `C:\Users\{pc name}\AppData\LocalLow\TheFarmerWasReplaced\TheFarmerWasReplaced\Saves`.  
A quick way to know where your save files are located is to open `output.txt` from the game.  
The `output.txt` is located right next to the `Saves` folder.

I tried to compress the frame data so that it doesnt crash the game when loaded on my machine, but it is still huge, and will take a while to load.


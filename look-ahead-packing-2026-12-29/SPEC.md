# Exact description, enough to write your own program

**World.** Bins of size 100. Items are whole numbers from 1 to 99, packed in the order they come and never moved. A stream has 20 blocks of 250 items. A full bin leaves the game.

**Sources.** Each source is one of three kinds, equally likely: (1) all whole numbers from a to b, a from 1 to 30, b from 35 to 80; (2) a Weibull number with scale 20 to 50 and shape 1.5 to 4, rounded and cut to 1..99; (3) a pick from 3 to 7 fixed sizes, each from 5 to 70. All parameters are drawn uniformly. Even stream numbers keep one source. Odd ones draw a new source after every fifth block. The loop is not told.

**Rules.** An item may go into any open bin with enough room; if a rule names no bin, a new one is opened.
- best fit: the fullest bin with room. worst fit: the emptiest bin with room.
- careful fit: the fullest bin with room that ends exactly full or keeps a room of 10 or more; if there is none, best fit.
- sum of squares: let N(h) be the number of open bins filled to h, 0 < h < 100. Choose the step (new bin included) after which the sum of all N(h)^2 is smallest. Ties: new bin first, then the fullest bin.

**Look ahead.** Block 1: sum of squares. Before every later block: draw 500 items with replacement from the block just seen. Starting from the present bins, pack these 500 items with each of the four rules and count the new bins. Use the rule with the fewest for the next block (ties: sum of squares, then the order best fit, worst fit, careful fit).
- once: decides like this before block 2 and then keeps that rule. sham: the 500 items come from another stream. cheap: only best fit and sum of squares, 60 items. mix: best fit or sum of squares by coin for each block.

**Score.** 100 x (bins opened / smallest whole number not below (sum of items / 100) - 1). Compare arms on the same streams: mean of the differences, 99% Student interval over 96 streams.

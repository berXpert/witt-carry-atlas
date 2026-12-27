# Before extending the shortest paths

Base `ae86302543d980a95cfce6f4533d59d9aa9d82b0`. The 22 shortest
paths to [vertex 397](../comparison/vertex.txt) gave 216, 234 and
240. I predict no improvement on 240 there even without a length
limit. Test also every other vertex labeled (54,108), with its own
oriented directed suffix. Use the starting tie test below weight
27 with D = 9. A silent test through 242 would beat the record,
since $121d/5103=242$ at $d=10206$.

## Before testing the clipped pair

The depth-54 product closed with maximum 240. At depth 162 all
unit parents of the clipped vertex have exact second order 162.
Predict that the single parent vertex 709 with orders (108,162)
is the only one contributing ties and that its maximum J is 726.
Recover the child cube from this parent through degree 404.

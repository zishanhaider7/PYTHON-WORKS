import math
print(math.sqrt(16))

from math import pi,sqrt   # using from keyword 
print(pi)

print(dir(math)) # used to get detail about the [module]




                    #########        using our own module     ##########
                    
import mymodule as mm  # using our own module ( by importing)
mm.soul()
mm.godlike()

from mymodule import orangutan as og  # using our own module (using as keyword  )
og()



# aggregate  is the fn that summarize data and typically return a single value

import numpy as np

array = np.array([[12,34,56,76,33],
                  [12,32,63,74,55]])

print(np.sum(array,axis=1))
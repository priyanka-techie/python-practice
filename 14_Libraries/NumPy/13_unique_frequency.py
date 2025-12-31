import numpy as np
arr = np.array([1,2,2,3,3,3])
values,counts = np.unique(arr,return_counts=True)
print(values,counts)
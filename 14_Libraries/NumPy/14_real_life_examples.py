import numpy as np
marks = np.array([78,85,90,66,72])
print("Passed students:",marks[marks >= 75])
print("Average marks:",np.mean(marks))
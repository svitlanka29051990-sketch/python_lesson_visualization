import pandas as pd
import matplotlib.pyplot as plt
df = pd.DataFrame({"Name": ['Olena', 'Olga','Oksana'], "Revenue": [1200, 2300, 1780]})
print(df)
df.plot(kind='bar')
plt.show()
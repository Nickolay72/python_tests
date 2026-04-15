import pandas as pd
import numpy as np
anime = pd.read_csv('exc_test.csv')
rating = pd.read_csv('exc_test.csv')
anime_modified = anime.set_index('2')
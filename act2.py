import sqlite3
database = 'database.sqlite'
conn = sqlite3.connect(database)
print('Opened date successfully')
import pandas as pd
tables = pd.read_sql("""SELECT *
                    FROM sqlite_master
                    WHERE types='table';""", conn) 
print(tables)
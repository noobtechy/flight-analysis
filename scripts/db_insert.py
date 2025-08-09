import pandas as pd
from sqlalchemy import create_engine

file_path = 'data/flights_model_data.csv'
chunk_size = 50000


engine = create_engine("postgresql+psycopg2://postgres:write your password here@localhost:5432/flight_db")

for chunk in pd.read_csv(file_path, chunksize=chunk_size):
    chunk.to_sql("flight_delays", engine, if_exists="append", index=False)
    print("Chunk inserted.")
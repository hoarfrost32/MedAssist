from sentence_transformers import SentenceTransformer
import csv
import sqlite3
import sqlite_vss
model = SentenceTransformer('intfloat/e5-large-v2')

db = sqlite3.connect('./embeddings2.db', autocommit=True)
db.enable_load_extension(True)
sqlite_vss.load(db)

db.execute("CREATE TABLE IF NOT EXISTS embeddings_false(id INTEGER PRIMARY KEY, passage TEXT, passage_embedding BLOB);")

with open("cleaned.csv") as f:
    reader = csv.reader(f)
    for idx, passage in reader:
        embedding = model.encode(passage)[0]
        print(idx)
        db.execute("INSERT INTO embeddings_false(passage, passage_embedding) VALUES (?, ?)", (passage, embedding.tobytes()))
    db.commit()

db.execute("""create virtual table vss_passages using vss0(
  passage_embedding(1024),
);""")

db.execute("""insert into vss_passages(rowid, passage_embedding)
  select 
    rowid,
    passage_embedding
  from embeddings_false;""")
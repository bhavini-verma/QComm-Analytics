# Loads qc_reviews_clean.csv into MySQL. Usage: python load_mysql.py
import pandas as pd, mysql.connector, getpass
USER = 'root'
PASSWORD = getpass.getpass('MySQL password: ')  # prompted so the password isn't saved in the file
db = mysql.connector.connect(host='localhost', user=USER, password=PASSWORD, database='quickcommerce_iq')
cur = db.cursor(); cur.execute('SELECT app_name, app_id FROM apps'); ids = dict(cur.fetchall())
d = pd.read_csv('qc_reviews_clean.csv')
rows = [(r.reviewId, ids[r.app], r.content if isinstance(r.content, str) else '', int(r.score), int(r.thumbsUpCount),
         str(r.at)[:19], r.month, None if pd.isna(r.appVersion) else str(r.appVersion), r.collected_with,
         int(r.word_count) if not pd.isna(r.word_count) else 0, int(r.same_text_count), bool(r.non_latin_script)) for r in d.itertuples()]
sql = 'INSERT INTO reviews VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)'
for i in range(0, len(rows), 5000):
    cur.executemany(sql, rows[i:i+5000]); db.commit(); print('loaded', min(i+5000, len(rows)))
cur.execute('SELECT a.app_name, COUNT(*) FROM reviews r JOIN apps a USING(app_id) GROUP BY a.app_name'); print(cur.fetchall())

import sqlite3
import json

conn = sqlite3.connect('data/app_reviews.db')

cursor = conn.execute('SELECT cluster_label, review_ids_json FROM clusters ORDER BY cluster_label')
print('Cluster sizes:')
total = 0
cluster_sizes = []
for row in cursor.fetchall():
    ids = json.loads(row[1])
    size = len(ids)
    total += size
    cluster_sizes.append(size)
    print(f'  Cluster {row[0]}: {size} reviews')

print(f'\nTotal in clusters: {total}')
print(f'Total reviews in DB: 1000')
print(f'Reviews not in clusters (noise): {1000 - total}')
print(f'\nCluster sizes: {cluster_sizes}')

conn.close()

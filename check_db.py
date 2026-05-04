import sqlite3
import json

conn = sqlite3.connect('data/app_reviews.db')

# Total reviews
cursor = conn.execute('SELECT COUNT(*) FROM reviews')
print(f'Total reviews: {cursor.fetchone()[0]}')

# Total runs
cursor = conn.execute('SELECT COUNT(DISTINCT run_id) FROM reviews')
print(f'Total runs: {cursor.fetchone()[0]}')

# Reviews per run
cursor = conn.execute('SELECT run_id, COUNT(*) FROM reviews GROUP BY run_id')
print('\nReviews per run:')
for row in cursor.fetchall():
    print(f'  {row[0]}: {row[1]}')

# Check runs table
cursor = conn.execute('SELECT * FROM runs')
print('\nRuns table:')
for row in cursor.fetchall():
    print(f'  {row}')

# Check themes
cursor = conn.execute('SELECT COUNT(*) FROM themes')
print(f'\nTotal themes: {cursor.fetchone()[0]}')

# Check clusters
cursor = conn.execute('SELECT COUNT(*) FROM clusters')
print(f'Total clusters: {cursor.fetchone()[0]}')

conn.close()

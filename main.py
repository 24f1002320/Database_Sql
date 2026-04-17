import sqlite3

connection = sqlite3.connect("movie.db")
cursor = connection.cursor()

cursor.execute("create table movie (id integer, moive text, actor text, year integer, performance text)")

movie_list = [
    (1, '3 Idiots', 'Aamir Khan', 2009, 'Blockbuster'),
    (2, 'Baahubali: The Beginning', 'Prabhas', 2015, 'Blockbuster'),
    (3, 'KGF Chapter 1', 'Yash', 2018, 'Super Hit'),
    (4, 'Dangal', 'Aamir Khan', 2016, 'All-Time Blockbuster'),
    (5, 'Pushpa: The Rise', 'Allu Arjun', 2021, 'Blockbuster'),
    (6, 'RRR', 'Ram Charan & Jr NTR', 2022, 'Blockbuster'),
    (7, 'War', 'Hrithik Roshan', 2019, 'Hit'),
    (8, 'Pathaan', 'Shah Rukh Khan', 2023, 'Blockbuster'),
    (9, 'Jawan', 'Shah Rukh Khan', 2023, 'All-Time Blockbuster'),
    (10, 'Leo', 'Vijay', 2023, 'Hit')
]

cursor.executemany("insert into movie values (?, ?, ?, ?, ?)", movie_list)

# print database rows
for row in cursor.execute("select * from movie"):
    print(row)

# print specific rows
print("*" * 20)
cursor.execute("select * from movie where year = :c ", {"c" : 2023})
movie_search = cursor.fetchall()
print(movie_search)

connection.close()

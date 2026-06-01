# import sqlite3
#
# conn = sqlite3.connect(database="mydatebase.db")
# cur = conn.cursor()    # conn.cursor用于链接对象的游标，所有操作必须通过游标执行
#
# # cur.execute( 字符串 )
# # 意思：把这个字符串，发给数据库，让数据库去执行这条命令。
# # 字符串里的内容，就是 SQL 语句（数据库专用语言）。
# # 是 “命令”
# # 这条字符串单词不能乱改，顺序不能乱，关键字不能写错。
# cur.execute("""CREATE TABLE IF NOT EXISTS student
# (id INTEGER PRIMARY KEY AUTOINCREMENT,
# name TEXT NOT NULL,
# age INTEGER,
# score INTEGER)""")
# cur.execute("SELECT * FROM student")
# conn.commit()
# cur.execute("INSERT INTO student(name,age,score) VALUES (?,?,?)",("小明","18","90"))
# # INSERT INTO : SQL关键字→插入数据
# # student: 往哪个表插
# # ？：占位符（安全写法，必须用）
# # 批量插入写法
# # cur.execute 让游标执行SQL所有语句
# date=[("小红",17,85),("小刚",18,88)]
# cur.executemany("INSERT INTO student(name,age,score) VALUES (?,?,?)",date)
# # execuremany  执行多条语句
#
# conn.commit()   # 提交保存，必须写
#
# # 查询数据
# cur.execute("SELECT * FROM student")
# all_date = cur.fetchall()
# # "SELECT * FROM student"查询student表中所有数据
# # fetchall(): 取出所有数据，返回列表
# # all_data:存所有查询结果
# for row in all_date:
#     print(row)
#
# # 查询条件 WHERE
# cur.execute("SELECT * FROM student WHERE score > 86")


import sqlite3

# 1. 连接数据库（存在就打开，不存在就创建）
conn = sqlite3.connect("mydatabase.db")  # 你原来写的 mydatebase 少个 a，我帮你纠正了
cur = conn.cursor()

# 2. 建表（加 UNIQUE 防止同名重复）
cur.execute("""CREATE TABLE IF NOT EXISTS student (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,  -- 名字唯一，重复会报错不插入
    age INTEGER,
    score INTEGER
)""")

# 3. 关键：每次运行先清空表（保证永远只有3条）
cur.execute("DELETE FROM student")
conn.commit()

# 4. 插入数据（只插一次）
cur.execute("INSERT INTO student(name,age,score) VALUES (?,?,?)", ("小明", 18, 90))
data = [("小红", 17, 85), ("小刚", 18, 88),("小丽",18,77)]
cur.executemany("INSERT INTO student(name,age,score) VALUES (?,?,?)", data)
conn.commit()

# 5. 查询所有数据，打印
cur.execute("SELECT * FROM student")
all_data = cur.fetchall()
print("所有学生：")
for row in all_data:
    print(row)

# 6. 条件查询：分数>86
cur.execute("SELECT * FROM student WHERE score > 86")
print("\n分数>86：")
for row in cur.fetchall():
    print(row)

cur.execute("UPDATE student SET score = ? WHERE name = ?", (100, "小明"))
conn.commit()  # 修改完必须提交！！

# ----------------------
# 再查一遍，看是否改成功
# ----------------------
print("\n=== 修改后 ===")
cur.execute("SELECT * FROM student")
for row in cur.fetchall():
    print(row)

# 删除数据
cur.execute("DELETE FROM student WHERE name=?",("小刚",))
print("\n=== 删除后 ===")
cur.execute("select *FROM student")
for row in cur.fetchall():
    print(row)


# 关闭
cur.close()
conn.close()

'''conn = 开门
cur = 拿工具
干活...
cur.close()  # 放回工具
conn.close() # 关门
查：SELECT * FROM student
增：INSERT INTO student(name,age) VALUES(?,?)
改：UPDATE student SET score=100 WHERE name="小明"
删：DELETE FROM student WHERE name="小刚"
建表：CREATE TABLE ...2233'''
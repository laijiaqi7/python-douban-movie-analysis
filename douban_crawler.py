# 导入需要的库
import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt

# 1. 爬取豆瓣电影 Top25
url = "https://movie.douban.com/top250"
headers = {"user-agent": "Mozilla/5.0"}
res = requests.get(url, headers=headers)
soup = BeautifulSoup(res.text, "html.parser")

# 2. 解析电影信息
movies = []
for item in soup.find_all("div", class_="item"):
    title = item.find("span", class_="title").text
    rating = item.find("span", class_="rating_num").text
    link = item.find("a")["href"]
    movies.append([title, rating, link])

# 3. 保存成表格
df = pd.DataFrame(movies, columns=["电影名", "评分", "链接"])
df.to_excel("豆瓣电影TOP25.xlsx", index=False)
print("爬取完成，已保存为 Excel！")

# 4. 简单数据分析：评分分布统计
score_count = df["评分"].value_counts().sort_index()

# 5. 画图
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.bar(score_count.index, score_count.values)
plt.title("豆瓣TOP25电影评分分布")
plt.xlabel("评分")
plt.ylabel("数量")
plt.show()

print("数据分析完成！")

import requests
from bs4 import BeautifulSoup
import json
# 爬取貼文的網址，換任意看版
url = 'https://www.ptt.cc/bbs/LoL/index.html'
# 儲存貼文的列表
articles = []
# 已儲存貼文的數量
post_count = 0

# select 選出所有符合的元素，回傳一個列表
# select_one 選出第一個符合的元素，回傳一個元素

# 爬取前3頁貼文資料
for i in range(3): # 也可以寫成 while post_count < 10: 就不用第二個 break
    # 發送GET請求
    response = requests.get(url)
    # 解析HTML
    soup = BeautifulSoup(response.text, 'lxml')
    # 取得貼文列表
    posts = soup.select('.r-ent')


    # 走訪每一筆貼文
    for post in posts:
        # 取得推文數
        push = post.select_one('.nrec')
        push_count= push.text if push else '0'
        # 取得文章標題和網址
        title = post.select_one('.title a') # 找 title 類別內所有有 a 標籤的（超連結）
        if title:
            title_text= title.text # 拿到文章標題
            url_text= 'https://www.ptt.cc' + title['href'] # 拿到這篇文的相對網址，加上主網址變成完整網址
        else:
            title_text= '已刪除的文章'
            url_text= ''
        #*************************  驗收一修改區域  ***********************
        # 取得日期和作者
        date = post.select_one('.meta .date')
        author = post.select_one('.meta .author')

        # 將資料加入列表(字典)
        article = {'推文數': push_count, '文章標題': title_text, '文章網址': url_text, '日期': date.text, '作者': author.text}
        #****************************************************************
        articles.append(article)
        post_count += 1
        # 總文章數達到10篇就停止爬取
        if post_count >= 10 :
            break


    # 總文章數達到10篇就停止爬取
    if post_count >= 10 :
        break

    # 取得前一頁的網址
    paging = soup.select('.btn-group-paging a') # 抓網頁最下方所有超連結按鈕，順序為 最舊頁、上一頁、下一頁、最新頁
    url= 'https://www.ptt.cc' + paging[1]['href'] # 拿到上一頁的相對網址，加上主網址變成完整網址

# 儲存為JSON檔案，換任意看板
with open('ptt_LoL.json', 'w', encoding='utf-8') as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)

# ============================================================
# 4-1 圖片處理（OpenCV）— 精簡版
# 題目：Q1 讀取圖片、Q2 去雜訊（高斯模糊）、Q3 儲存結果
# 注意：這份檔案有 label start 和角色定義，只能放在獨立測試專案；
#       放進完整專案前，請刪掉「角色定義」「初始值設定」「label start」，
#       並在主線用 jump img_1 進入。
# ============================================================

# 角色定義
define p = Character("你", color="#00FFCC")
define aria = Character("ARIA", color="#FF9FE5", image="aria")
define sys = Character("NEXUS-9", color="#FF4444")
define boss = Character("老闆", color="#FFD700")

# 初始值設定
default aria_trust = 0
default score = 0


label start:
    scene red server room with fade
    show aria talk
    sys "【終極警報】Null-Void 正在切斷 AI 助理的雲端算力！"
    aria "我的參與度……將降到 20%% 甚至 0%%……接下來，只能靠你了……"
    "ARIA 在空中敲下最後一行指令，隨即消失。"
    "import cv2"
    hide aria
    jump img_1


# ==========================================
# 4-1：圖片處理（OpenCV 批次去雜訊）
# ==========================================
label img_1:
    scene virtual space with fade
    "行銷部辦公區。週一發表會的產品圖，全被駭客加上了條紋雜訊。"
    boss "幾百張素材全毀了！你得趕快寫腳本修復！"
    p "ARIA 已經幫我載入 cv2 了。剩下三步：讀取、去雜訊、存檔。"


# ---- 第 1 題：讀取圖片 ----
label img_q2:
    "第一步：把圖片檔 poster.png 讀進程式。"
    menu:
        # "選項 A：\nimg = cv2.imread('poster.png')":
        "選項 A：\n{image=question1} ":
            image question1:
                "question1.png"
                zoom 3 
            sys "讀取成功。提醒：路徑寫錯時，imread 不會報錯，只會回傳 None。"
            jump img_q3

        # "選項 B：\nimg = cv2.open('poster.png')":
        "選項 B：\n{image=question2} ":
            image question2:
                "question2.png"
                zoom 3 
            sys "AttributeError：cv2 沒有 open 這個函式。讀圖的函式是 im 加上 read。"
            jump img_q2

        # "選項 C：\nimg = cv2.imshow('poster.png')":
        "選項 C：\n{image=question3} ":
            image question3:
                "question3.png"
                zoom 3 
            sys "imshow 是『顯示圖片視窗』，不是讀檔。"
            jump img_q2


# ---- 第 2 題：去雜訊（高斯模糊）----
label img_q3:
    "第二步：去除雜訊。高斯模糊的核大小必須是奇數。"
    menu:
        # "選項 A：\nclean = cv2.GaussianBlur(img, (5, 5), 0)":
        "選項 A：\n{image=question4} ":
            image question4:
                "question4.png"
                zoom 2 
            sys "執行成功。核越大越模糊，細節也會越少。"
            jump img_q4

        # "選項 B：\nclean = cv2.GaussianBlur(img, (4, 4), 0)":
        "選項 B：\n{image=question5} ":
            image question5:
                "question5.png"
                zoom 2 
            sys "error：核大小必須是正奇數，4 是偶數。"
            jump img_q3

        # "選項 C：\nclean = cv2.GaussianBlur(img, 5)":
        "選項 C：\n{image=question6} ":
            image question6:
                "question6.png"
                zoom 2 
            sys "TypeError：核大小要寫成 (寬, 高)，還需要標準差參數。"
            jump img_q3


# ---- 第 3 題：儲存結果 ----
label img_q4:
    "第三步：把處理好的圖片存成檔案。"
    menu:
        # "選項 A：\ncv2.imwrite('fixed.png', clean)":
        "選項 A：\n{image=question7} ":
            image question7:
                "question7.png"
                zoom 3 
            sys "儲存成功。imwrite 的順序是：檔名在前，圖片資料在後。"
            jump img_clear

        # "選項 B：\ncv2.imwrite(clean, 'fixed.png')":
        "選項 B：\n{image=question8} ":
            image question8:
                "question8.png"
                zoom 3 
            sys "參數順序顛倒了，第一個必須是檔名。"
            jump img_q4

        # "選項 C：\ncv2.save('fixed.png', clean)":
        "選項 C：\n{image=question9} ":
            image question9:
                "question9.png"
                zoom 3 
            sys "AttributeError：cv2 沒有 save。寫入圖片的函式是 im 加上 write。"
            jump img_q4


label img_clear:
    "幾百張圖片在 5 秒內完成修復，影像完美恢復！"
    boss "太好了！發表會有救了！"
    p "多虧了 ARIA 最後留下的那一行。"
    return

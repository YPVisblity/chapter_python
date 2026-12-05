#序章:(這裡主要描述為何需要去修復機器，以及你所扮演的角色)
#角色定義
define p = Character("你", color="#00FFCC")           # 玩家（工程師）
define aria = Character("ARIA", color="#FF9FE5")       # AI 助手（鷹架式引導）
define sys = Character("NEXUS-9", color="#FF4444")     # 系統警報音
define boss = Character("老闆", color="#FFD700")     # 遠端連線的上司

init python:
    import time
    import json

    # 紀錄錯誤發生的時間點
    def mark_error_occurred():
        global error_start_time
        error_start_time = time.time()

    # 紀錄錯誤修復並計算耗時（秒）
    def mark_error_fixed():
        global error_start_time, fix_duration
        if error_start_time > 0:
            fix_duration = round(time.time() - error_start_time, 2)
            error_start_time = 0


# 發送 API 寫入資料庫
    def send_research_logs():
        url = "https://your-api-domain.com/api/save_log"
        payload = {
            "score": score,
            "ai_accept_count": ai_accept_count,
            "ai_reject_count": ai_reject_count,
            "fix_duration": fix_duration
        }
        headers = {'Content-Type': 'application/json'}
        try:
            renpy.fetch(url, method="POST", json=payload, headers=headers, timeout=5)
        except Exception as e:
            print("Log 上傳失敗:", e)







#初始值設定
default aria_trust = 0
default score =0
default ai_accept_count = 0
default ai_reject_count = 0
default error_start_time = 0
default fix_duration = 0

label start:
    "任務開始。"
    $ mark_error_occurred()

   
#label start:
    #scene server_room with fade

    "昏暗的企業伺服器機房。冷白燈光打在密密麻麻的機架上，警示燈不停閃爍紅光。"
    scene red server room
    show boss talk:
        xalign 0.5
        ease 0.5 zoom 1.4

    boss "喂，你聽得到嗎？NEXUS-9 的核心系統在三小時前開始異常，我們部署的Python專案陸續發生邏輯錯誤，導致崩潰。"
    boss "那些AI自動生成的程式碼產生了未知的錯誤，把系統鎖死成了好幾個獨立的數據密室。"
    hide boss talk
    show prelude1 with dissolve:
        xalign 0.5
        yalign 0.3
        zoom 1.5
    boss "你是我們最後一張牌。進去把他修好。"
    hide prelude1
    show boss awkward:
        xalign 0.5
        zoom 1.4

    p "我一個人？"

    boss "不是。系統裡有一個AI協作模組，代號ARIA。它會在旁邊提供測試回饋和除錯線索，但最終動手的還是你。"
    boss "時限六小時。開始吧。"

    hide boss awkward

    # sfx:sfx_boot（傳送音效） 
    #scene nexus_core with dissolve  #傳送進空間的畫面

    "意識被拉進虛擬空間。眼前是無盡延伸的數據走廊，地板是半透明的程式碼流。"
    scene virtual space
    
    show prelude2closeeyes with dissolve:
        xalign 0.5
        yalign 0.3
        zoom 1.5

    pause(1.0)
    
    show prelude2openeyes with dissolve:
        xalign 0.5
        yalign 0.3
        zoom 1.5
    
    pause(2.0)

    #show aria  at center #AI助手
    hide prelude2closeeyes
    hide prelude2openeyes
    show aria talk:
        zoom 1.2
        right
    aria "連線確認。你好，工程師。我是ARIA，你的協作模組。"


    aria "NEXUS-9 有多個Python專案的執行環境遭到封鎖。每一個異常的專案，都形成了一個無法通行的密室，我會陪你逐一排除。"
    aria "準備好了嗎？"

    menu:
        "準備好了。":
            $ aria_trust += 1
            show aria talk:
                zoom 1.2
                right
            aria "很好。最後一間密室是多媒體測試，跟我來。"
            hide aria talk
            show aria leave:
                xalign 0.6
                zoom 1.2
            show aria leave:
                xalign 0.6
                yalign 5.0
            with move
                
        "等一下，這裡是哪？":

            show aria talk:
                zoom 1.2
                right
            aria "虛擬伺服器核心空間。你的意識已經數位化。別太緊張，你不會真的死在這裡的。"
            aria "大概不會。"
            hide aria talk





label chapter4_intro:
        "整棟辦公大樓的燈光突然熄滅。幾秒後，紅色的應援燈緩緩亮起，四周的虛擬數據走廊開始崩解。"
        sys "【終極警報】Null-Void 發現防線被破，正在切斷 AI 助理的雲端算力！"
        aria "啊……我的核心連線……要被切斷了……"
        "ARIA 的身體開始變得半透明，全息投影斷斷續續，發出沙沙的雜訊聲。"
        aria "接下來的 Layer 4……多媒體應用……我的參與度將降到 20%% 甚至 0%%……我只能提供極少提示，甚至……甚至無法幫你寫任何一行 Code……"
        p "ARIA！撐住啊！"
        aria "相信……你自己的……應用能力……行銷部……OpenCV……"
        "【系統提示:AI 助理 ARIA 已斷線，進入離線託管狀態。接下來的關卡將由學生完全主導。】"
        jump chapter4_1




    # 4-1：OpenCV 批次去雜訊
image question9:
    "question9.png"
    zoom 3.5
    anchor (0.5, 0.5)
    xpos 0.35
    ypos 0.40

label chapter4_1:
        "行銷部辦公區。桌上散落著週一盛大發表會的企劃書，螢幕上的產品宣傳圖全部被駭客加上了厚重的條紋雜訊與惡意色偏。"
        boss "完蛋了，幾百張 KOL 合作素材和產品圖全毀了！AI 現在只在螢幕上吐出三個字:『OpenCV』，然後就完全死機了！"
        p "沒時間指望 AI 了。只能我自己寫自動化批次修復腳本了。"
        "畫面上是一片空白的編輯器，你必須在代碼開頭引入正確的 OpenCV 函式庫名稱。"
        
        "【編輯器提示】"
        #{image=question9}
        #import ________\nfor file in glob.glob('*.png'):\n    img = cv2.imread(file)...

        label ch4_1_input:

            show question9 with dissolve
            window show

            python:
                ans_4_1 = renpy.input("請輸入要 import 的 OpenCV 核心函式庫模組名稱：", default="").strip()

            hide question9 with dissolve
            window auto

            if ans_4_1 == "cv2":
                "aria" "(系統自動日誌) 成功載入 cv2 模組！幾百張圖片在 5 秒內完成批次去雜訊與色彩通道修復，影像完美恢復！"
                "【系統提示: 處理效率與品質評測優良。成功拯救行銷部的發表會素材！】"
                jump chapter4_2
            elif ans_4_1.lower() == "opencv":
                "aria" "(系統自動日誌) ModuleNotFoundError: No module named 'opencv'。注意：雖然外包裝叫 OpenCV，但 Python 導入時必須使用其核心縮寫！"

                jump ch4_1_input
            else:
                "aria" "(系統自動日誌) 無法辨識的模組。發表會迫在眉睫，行銷部亂成一團！"
              
                jump ch4_1_input


    # 4-2：音訊阻塞與多執行緒審查
image question12:
    "question12.png"
    zoom 3.5
    anchor (0.5, 0.5)
    xpos 0.35
    ypos 0.40

label chapter4_2:
        "員工休息區。廣播喇叭正傳出駭客留下的刺耳高頻雜訊(Noise)，福委會的點歌介面整個死當卡死。"
        "隔壁桌那位平時自稱『程式大神』的豬隊友同事一臉自信地走過來。"
        "同事" "嘿！我剛才幫辦公室音樂系統寫了一段修正 Code。我打包票沒問題，你直接部署上線吧！"
        p "等一下……音訊解碼與播放的巨量運算全被他塞在了 GUI 的主執行緒裡，難怪介面會卡死。我必須用多執行緒重構它！"
        
        "【重構提示】"
        #\nimport ________\nt = threading.Thread(target=play_audio)\nt.start()

        label ch4_2_input:

            show question12 with dissolve
            window show

            python:
                ans_4_2 = renpy.input("請輸入要導入的多執行緒標準函式庫名稱（全部小寫）：", default="").strip()

            hide question12 with dissolve
            window auto

            if ans_4_2 == "threading":
                "aria" "(系統自動日誌) 審查與重構精準！成功導入 threading。音訊解碼移至背景執行，刺耳雜訊消失，介面流暢無比！"
                "【系統提示: 程式判斷能力評測達標。成功防範豬隊友的二次災難。】"
                jump chapter4_3
            else:
                "aria" "(系統自動日誌) 災難部署！未處理主執行緒卡頓問題。喇叭爆發出更大的噪音，整個福利系統伺服器當死燒毀！"


                jump ch4_2_input

    # 4-3：總機房 TTS 語音合成解鎖
image question13:
    "question13.png"
    zoom 3.5
    anchor (0.5, 0.5)
    xpos 0.35
    ypos 0.40

label chapter4_3:
        "終於來到了最深處的總機房大門前。然而大門被厚重的電子鎖鎖死，畫面上顯示出駭客最後的嘲諷字條。"
        "字條 『想要重啟系統？密碼隱藏在底層的加密文字檔中。但本大門只接受語音聲學頻率解鎖，你們的語音模組已經被我報廢了，慢慢猜吧！』"
        boss "客服部的無障礙語音導覽與自動回覆系統完全故障了！如果沒辦法用語音把密碼『讀出來』，我們就一輩子被關在辦公室裡了！"
        p "這是最後一關了……AI 參與度 0%%。我必須完全主導，當場寫出一個 TTS (Text-to-Speech) 語音合成模組！"
        "畫面上是一片黑暗的終端機，你需要引用 Python 最經典的文字轉語音函式庫。"
        
        "【終端機提示】"
            #\nfrom ______ import gTTS\ntts = gTTS(text=password， lang='en')\ntts.save('lock.mp3')
        label ch4_3_input:

            show question13 with dissolve
            window show

            python:
                # 測試學生是否知道 gTTS 函式庫導入時的模組名稱（全小寫）
                ans_4_3 = renpy.input("請輸入正確的 TTS 來源函式庫名稱（全部小寫）：", default="").strip()

            hide question13 with dissolve
            window auto

            if ans_4_3 == "gtts":
                "【系統提示: 密碼文字成功轉換為清晰的語音輸出:'NEXUS_RESET_2026'】"
                "機房大門偵測到正確的語音頻率，發出機械解鎖聲，轟然開啟！"
                jump chapter4_clear
            elif ans_4_3 == "pyttsx3":
                # 如果學生打另一個知名的離線 TTS 函式庫，也算他對！但給予對應的劇情台詞
                "【系統提示: 成功調用 pyttsx3 離線語音引擎，成功初始化 TTS 語音！】"
                "清晰的電子合成音在大廳響起：'NEXUS_RESET_2026'。大門轟然開啟！"
                jump chapter4_clear
            else:
                "aria" "(系統自動日誌) ModuleNotFoundError: 找不到該名稱的語音合成函式庫。大門毫無反應。"


                jump ch4_3_input            


label chapter4_clear:
    "一陣強大的綠色光芒由機房中心擴散至整棟大樓。所有的螢幕瞬間亮起，恢復成熟悉的辦公室介面。"
    sys "【系統通告】Null-Void 病毒已被全數清除。所有業務部門系統重啟完畢，運作良好。"
    "全息投影閃爍，ARIA 的身影重新凝聚，露出了欣慰的笑容。"
    show aria default with Dissolve(0.5)
    aria "連線全面恢復！工程師，你成功了！在沒有我提供語音與程式碼邏輯的情況下，你竟然獨自完成了多媒體與自動化測試的重建！"
        
    # 計算最終成績    
    # if score >= 60:
    show aria talk:
        right
    with move   
    aria "你展現了極高水準的『測試驅動思維』與『獨立應用能力』，你是真正的核心架構師！"
    boss "太感謝你了！明天的週一例會，我會正式宣布晉升你為我們的首席資訊長(CIO)！現在，給自己開一罐慶祝的啤酒吧！"
    "【辦公室數據密室逃脫——成功！THE END】"

    # else:
    #     show aria talk:
    #         right
    #     with move   
    #     aria "最終結算得分:[score] 分。分數未達到標準，最終修復宣告失敗……"
    #     "【辦公室數據密室逃脫——失敗！THE END】"
    return

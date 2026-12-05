# ============================================================
# 4-3 語音應用（TTS 文字轉語音）— 精簡版（ARIA 留下）
# 題目：Q1 匯入 gTTS、Q2 儲存成音檔、Q3 網路中斷後改用離線的 pyttsx3
# 沿用 4-2 的設定：ARIA 留在畫面上給簡短提示，不計分。
# 注意：這份檔案有 label start 和角色定義，只能放在獨立測試專案；
#       放進完整專案前，請刪掉「角色定義」「初始值設定」「label start」，
#       並在主線用 jump tts_1 進入。
# 文字中的 [ 要寫成 [[ ，{ 要寫成 {{ 。
# ============================================================

# 角色定義
define p = Character("你", color="#00FFCC")
define aria = Character("ARIA", color="#FF9FE5", image="aria")
define sys = Character("NEXUS-9", color="#FF4444")
define boss = Character("老闆", color="#FFD700")

# 初始值設定
default score = 0


label start:
    scene virtual space with fade
    show aria talk:
        zoom 1.2
        right
    aria "最後一道門了……我的算力還剩一點點，我會盡量提示你。"
    jump tts_1


# ==========================================
# 4-3：語音應用（TTS 文字轉語音）
# ==========================================
label tts_1:
    "總機房大門前。厚重的電子鎖上，貼著駭客留下的字條。"
    "字條：『本門只接受語音解鎖。你們的語音模組，已經被我報廢了。』"
    boss "只要把密碼『唸』給大門聽，門就會開！你得馬上寫出一個文字轉語音的程式！"
    p "密碼存在變數 password 裡。我要把它轉成聲音。"
    aria "線索：Python 有個很有名的文字轉語音套件，名字叫 gTTS。"


# ---- 第 1 題：匯入 gTTS ----
label tts_q1:
    "第一步：匯入 gTTS，下面哪一種寫法正確？"
    menu:
        "選項 A：\nfrom gtts import gTTS":
            sys "正確。套件名稱是全小寫的 gtts，裡面的類別是 gTTS。"
            aria "沒錯，大小寫要分清楚。"
            jump tts_q2

        "選項 B：\nimport gTTS from gtts":
            sys "SyntaxError。這是 JavaScript 的寫法，Python 是『from 套件 import 項目』。"
            aria "Python 的順序，是 from 在前面。"
            jump tts_q1

        "選項 C：\nfrom gTTS import gtts":
            sys "ModuleNotFoundError。套件名稱和類別名稱的大小寫，被你顛倒了。"
            aria "套件是全小寫，類別才有大寫字母。"
            jump tts_q1


# ---- 第 2 題：儲存成音檔 ----
label tts_q2:
    "第二步：你已經寫好 tts = gTTS(text=password, lang='en')，要怎麼把語音存成音檔 lock.mp3？"
    menu:
        "選項 A：\ntts.save('lock.mp3')":
            sys "正確。save() 會把合成好的語音，存成指定檔名的音檔。"
            aria "音檔做好了……試著播放看看。"
            jump tts_q3_intro

        "選項 B：\ntts.write('lock.mp3')":
            sys "AttributeError：gTTS 物件沒有 write 這個方法。"
            aria "存檔的英文，最直接的那個字。"
            jump tts_q2

        "選項 C：\ntts.export('lock.mp3')":
            sys "AttributeError：gTTS 物件沒有 export 這個方法。"
            aria "別想得太複雜，最簡單的那個動詞就好。"
            jump tts_q2


# ---- 第 3 題：離線語音 ----
label tts_q3_intro:
    "你按下播放。然而螢幕上跳出紅色警告。"
    sys "ConnectionError：無法連線至外部伺服器。機房對外的網路，被駭客切斷了。"
    p "gTTS 每次合成都要連網，現在完全派不上用場。"
    aria "還有一個……不需要網路的套件，叫 pyttsx3。"

label tts_q3:
    "第三步：用 pyttsx3 在完全離線的狀態下，把密碼唸出來。哪一種寫法才會真的發出聲音？"
    menu:
        "選項 A：\nengine = pyttsx3.init()\nengine.say(password)\nengine.runAndWait()":
            sys "正確。say 負責排入要唸的內容，runAndWait 才會真正播放，並等它唸完。"
            jump tts_clear

        "選項 B：\nengine = pyttsx3.init()\nengine.say(password)":
            sys "沒有聲音。say 只是把內容排進佇列，少了 runAndWait，不會真的播放。"
            aria "只是『排隊』，還沒有『開始唸』。"
            jump tts_q3

        "選項 C：\ntts = gTTS(text=password, lang='en')\ntts.save('lock.mp3')":
            sys "又是 ConnectionError。gTTS 需要網路，現在還是不能用。"
            aria "別忘了，網路已經被切斷了。"
            jump tts_q3


label tts_clear:
    "清晰的電子合成音在大廳響起：『NEXUS_RESET_2026』。"
    "大門偵測到正確的語音頻率，發出機械解鎖聲，緩緩開啟。"
    boss "太好了，我們出得去了！"
    aria "你成功了……謝謝你，一直相信我。"
    hide aria
    return

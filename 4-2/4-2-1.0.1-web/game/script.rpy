# ============================================================
# 4-2 多媒體（音訊播放與多執行緒）— 精簡版（ARIA 留下）
# 題目：Q1 找出介面卡死的原因、Q2 正確啟動執行緒、Q3 替執行緒傳入參數
# 劇情調整：ARIA 算力微弱，但沒有斷線，全程留在畫面上給簡短提示。
# 沿用你的版本：不計分。
# 注意：這份檔案有 label start 和角色定義，只能放在獨立測試專案；
#       放進完整專案前，請刪掉「角色定義」「初始值設定」「label start」，
#       並在主線用 jump med_1 進入。
# 文字中的 [ 要寫成 [[ ，{ 要寫成 {{ 。
# ============================================================

# 角色定義
define p = Character("你", color="#00FFCC")
define aria = Character("ARIA", color="#FF9FE5", image="aria")
define sys = Character("NEXUS-9", color="#FF4444")
define boss = Character("老闆", color="#FFD700")
define colleague = Character("豬隊友同事", color="#AAAAAA")

# 初始值設定
default score = 0


label start:
    scene virtual space with fade
    sys "【警報】員工休息區廣播系統異常。"
    show aria talk:
        zoom 1.2
        right
    aria "連線……恢復了一點點。我的算力只剩一小部分，不能幫你寫程式，但我會在旁邊給你提示。"
    jump med_1


# ==========================================
# 4-2：多媒體（音訊與多執行緒）
# ==========================================
label med_1:
    "員工休息區。廣播喇叭傳出刺耳的雜訊，點歌介面整個卡死，按什麼都沒反應。"
    colleague "我剛寫好修正程式，音樂解碼和介面都放在同一段，我打包票沒問題，直接上線吧！"
    p "等一下。這種寫法，介面一定會卡死。"
    "你打開他的程式碼，發現播放音樂的函式 play_audio，直接在程式主流程裡呼叫。"
    aria "線索：電腦同一時間只有一個『主執行緒』在處理介面。"


# ---- 第 1 題：找出原因 ----
label med_q1:
    "第一步：為什麼播放音樂時，介面會整個卡死？"
    menu:
        "音訊解碼與播放，佔住了主執行緒，介面沒機會更新":
            sys "正確。主執行緒一次只能做一件事，解碼和播放時間很長，介面就被擋住了。"
            aria "沒錯。要解決它，就得把播放工作交給別的執行緒。"
            jump med_q2

        "電腦的網路速度太慢":
            sys "播放本機音樂檔，與網路速度無關。"
            aria "再想想……介面卡住，是誰在忙？"
            jump med_q1

        "音樂檔案的名稱太長":
            sys "檔名長度不會讓介面卡死。問題出在執行緒。"
            aria "答案跟檔案無關，跟執行的『位置』有關。"
            jump med_q1


# ---- 第 2 題：正確啟動執行緒 ----
label med_q2:
    "第二步：把播放工作移到背景執行緒。你已經建立了 t = threading.Thread(target=play_audio)，要怎麼啟動？"
    menu:
        "選項 A：\nt.start()":
            sys "正確。start() 會開啟新執行緒在背景執行，主執行緒可以繼續處理介面。"
            aria "介面……有反應了！"
            jump med_q3

        "選項 B：\nt.run()":
            sys "run() 只是普通地呼叫函式，仍在主執行緒執行，介面照樣卡死。"
            aria "run 不會開新執行緒喔……要『開始』一個新的，該用哪個詞？"
            jump med_q2

        "選項 C：\nt.start()\nt.join()":
            sys "join() 會讓主執行緒停下來等它跑完，等於沒有用多執行緒。"
            aria "start 是對的，但後面那一行，又讓主執行緒乖乖等著了。"
            jump med_q2


# ---- 第 3 題：傳入參數 ----
label med_q3:
    "第三步：要讓執行緒播放指定的歌曲 song.mp3，參數該怎麼傳？"
    menu:
        "選項 A：\nthreading.Thread(target=play_audio('song.mp3'))":
            sys "這樣寫會在建立執行緒時就直接呼叫函式，結果又在主執行緒播放了。target 只能放函式本身，不能加括號。"
            aria "target 後面，只能放函式的名字，不能直接執行它。"
            jump med_q3

        "選項 B：\nthreading.Thread(target=play_audio, args=('song.mp3',))":
            sys "正確。函式放在 target，參數用 args 傳入，而且必須是 tuple，單一參數後面要加逗號。"
            jump med_clear

        "選項 C：\nthreading.Thread(target=play_audio, args='song.mp3')":
            sys "TypeError。args 必須是 tuple，字串會被拆成一個個字元當成多個參數。"
            aria "args 要放的是一組參數，只有一個的時候，記得補上逗號。"
            jump med_q3


label med_clear:
    "音樂在背景流暢播放，雜訊消失，點歌介面也恢復了反應。"
    colleague "……好啦，這次算你厲害。"
    boss "多媒體系統修復完成，幹得好！"
    aria "我就知道……你辦得到。"
    hide aria
    return

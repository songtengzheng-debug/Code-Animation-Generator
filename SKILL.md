# 17 程式寫動畫（獨立做法｜Three.js＋Remotion 3D 卡通短片＋Blender 進階分支＋50 個專業提示詞）

> **獨立檔案定位聲明（2026-12-26 新規）**：本檔為**完全獨立、自成一套**的「程式寫動畫」製作手冊，與 AI 生圖／AI 生影片流程分開使用。完整選題、配音、字幕、上傳流程見配套倉庫：[YT-](https://github.com/songtengzheng-debug/YT-)（將更名為 `AI-Video-Auto-Pipeline-Image-Video-Voice-Edit`，GitHub 會自動轉址）。
> **核心紅線**：**永久封殺舊式簡陋 HTML／SVG／GSAP 程式火柴人**（那種完全不能看）；唯一核准的程式寫動畫做法，是照 YouTube 教學《How to Make Viral Animated Shorts Using Claude》（`OtbLL6OBNE4`，Mr omi）與其免費 MIT 技能倉庫 `mromidev/claude-animated-shorts`，以及延伸整合之 5 支實戰教學（`-NKUNYqDOvA`、`1mZ7cCHVJTk`、`UGnDQQ16iyc`、`oiVnIoRoDV0`、`2sdhUgGsgOM`）與 2 個開源倉庫（`opus-5.6-workflow`、`ai-film-scene-recreation`）的**「先量測 30fps 寫實數值→Three.js＋Remotion 打造 2D 角色在彩色 3D 世界（或 Blender 真 3D）→多代理分檔精修→逐幀並排對照品管」**標準。

---

## 一、這一步的目的（一句話）
不用 AI 影片生成點數、不靠簡陋 SVG 畫線，直接用 **Three.js＋Remotion 程式碼**（或進階 Blender Python 腳本）寫出「**2D 可愛扁平豆頭角色站在有黑墨線、有景深、有暖光紫影的彩色 3D 世界裡**」的 2K 高質感動畫短片與解說長片，且每一個視覺與聲音參數都用 **30fps 實測數字寫死**。

## 二、輸入（上一步交來什麼）
1. **約 20 支同風格參考短片**（僅供本機私下拆解風格數值，**嚴禁上傳、公開、轉發，嚴禁抄襲對方故事、角色或鏡頭**）。
2. **本頻道 100% 原創主題與查證事實**：一個有物理因果、畫面好懂的真實奇聞／歷史／大腦科學故事＋一個日常生活類比（例如：74 名士兵齊步走震垮鐵橋 → 用「推小孩盪鞦韆」類比共振）。
3. **本片人聲配音檔（`voice.wav`）與精準逐字時間軸（`words.json`）**：所有鏡頭切換、角色眨眼與表情反應都對齊 `words.json`，且**視覺反應提早 0–3 幀（0–100ms）落在對應字詞前**。

## 三、用哪個 AI 工具與免費環境安裝（付費項目明標不買）

### 3.1 完全免費開源工具清單（全部 $0）
| 類別 | 工具名稱 | 用途與授權說明 |
| :--- | :--- | :--- |
| **核心渲染引擎（主力）** | **Node.js + Remotion + `@remotion/three` + Three.js** | 在 Remotion 裡跑 Three.js 3D 場景與 2D 角色卡板。**授權提醒**：Remotion 對**個人與 3 人以下公司免費**（超過 3 人公司須購商業授權，使用前請務必確認 `https://www.remotion.dev/license`）。 |
| **開源免費 Skill 範本** | **`mromidev/claude-animated-shorts`**（MIT 授權） | 含完整 3D 場景、角色、墨線、景深、調色、合成音效與 QA 腳本（`short_qa.py`、`sbs_sheet.py`）。 |
| **影像與音訊處理** | **Python 3 + FFmpeg** | 30fps 抽幀量測、合成音效混音（`mix.py`）、影片音訊封裝（`-map 0:v:0 -map 1:a:0`）、全幀 QA。 |
| **免費 3D 物件與材質** | **Kenney Nature Kit（CC0）**、**Poly Haven（CC0）**、**Sketchfab（CC BY 4.0）** | 免費 3D 道具、建築與掃描模型（使用 CC BY 4.0 必在說明欄標註作者）。 |
| **進階真 3D 路線（選配）** | **Blender（開源免費）＋Kimodo（`github.com/nv-tlabs/kimodo` 開源動作模型）** | 若要做 3D 紀錄片（`oiVnIoRoDV0`）、方塊人動畫（`UGnDQQ16iyc`）或寫實電影（`-NKUNYqDOvA`），改用 Blender 無頭模式跑 Python 腳本。 |

> **付費項目明確標註（本套一律不買）**：
> - Mr omi 的 Skool 社群（AI Creator Lab）＝**付費，不買**（只用他公開的 3 個免費 GitHub 倉庫與影片教學）。
> - 雲端租用 GPU（如 RTX 5090 約 $0.80/小時、整片 $5.72–$13）＝**付費，不買**（改在本機免費分鏡拆段算圖，先出 0.5 倍靜格過關才算最終 2K）。
> - 付費 Claude Ultra / ChatGPT Pro 帳號＝**付費，不買**（見下方 3.3 總導演 AI 外包省流量策略）。

### 3.2 一分鐘免費環境安裝與防爆硬碟設定（白話照抄）
```bash
# 1. 確認已裝免費基礎工具（Node.js 18+、Python 3.10+、FFmpeg）
node -v && python3 --version && ffmpeg -version

# 2. 下載免費 MIT 技能倉庫（可直接當專案起手範本）
git clone https://github.com/mromidev/claude-animated-shorts.git ~/cartoon-3d-skill

# 3. 建立 Remotion + Three.js 專案並安裝套件
mkdir -p ~/my-cartoon-short && cd ~/my-cartoon-short
npm init -y
npm install remotion @remotion/cli @remotion/three three @types/three react react-dom

# 4. 【極重要防爆硬碟設定】Remotion 每次打包都會把 public/（約 1.3 GB）複製進暫存資料夾且不會自動刪！
# 4 輪測試曾把系統碟塞爆 60–110 GB 導致 ENOSPC 算圖失敗！
# 請把暫存目錄改到大容量硬碟（注意 JS 字串裡路徑一律用正斜線 "/"，絕不用反斜線 "\r" 會變換行符）：
export REMOTION_TMP="/big-drive/remotion-tmp"
export TEMP="$REMOTION_TMP"
export TMP="$REMOTION_TMP"
mkdir -p "$REMOTION_TMP"
# 專案完工且沒有在算圖時，手動清理 $REMOTION_TMP 裡的 remotion-webpack-bundle-* 與 puppeteer_dev_chrome_profile-*
```

### 3.3 總導演 AI 零流量外包給免費外部 AI 分工策略（對齊配套自動化流程）
- **嚴禁把寫幾千行 Three.js／Blender 程式碼與 7 份數據報告的耗 Token 重活壓在單一總導演 AI 身上**。
- 正確分工：**總導演 AI 只當「總導演」**（管理 `story.ts` 時間軸、檢查並排對照圖、核對 QA 報告），把耗額度工作透過配套流程（見 [https://github.com/songtengzheng-debug/YT-](https://github.com/songtengzheng-debug/YT-)）每日巡檢的免費外部 AI（OpenRouter 免費高思考模型、Google AI Studio Gemini 免費額度、免費程式碼模型）拆成 **5 個各自鎖死檔案權限的獨立沙盒** 同時做，**誰都不准改別人的檔案**：
  1. `cam` 沙盒：只改 `story.ts`（鏡頭軌跡、切鏡、衝擊震動、景深表、前景遮擋物）
  2. `world` 沙盒：只改 `world.ts`、`lights.ts`、`shade.ts`、`grade.ts`（太陽、天空、霧氣、色調）
  3. `mat` 沙盒：只改 `paint.ts`、`build.ts`（手繪材質、建築、道具與視線遮擋清除）
  4. `char` 沙盒：只改 `toon.ts`、`cast.ts`、`cardshade.ts`（2D 豆頭角色、表情庫、走路、卡板受光）
  5. `post` 沙盒：只改 `ink.ts`、`Bridge.tsx`、`lensblur.ts`（3D 世界黑墨線、後製順序、景深模糊、微光）
- 做完用 `python scripts/bridge_merge.py` 逐檔合併、跑 `npx tsc --noEmit` 檢查，再把主版同步回 5 個沙盒進入下一輪。

---

## 四、跨來源衝突裁決與實測黃金數值總表（全部來自實測報告，絕不憑感覺）

### 4.1 跨來源衝突裁決（步驟五）
| 衝突項目 | 衝突兩方說法 | 最終 99 分裁決與原因 |
| :--- | :--- | :--- |
| **鏡頭是不是 80% 靜止？** | `STYLE_BIBLE.md` 初期粗測說「80% 靜止、移動是 ease-out 爆發」 vs `motion.md` 精測推翻 | **採 `motion.md`**：65% 畫面都在動！靜止鏡必須每幀緩推 **0.15–0.35%/f**（爆詞 0.6%/f），大移動是 **18–40 幀對稱緩入緩出（約 23 幀、峰值 14–16 px/f @720p）**，絕不 3 幀瞬切。 |
| **角色頭是蛋形還是圓形？** | 初期肉眼筆記以為「蛋形長頭（H/W 1.17）」 vs `characters.md` 實測 38 顆頭推翻 | **採 `characters.md`**：參考頭其實更圓，**高寬比 H/W = 0.93–0.94**（略寬於高、頂端微尖、下巴略收、約 10% 左右不對稱、無腮紅無眼神高光）。 |
| **要不要加膠片顆粒？** | Repo 2 寫實電影（`06_film_look.md`）加微顆粒 vs 3D 卡通短片（`SKILL.md`）實測零顆粒 | **3D 卡通短片一律關閉顆粒（Film Grain = OFF）**：加 2.5% 顆粒會讓 2K 檔從 ~250 MB 暴漲成 910 MB 且上傳 YouTube 糊成泥；僅 Blender 寫實電影分支才加微顆粒。 |
| **字幕與語言規則** | 原 Skill 註記英文無字幕 vs 多語頻道 24 國語言總規範 | **對齊多語總規範**：3D 算圖畫面本體 100% 零文字；最後混音封裝時，**中文頻道僅燒繁中、英文頻道僅燒英文**，其餘 24 國走 YouTube Studio CC 與多音軌。 |
| **混音響度目標** | `STYLE_BIBLE.md` -14 LUFS vs `mix.py` -15 LUFS vs `08_sound.md` -16 LUFS | **統一鎖死 -14 至 -15 LUFS、真峰值 ≤ -1.2 dBTP**；人聲不變、音樂避讓 -3.0 dB（依 `words.json` 精準觸發，pre 0.08s / post 0.12s / att 0.07s / rel 0.45s）。 |

### 4.2 「為什麼第一版看起來超廉價？」7 大實測修復數字表（全部從 7 份報告原數抄死）

| 檢查領域 | 第一版廉價毛病（實測） | 99 分修復目標數字（直接寫死進程式碼） |
| :--- | :--- | :--- |
| **1. 墨線描邊（`outlines.md`）** | 3D 世界 **0/20** 邊有墨線（因墨線跟景深模糊塞在同一個 EffectPass 被抹掉！） | 參考片 **74%（36/49）** 幾何邊有黑線！必須把 `ink` 拆成**獨立第一道 Pass** 跑在景深模糊前面；線色 `#030303`、1080p 寬 **5.1 px（近 6m）→ 3.3 px（遠 90m）**、轉折角 ≥35° 觸發；2D 角色放 `NOINK` 圖層（自帶深梅紫 `#241726` 粗細變化外線，底部陰影側厚 3 倍）。 |
| **2. 景深模糊（`depth.md`）** | 背景模糊只有 0.71–0.99 px，肉眼完全看不出景深；前景缺遮擋物 | 約 **1/3 畫面** 開景深，焦點鎖在前排角色雙眼；1080p 下 `cInf`：**開場／特寫 15–16 px、近景 12–14 px、中景 10–12 px、遠景／空拍 0 px**；約 **20%–33% 鏡頭** 放近景前景遮擋物（`FOREGROUND`，但距鏡頭不可 <2m 防變色塊）。 |
| **3. 運鏡節奏（`motion.md`）** | 3 幀暴力瞬移（峰值 115–488 px/f）、靜止鏡完全凍結被 QA 判卡死 | 大跳躍用硬切；其餘用 **smootherstep 對稱緩入緩出 18–40 幀（約 23 幀、峰值 ≤25 px/f @720p）**；每顆定鏡必緩推 **0.15–0.35%/f**（爆詞 0.6%/f），嚴禁連續 ≥12 幀凍結；微傾角 **4–5°**；撞擊震動每幀反號、**7 幀內衰減**。 |
| **4. 角色比例（`characters.md`）** | 身體不到 3 個頭高、四肢粗 5 倍、頭拉成 H/W 1.17 長蛋形 | 成人身高 **3.5 頭高**（腿長 1.4 頭高）、細火柴棍四肢寬僅 **0.055 頭寬**、墨點小手；豆頭 **H/W 0.93–0.94**、眼距 0.26 頭寬、臉部亮度 ~0.93、**零腮紅零眼高光**、14 種表情；走路上下彈跳 **3–7%（約 5%）**、前傾 1–7°、每步 0.8m 踩實；眨眼每 **0.5–2.3 秒** 一次、持續 **4 幀**。 |
| **5. 光線與陰影（`lighting.md`）** | 白天陰影黑 2 倍變灰泥、黃昏陰影變死褐色（`b* +11`） | 白天陰影亮度為亮面 **0.49–0.52 倍**（略帶飽和冷藍提亮 `lift [.05,.06,.11]`）；黃昏逆光（`az 6 / el 7`）陰影強制調成**藍紫色（`#444380`、`b* -6`，絕不變咖啡色）**；天空白天 `#3e7fd2 → #b8d0ec`、黃昏 `#ffc47c → #8a6f8a`；霧氣＝地平線色（白天 25→300m）。 |
| **6. 調色與純黑（`grade.md`）** | 處處死黑（`p5 = 0.026`）、中灰偏暗（0.436）、色彩發灰（`C* p90 = 37`） | **全片零純黑**！非墨線暗部 `p5 ≈ 0.234`、白天中位亮度 `~0.57`、亮面飽和 `C* p90 ≈ 55`、`uSat 1.08`；後製順序嚴格鎖死：**`ink → lens pre → lens main → bloom (threshold 1.0, int 0.5, 6 levels) → NEUTRAL tone map → grade`（MSAA 4）**。 |
| **7. 材質與易讀性（`textures.md`＋`SKILL.md`）** | 地面過暗（`L* 50`）、線條太粗糊、秋千單繩看起來像上吊、欄杆切胸 | 亮面木板 `L* 72–80`、鐵件絕不低於 `L* 19`、磚縫細 **3–5 px @1080p**、雲朵 3 層漸層帶淡紫底；**必查易讀性紅線**：秋千必雙繩＋A 字架、道具距鏡頭 ≥2m、告示牌改 `unlit` 才不變灰、欄杆機位抬高至 2.5m 改切腿不切胸、金光輪廓只畫內邊不外擴成相框。 |

### 4.3 進階延伸分支：什麼時候改用「Blender 真 3D」？（整合來源 #52–#56）
- **3D 卡通故事短片（預設主力）**：用 **Three.js + Remotion**（本檔主流程，算圖快、2K 約 4 fps、67 秒片約 10 分鐘，完全免費本機跑完）。
- **3D 紀錄片長片（`oiVnIoRoDV0`）**：改用 **Blender + Poly Haven（CC0）真實材質 + 2D 數據圖表範本**，把 3D 場景跟 2D 圖表混剪，專門用來做 8–15 分鐘高單價長片（英文商業頻道／中文時事頻道）。
- **方塊人喜劇短片（`UGnDQQ16iyc`）**：用 **Blender + 現成標準角色模型 + 28 張貼紙式 2D 表情換臉 + 開源 Kimodo 動作模型**（輸入一句英文動作描述就讓角色跑跳揮手）。
- **寫實電影／大場面（`-NKUNYqDOvA`、`1mZ7cCHVJTk`）**：採 **總導演（規劃與看圖驗收）＋多組建置代理（各自擁有獨立資料夾＋共享 GPU 鎖 `gpu.lock`）**，流程硬鎖「**先靜格 → 再灰模白模（Clay Render）驗運鏡節奏 → 每秒 1 張最終靜格對照參考 → 最後才算全片**」，且手持武器／道具必逐幀用數值檢查手柄距離防穿幫！

---

## 五、11 階段完整製作流水線（照順序做，不准跳步）
1. **下載與 30fps 量測**：本機下載約 20 支同風格參考短片，每秒 30 張（每 2 秒一張 10×6＝60 格聯絡表）抽幀，寫出《風格手冊》與 7 份數據報告（`motion`、`depth`、`textures`、`characters`、`lighting`、`outlines`、`grade`），記數字不寫形容詞。
2. **原創選題與腳本**：找 1 個有因果的真實奇聞＋1 個日常類比，照 8 拍結構（1 句反常識鉤子 → 背景 → 3–4 階升級 → 崩壞瞬間 → 冷面「幸好／不幸」雙句 → 日常類比解說 → 後果規則 → 呼應反轉）寫完 55–70 秒腳本（英文 ~3.7 字/秒；中文 ~4 字/秒，絕不把畫面看得到的東西再唸一遍）。
3. **配音與時間軸**：錄製或生成單一穩定語氣 `voice.wav`，跑語音辨識出 `words.json` 並人工微調毫秒；**鎖死時間常數後才往下做**。
4. **分鏡時間表（`story.ts`）**：複製 `templates/bridge/` 到 `src/videos/<專案名>/`，填好 `SHOTS`、`CAMS`（緩入緩出 18–40f）、`KICKS`、`DOF`、`FOREGROUND`，確保所有視覺反應提早 0–3 幀落在關鍵字前。
5. **3D 世界建置（`lights.ts`／`shade.ts`／`build.ts`／`paint.ts`／`world.ts`）**：設好白天／黃昏雙光預設、重染 Kenney 物件（原本偏青綠必重染）、開啟視線遮擋自動剔除（防鏡頭撞進房子裡）。
6. **2D 角色卡板（`toon.ts`／`cast.ts`／`cardshade.ts`）**：在 600×1000 畫布（腳底 y=975）繪製豆頭火柴肢角色與 14 種表情，全放 `NOINK` 圖層並接收場景光影與腳底接觸陰影。
7. **後製鏈鎖死（`Bridge.tsx`／`ink.ts`／`lensblur.ts`／`grade.ts`）**：嚴守 `ink → lens pre → lens main → bloom → NEUTRAL → grade`，所有像素參數乘上 `outputHeight / 1920` 隨解析度自動縮放。
8. **合成音效與避讓混音（`audio/mix.py`）**：依事件表合成 SFX＋原創配樂，用 `words.json` 觸發音樂避讓 -3.0 dB，總輸出 48 kHz／24-bit／-15 LUFS／≤ -1.2 dBTP。
9. **廉價靜格＋並排對照品管**：先算 0.5 倍靜格（每張 3–8 秒），用 `sbs_sheet.py` 拼出「我方｜參考」並排圖，交由獨立審圖 AI 逐項打 1–10 分並列出帶幀號的修復清單，**最多跑 3–4 輪到全部達標才算全片**。
10. **2K 最終算圖與封裝**：`npx remotion render src/index.ts <Comp> out/video.mp4 --codec h264 --crf 16 --scale 1.3333`（輸出 1440×2560），再用 FFmpeg `-map 0:v:0 -map 1:a:0` 封裝音軌（因 Remotion 會寫入靜音軌）。
11. **全幀自動化驗片（`short_qa.py`）**：掃描每一幀的黑幀（<0.04）、非預期白幀（>0.93）、凍結段（連續 ≥12 幀 diff <0.02）、突跳幀（>3 倍局部中位）與響度，0 錯誤才進入標題封面與營利規則檢查（見配套倉庫 [https://github.com/songtengzheng-debug/YT-](https://github.com/songtengzheng-debug/YT-)）。

---

## 六、提示詞模板（可直接複製，英文附中文翻譯）

### 模板 A：7 大領域 30fps 數據量測報告生成器（發給免費外部 AI）

**English Prompt (Copy-Paste Ready):**
```text
Act as a Quantitative Animation Visual Analyst. Analyze the extracted 30 fps PNG reference frames in 【REF_FRAMES_DIR】 (mask out the burned-in caption band at Y=60%–74% before measuring) for topic 【TOPIC: outlines / depth / motion / characters / lighting / textures / grade】.
Hard Rules:
1) Write ONLY measured numbers, never vague adjectives ("looks nice", "vibrant").
2) Quote every pixel width at 1080x1920 equivalent (multiply 720p values by 1.5).
3) Compare Reference vs Our Current Stills in 【OURS_STILLS_DIR】 in a 3-column Gap Table: [Metric | Reference Measured | Ours Measured | Exact Code Fix].
4) Never copy characters, stories, or specific shots — derive ONLY general mathematical rules and shader/canvas parameters.
5) Output a ready-to-paste TypeScript constant patch for our target file 【TARGET_TS_FILE】.
```

**中文翻譯：**
```text
扮演量化動畫視覺分析師。分析資料夾【參考30fps幀目錄】中的 PNG 參考幀（量測前先遮罩 Y=60%–74% 字幕區），專攻領域：【主題：墨線／景深／運鏡／角色／光線／材質／調色】。
硬規則：
1) 只寫實測數字，嚴禁模糊形容詞（「很好看」「很鮮豔」）。
2) 所有像素寬度統一換算為 1080×1920 等效像素（720p 數值乘 1.5）。
3) 輸出三欄落差表對比參考與我方現有靜格【我方靜格目錄】：〔指標｜參考實測｜我方實測｜精確程式碼修法〕。
4) 嚴禁抄襲角色、故事或分鏡，只萃取通用數學規則與著色器／畫布參數。
5) 直接產出可貼入目標檔【目標TS檔】的 TypeScript 常數修補碼。
```

### 模板 B：並排對照圖（SBS）殘酷驗收與帶幀號修復單生成器

**English Prompt (Copy-Paste Ready):**
```text
Act as a Ruthless 50M-Subscriber Animation Look-Match Verifier. Inspect this side-by-side sheet (Left = Our Render, Right = Reference Style Study).
Score 8 areas strictly out of 10: [Colour Day, Colour Golden, Lighting, Ink Outlines, Textures, Characters, Depth/DOF, Composition].
Then output a numbered Fix List (max 8 surgical fixes, <=200 words total). Each fix MUST state:
- Exact Frame Number
- Exact Measured Defect (e.g., "f420: golden shadow is brown instead of violet #444380", "f180: prop <2m to lens clipping left edge")
- Exact File Owner to patch (cam / world / mat / char / post).
Check all Readability Traps: no single-rope swing, no chest-height rail cutting torsos, no pure black areas, no frozen holds >=12f, no world ink bleeding onto 2D character cards.
```

**中文翻譯：**
```text
扮演五千萬訂閱級殘酷動畫品管驗收官。審查這張並排對照圖（左＝我方算圖，右＝風格參考研究圖）。
對 8 大項目嚴格打 1–10 分：〔白天色彩、黃昏色彩、光線、黑墨線、材質、角色、景深、構圖〕。
接著輸出編號修復清單（最多 8 條精準微創修法、總字數 ≤200 字），每條必含：
- 精確幀號
- 實測缺陷（例如「f420：黃昏陰影偏褐非藍紫 #444380」「f180：道具距鏡頭 <2m 切邊變色塊」）
- 負責修改的沙盒檔案擁有者（cam／world／mat／char／post）。
逐一排查易讀性陷阱：禁單繩秋千、禁欄杆切胸、禁純黑死暗、禁連續 ≥12 幀凍結、禁 3D 墨線汙染 2D 角色卡。
```

## 七、完整填好範例（原創案例：《為了一首歌垮掉的鐵橋》67 秒 2K 豎屏短片）
- **原創題材**：1831 年英國布勞頓吊橋（Broughton Suspension Bridge）被 74 名齊步走士兵震垮的真實歷史＋用「推小孩盪鞦韆」類比共振原理。
- **時間軸鎖定**：67.500 秒、30 fps（共 2,025 幀）、語速 3.7 字/秒、`words.json` 毫秒手校完成。
- **視覺參數鎖定**：1080×1920 設計畫布、最終 `--scale 1.3333` 輸出 1440×2560（2K）；白天 `az 75 / el 48`、黃昏 `az 6 / el 7` 藍紫影 `#444380`；墨線獨立第一道 Pass（`#030303`、5.1→3.3 px）；角色 3.5 頭高、豆頭 H/W 0.94、深梅紫 `#241726` 外線放 `NOINK` 圖層；景深特寫 `cInf 15–16 px`、遠景 `0 px`；關膠片顆粒。
- **4 輪並排品管分數進化**：從第 1 輪 `5/3/4/5/4/7/4/6` → 經 5 沙盒分檔精修至第 4 輪 `7/6/6/6/6/7/7/7`，並修正「單繩秋千像上吊」「浮帽離鏡頭 <2m」「欄杆切胸」「告示牌背光變灰」4 個致命易讀性陷阱。
- **音訊與最終 QA**：`mix.py` 輸出 48 kHz 24-bit `mix.wav`（-15.0 LUFS、真峰值 -1.2 dBTP、人聲不變、音樂 +3 dB 基準且隨 `words.json` 避讓 -3.0 dB）；`short_qa.py` 驗收 2,025 幀＝**0 黑幀、0 意外白幀、0 凍結段、0 突跳幀**，檔案大小 ~250 MB。

## 八、輸出（這一步交出什麼）
1. `out/<專案名>/final_2k.mp4`（1440×2560、30 fps、H.264 CRF 16、已封裝 -15 LUFS 混音音軌）。
2. `out/<專案名>/qa/report.md` 與每 2 秒 60 格聯絡表（`short_qa.py` 全綠燈報告）。
3. `out/<專案名>/sbs_final.jpg`（最終並排對照驗收圖）與 `audio/cues.md`（完整音效與分軌清單）。

## 九、檢查清單（逐項打勾，缺一不可）
- [ ] 已確認 100% 原創故事、原創角色與自有配音，未公開或複製任何參考頻道內容。
- [ ] 已設定 `REMOTION_TMP` 至大容量硬碟，避免系統碟爆滿。
- [ ] 3D 墨線為獨立第一道 Pass（在景深模糊前），且 2D 角色全置於 `NOINK` 圖層。
- [ ] 角色頭型 H/W 0.93–0.94、身高 3.5 頭高、細棍四肢 0.055 頭寬、無腮紅無眼高光。
- [ ] 鏡頭無 3 幀瞬移、每顆定鏡皆緩推 0.15–0.35%/f、撞擊震動 7 幀內反號衰減。
- [ ] 全片無死黑（非墨線 `p5 ≥ 0.20`）、黃昏陰影為藍紫色而非褐色、膠片顆粒已關閉。
- [ ] 已排查所有易讀性陷阱（雙繩秋千、道具距鏡 ≥2m、告示牌 unlit、欄杆不切胸、旗幟符合年代）。
- [ ] 聲音已用 `-map 0:v:0 -map 1:a:0` 正確封裝，響度 -14 至 -15 LUFS、真峰值 ≤ -1.2 dBTP。
- [ ] `short_qa.py` 掃描 0 黑幀、0 意外白幀、0 凍結段（≥12f）、0 突跳幀。
- [ ] 若為 3 人以上公司商用，已至 `remotion.dev/license` 確認授權。

## 十、不合格怎麼辦（只重做哪裡，不准整支重算）
- **沒黑墨線或景深糊不到**：只動 `post` 沙盒（`Bridge.tsx`、`ink.ts`、`lensblur.ts`），先出 3 張 0.5 倍靜格確認再合併。
- **黃昏發褐或畫面偏暗死黑**：只動 `world` 沙盒（`lights.ts`、`shade.ts`、`grade.ts`），把陰影色相拉回藍紫 `#444380` 並抬升非墨線暗部至 `p5 ~0.23`。
- **鏡頭太衝或靜止段被 QA 抓凍結**：只動 `cam` 沙盒（`story.ts`），把移動改 18–40 幀 smootherstep、定鏡補 0.2%/f 緩推。
- **單一道具穿幫或切邊變色塊**：只動 `mat` 沙盒（`build.ts`）把該物件移離鏡頭 ≥2m 或開啟視線剔除，僅重算受影響那顆鏡頭再無縫拼接。

## 十一、下一步去哪個檔案
- 成片 2K 過關 → 送配套倉庫 [https://github.com/songtengzheng-debug/YT-](https://github.com/songtengzheng-debug/YT-) 製作零文字高點擊封面與輪換標題 → 過原創與廣告友善審計 → T-1 提前 24 小時排程上架（中文頻道燒繁中、英文頻道燒英文，其餘 24 國走 Studio CC 與多音軌）。

---

# 附錄：50 個專業級「程式寫動畫」提示詞庫（Three.js＋Remotion 主力＋Blender 進階）

> **分類結構**：
> - **#01–#10：30fps 參考片量化拆解與風格手冊提取**
> - **#11–#18：原創腳本、精準時間軸與 `story.ts` 運鏡路徑**
> - **#19–#25：Three.js 3D 世界、手繪材質與建築視線防撞**
> - **#26–#33：2D-in-3D 豆頭角色、表情庫、走路與卡板受光**
> - **#34–#41：獨立黑墨線、景深模糊、光影紫影與調色後製鏈**
> - **#42–#46：多代理分檔沙盒、並排品管、易讀性避雷與合成混音**
> - **#47–#50：Blender 真 3D 紀錄片／方塊人／Kimodo／寫實電影進階擴充**

---

### #01 參考短片 30fps 批次下載與 60 格聯絡表提取
- **適用情境**：剛選定想學的程式動畫視覺風格，要把約 20 支參考短片下載到本機並轉成每秒 30 張的量測母材。
- **英文提示詞（可直接複製）**：
```text
Write a Python 3 + ffmpeg preprocessing script for local private style study (NEVER publish or upload reference files). Given a list of 【N_VIDEOS】 reference short URLs in 【URLS_FILE】, download 720p 30fps MP4s via yt-dlp into references/vids/, extract lossless PNG frames at exact 30 fps (every 33.33 ms), and assemble 2-second contact sheets (10 columns x 6 rows = 60 frames per sheet, labeled with exact frame numbers) into references/sheets/. Mask out the burned-in caption band at Y=60%–74% in all downstream measurement scripts.
```
- **中文翻譯**：
```text
撰寫 Python 3＋FFmpeg 本機私下風格研究前處理腳本（嚴禁公開或上傳參考檔）。讀取【網址清單檔】中的【影片數量】支參考短片，用 yt-dlp 下載 720p 30fps MP4 至 references/vids/，以精確每秒 30 張（每 33.33ms）抽出無損 PNG，並拼成每 2 秒一張的 10×6＝60 格聯絡表（標註幀號）存進 references/sheets/。下游量測腳本一律先遮罩 Y=60%–74% 內建字幕區。
```
- **為什麼專業**：照 Mr omi 實戰標準，先做無損 30fps 抽幀＋60 格聯絡表並遮罩字幕區，後續所有數據量測才不會被字幕黑邊誤導。
- **填空位置**：`【N_VIDEOS】`、`【URLS_FILE】`。
- **不合格寫法舉例**：`看一眼 YouTube 影片憑感覺記下它的畫風`（無法量出 3px 墨線、0.93 頭比例或 23 幀緩推）。
- **正確寫法對照**：本機無損 30fps 抽幀＋60 格標幀聯絡表＋強制遮罩 Y=60%–74% 字幕帶。

### #02 風格手冊（STYLE_BIBLE）全量化提取提示詞
- **適用情境**：剛跑完 20 支參考短片的 30fps 抽幀，要總結出一份全專案共用的《風格手冊》。
- **英文提示詞（可直接複製）**：
```text
Analyze 【STUDY_DATA_DIR】 (20 reference shorts, transcripts, and 30fps contact sheets) to write references/STYLE_BIBLE.md. Measure and report ONLY hard numbers: (1) Format (resolution, fps, duration range/median, voice entry frame 1–4), (2) Narration cadence (words/sec range & median, total pause >0.25s per video), (3) Loudness (integrated LUFS, LRA LU, music-to-voice dB delta), (4) Script 8-beat structure & median sentence length, (5) Color luminance stats (mean, std, p2, p98, saturation range). Strictly forbid copying any reference story, character, or channel name.
```
- **中文翻譯**：
```text
分析【研究資料目錄】（20 支參考短片、逐字稿與 30fps 聯絡表），撰寫 references/STYLE_BIBLE.md。僅記錄實測數字：(1) 規格（解析度、fps、時長中位數、人聲首幀）、(2) 語速（字/秒範圍與中位數、全片 >0.25 秒停頓總長）、(3) 響度（LUFS、LRA、音樂人聲 dB 差）、(4) 8 拍劇本結構與句長中位數、(5) 亮度與飽和統計（mean/std/p2/p98）。嚴禁複製參考故事、角色或頻道名。
```
- **為什麼專業**：把「看起來很順」拆解成「語速 3.7 字/秒、首幀 1–4 開口、句長 13.5 字、全片停頓 <1 秒」的精確工程規範。
- **填空位置**：`【STUDY_DATA_DIR】`。
- **不合格寫法舉例**：`幫我整理這個頻道的特色：節奏很快、顏色很漂亮`（零數字，工程師與 AI 根本沒法寫進程式）。
- **正確寫法對照**：逐項鎖死語速、幀號、LUFS、LRA、p2/p98 亮度與 8 拍結構。

### #03 3D 墨線寬度垂直掃描量測腳本生成器（對齊 `outlines.md`）
- **適用情境**：量測參考片裡 3D 建築與物件的黑墨線到底多粗、覆蓋多少比例的幾何邊。
- **英文提示詞（可直接複製）**：
```text
Write a Python PIL/NumPy edge-line measurement script for 【REF_PNG_DIR】. Sample perpendicular luma profiles (averaged over 5 px across the edge, 0.25 px steps) across 【N_EDGES】 geometry edges (silhouettes, depth jumps, convex creases, floor contacts). Classify an edge as "inked" if the luma dip is >=35% darker than the lighter side with FWHM <=5 px at 720p, compute equivalent full-ink width EW, and convert all pixel widths to 1080x1920 (x1.5). Compare against our stills in 【OURS_DIR】 and output references/reports/outlines.md.
```
- **中文翻譯**：
```text
為【參考PNG目錄】撰寫 Python PIL/NumPy 邊緣墨線量測腳本。針對【邊數】條幾何邊（輪廓、深度跳變、凸折線、著地接觸）做垂直亮度剖面掃描（跨邊 5px 平均、步進 0.25px）。凡亮度低谷比亮側暗 ≥35% 且 720p 下半高寬 ≤5px 即判為「有墨線」，計算等效線寬 EW 並乘 1.5 換算至 1080×1920，對比我方靜格【我方靜格目錄】輸出 references/reports/outlines.md。
```
- **為什麼專業**：就是靠這個腳本，Mr omi 才抓出「參考片 74%（36/49）邊有 ~3px 黑線，而我方 0/20 全被景深抹掉」的致命 bug。
- **填空位置**：`【REF_PNG_DIR】`、`【N_EDGES】`、`【OURS_DIR】`。
- **不合格寫法舉例**：`看圖猜一下黑線大概 2 像素還是 5 像素`（肉眼受抗鋸齒與縮圖欺騙，必估錯）。
- **正確寫法對照**：垂直亮度剖面 0.25px 步進掃描＋35% 暗度門檻＋換算 1080p 等效像素。

### #04 景深模糊半徑與空氣透視量測提示詞（對齊 `depth.md`）
- **適用情境**：精準量出參考片特寫、中景、遠景各自開了多少像素的景深模糊，以及遠景霧氣提亮百分比。
- **英文提示詞（可直接複製）**：
```text
Measure depth-of-field blur and aerial perspective across 【REF_FRAMES】 (every 2 s, captions masked). For each shot type (CU, MS, FS, WS), compute background Gaussian sigma720 in 720p px, foreground object blur sigma720, and convert to 1080x1920 blur-disc radius using R(px@1080p) ≈ 3 * sigma720. Also measure aerial perspective shift (how much closer skyline darks sit to horizon color vs foreground). Output a ready-to-use TypeScript `dofAt` lookup table for 【PROJECT_NAME】.
```
- **中文翻譯**：
```text
量測【參考幀目錄】（每 2 秒抽幀、遮罩字幕）的景深模糊與空氣透視。依景別（特寫 CU、中景 MS、全景 FS、遠景 WS）計算背景高斯 sigma720 與前景遮擋物模糊度，以公式 `R(px@1080p) ≈ 3 × sigma720` 換算為 1080p 彌散圓半徑，並量測遠景暗部向地平線色提亮的百分比。直接輸出【專案名】可用的 TypeScript `dofAt` 對照表。
```
- **為什麼專業**：直接給出實測換算公式 `R@1080p ≈ 3 × sigma720`，精準落地「特寫 15–16px、中景 10–12px、遠景 0px、1/3 鏡頭開景深」。
- **填空位置**：`【REF_FRAMES】`、`【PROJECT_NAME】`。
- **不合格寫法舉例**：`背景加一點模糊就好，不要太糊`（常因 bokehScale 預設太小導致肉眼完全看不出景深）。
- **正確寫法對照**：按景別量測 sigma720 並換算 1080p `cInf` 像素值寫入 `dofAt` 表。

### #05 鏡頭運動曲線 30fps 光流精測量測提示詞（對齊 `motion.md`）
- **適用情境**：破解「肉眼以為鏡頭靜止」的錯覺，精準量出參考片鏡頭的緩入緩出幀數、峰值速度與定鏡緩推速率。
- **英文提示詞（可直接複製）**：
```text
Measure true per-frame camera motion across 30fps reference clips in 【REF_VIDS_DIR】 (exclude Y=60%–74% caption band; do NOT rely on coarse integer phase correlation which misses slow drifts <4 px/f). Fit per-frame similarity transforms (tx, ty, scale, rotation) to report: (1) % of frames with active motion, (2) median quiet push-in rate (%/frame), (3) camera glide duration in frames and peak px/f at 720p, (4) roll angle range in degrees, (5) impact shake duration and sign-flip decay pattern. Output references/reports/motion.md.
```
- **中文翻譯**：
```text
對【參考影片目錄】的 30fps 影片執行精準逐幀運鏡量測（排除 Y=60%–74% 字幕帶；禁止用會漏掉 <4px/f 慢移的粗糙整數相位相關）。擬合逐幀相似變換（平移、縮放、旋轉），輸出：(1) 動態幀佔比 %、(2) 定鏡緩推中位數（%/幀）、(3) 運鏡滑動總幀數與 720p 峰值 px/f、(4) 傾斜角範圍（度）、(5) 撞擊震動幀數與逐幀反號衰減規律。
```
- **為什麼專業**：直接避免初版粗測的「80% 靜止」大錯，精準鎖定「65% 在動、定鏡緩推 0.15–0.35%/f、滑動 ~23 幀、峰值 14–16 px/f」。
- **填空位置**：`【REF_VIDS_DIR】`。
- **不合格寫法舉例**：`用普通切鏡偵測工具抓一下哪裡有換鏡頭`（完全抓不到 0.14%/f 的微推進）。
- **正確寫法對照**：逐幀相似變換擬合，同時量出平移、縮放緩推、傾角與反號衝擊衰減。

### #06 角色頭身比例與不對稱度實測提示詞（對齊 `characters.md`）
- **適用情境**：在畫 2D 角色進 3D 世界前，實測參考片角色的真實頭高寬比、身高頭數、四肢粗細與描邊變化。
- **英文提示詞（可直接複製）**：
```text
Measure 【SAMPLE_COUNT】 character instances from 【REF_CROPS_DIR】 to derive general proportional rules (NEVER copy any specific character design). Compute medians for: head Height/Width ratio, left/right contour asymmetry %, total adult height in head-heights (HH), leg length in HH, stick-limb width as fraction of head width, eye spacing as fraction of head width, face brightness (0–1), outline color Hex and bottom-to-top outline thickness ratio, plus walk bob % and blink interval/duration. Output references/reports/characters.md.
```
- **中文翻譯**：
```text
從【參考裁圖目錄】量測【樣本數】個角色實例以萃取通用比例規則（絕不抄襲特定角色）。計算中位數：頭高寬比 H/W、左右不對稱 %、成人總身高（頭高數 HH）、腿長（HH）、細棍四肢佔頭寬比例、眼距佔頭寬比例、臉部亮度（0–1）、外框線 Hex 與底／頂線寬倍數、走路彈跳 % 及眨眼間隔與幀數。
```
- **為什麼專業**：推翻肉眼「蛋形長頭」誤判，精準得出「頭 H/W 0.93、3.5 頭高、四肢 0.055 頭寬、深梅紫底粗 3 倍、無腮紅無眼高光」的黃金比例。
- **填空位置**：`【SAMPLE_COUNT】`、`【REF_CROPS_DIR】`。
- **不合格寫法舉例**：`畫可愛圓頭火柴人，身體隨便配`（常畫成不到 3 頭高、四肢粗 5 倍的廉價火柴人）。
- **正確寫法對照**：全數以頭寬／頭高為基準單位寫死比例常數。

### #07 白天與黃昏陰影色彩比率量測提示詞（對齊 `lighting.md`）
- **適用情境**：解決 3D 場景「白天陰影死灰、黃昏陰影發褐變髒」的最大廉價病根。
- **英文提示詞（可直接複製）**：
```text
Measure lit-vs-shadow color ratios across 【N_FRAMES】 day and golden-hour reference frames in 【REF_DIR】 (captions masked). For paired patches on the SAME material surface, compute shade/lit ratios for Y (luminance) and per-channel R, G, B, plus CIELAB b* shift in golden-hour shadows (verify violet-blue negative b* vs muddy brown positive b*). Extract sky top-to-horizon Hex gradients and sun azimuth/elevation relative to camera. Output references/reports/lighting.md.
```
- **中文翻譯**：
```text
量測【參考目錄】中【幀數】張白天與黃昏參考幀（遮罩字幕）的亮暗面色彩比。在同一材質表面成對取樣，計算陰影／亮面的 Y 亮度比與 R/G/B 各通道比，以及黃昏陰影的 CIELAB `b*` 偏移（驗證藍紫負 `b*` 而非泥褐正 `b*`）。提取天空頂部至地平線 Hex 漸層與太陽相對鏡頭的方位角／仰角。
```
- **為什麼專業**：直接揭露「黃昏藍紫影（`B 通道比 1.35–3.04、b* -6`）靠純物理加光做不出來，必須用風格化陰影色 `#444380`」的關鍵真相。
- **填空位置**：`【N_FRAMES】`、`【REF_DIR】`。
- **不合格寫法舉例**：`黃昏就放一盞橘色太陽燈就好`（結果地面陰影全變死咖啡色 `b* +11`）。
- **正確寫法對照**：量出亮暗面 R/G/B 比與 `b*` 值，直接鎖定風格化藍紫陰影色。

### #08 表面材質亮度 L* 與彩度 C* 量測提示詞（對齊 `textures.md`）
- **適用情境**：校正 Three.js 地板、磚牆、鐵件、水面與雲朵的手繪材質，根治「發黑發灰、線條太粗太糊」。
- **英文提示詞（可直接複製）**：
```text
Measure surface albedo patches across 【REF_CROPS】 in CIELAB (L* lightness, C* chroma) and painted seam line widths at 1080x1920. Check 5 targets: (1) sunlit wood/ground L* range (e.g. 72–80), (2) darkest iron/shadow floor L* (never <19), (3) sky C* chroma (40–89), (4) painted mortar/plank seam width (3–5 px @1080p) and edge sharpness, (5) cloud tonal layers (3 tones with lavender underside). Output references/reports/textures.md with a Canvas2D `paint.ts` recipe.
```
- **中文翻譯**：
```text
以 CIELAB（L* 亮度、C* 彩度）量測【參考裁圖】的表面材質與 1080p 磚縫／木縫線寬。核對 5 大指標：(1) 向陽木板／地面 L* 範圍（72–80）、(2) 最暗鐵件底線 L*（絕不 <19）、(3) 天空彩度 C*（40–89）、(4) 手繪縫線寬度（3–5px @1080p）與邊緣銳利度、(5) 雲朵三層漸層帶淡紫底。輸出 references/reports/textures.md 與 `paint.ts` 畫法。
```
- **為什麼專業**：直接把第一版「木板 L* 50 太暗、鐵件 L* 3 死黑、天空 C* 22 發灰」精準拉到院線卡通水準。
- **填空位置**：`【REF_CROPS】`。
- **不合格寫法舉例**：`木板貼圖畫深棕色、鐵橋畫純黑色`（算圖出來直接變成一團黑炭）。
- **正確寫法對照**：鎖死 L* 72–80 亮木、L* ≥19 暗鐵、3–5px 銳利暗縫。

### #09 全片調色色階與「零純黑」量測提示詞（對齊 `grade.md`）
- **適用情境**：建立全片統一調色目標，確保畫面的中灰亮度、高光滾落、暗部抬升與四角暗角完全達標。
- **英文提示詞（可直接複製）**：
```text
Sample every 15th frame across 【REF_VIDS】 (captions masked) to compute tone-curve targets: median luma Y', p99 near-white peak, non-ink p5 black floor (verify NO crushed pure blacks — e.g. p5 ≈ 0.234, warm-lifted black point ~(35,19,20)), lit chroma C* p50 & p90, and corner-to-center vignette ratio (~0.86). Contrast against our current stills and output exact GLSL uniforms for `grade.ts`.
```
- **中文翻譯**：
```text
對【參考影片】每 15 幀取樣（遮罩字幕）計算調色色階目標：中位亮度 Y'、p99 近白峰值、非墨線 p5 暗部底線（驗證零死黑——如 p5 ≈ 0.234、暖提黑點約 (35,19,20)）、亮面彩度 C* p50/p90 與四角暗角比（~0.86）。對比我方靜格後輸出 `grade.ts` 精確 GLSL 參數。
```
- **為什麼專業**：揭開「為什麼別人的卡通這麼通透、我們的又暗又髒」的終極答案——人家全片零純黑（p5 = 0.234），我們死黑成片（p5 = 0.026）。
- **填空位置**：`【REF_VIDS】`。
- **不合格寫法舉例**：`最後加個高對比濾鏡讓顏色鮮豔一點`（一加高對比暗部直接死黑、亮部爆白）。
- **正確寫法對照**：鎖死非墨線 p5 ≈ 0.234、中位 Y' ≈ 0.571、C* p90 ≈ 55 與 0.86 柔暗角。

### #10 跨來源衝突排查與免費工具清單核對
- **適用情境**：開始寫第一行程式前，先核對本專案使用的 3D 物件、引擎授權與免費替代方案，確保 $0 成本且零侵權。
- **英文提示詞（可直接複製）**：
```text
Audit the planned code-animation project 【PROJECT_NAME】 for 100% free-tier & copyright compliance:
1) Verify Remotion license eligibility (free for individuals and companies <=3 people; flag check at remotion.dev/license).
2) List every 3D kit/texture/audio asset with exact license (Kenney CC0 / Poly Haven CC0 / Sketchfab CC BY 4.0 attribution line).
3) Confirm ZERO paid cloud GPU rentals, ZERO paid Skool dependencies, and ZERO copied reference shots/characters.
4) Verify `REMOTION_TMP` is mapped to a large drive path using forward slashes only.
Output a clean pre-flight checklist and `notes/credits.md`.
```
- **中文翻譯**：
```text
審計程式動畫專案【專案名】的 $0 免費與版權合規：
1) 核對 Remotion 授權資格（個人及 3 人以下公司免費；提醒查 remotion.dev/license）。
2) 列出每項 3D 模型／材質／音效之精確授權（Kenney CC0／Poly Haven CC0／Sketchfab CC BY 4.0 標註行）。
3) 確認零付費雲端 GPU、零付費社群依賴、零抄襲參考鏡頭與角色。
4) 確認 `REMOTION_TMP` 已指向大容量硬碟且路徑全用正斜線。
輸出起飛前檢查單與 `notes/credits.md`。
```
- **為什麼專業**：開工前就把 Remotion 授權邊界、CC BY 歸屬與硬碟防爆設定一次鎖死，避免算圖算到一半硬碟 ENOSPC 或事後吃版權聲明。
- **填空位置**：`【PROJECT_NAME】`。
- **不合格寫法舉例**：`直接開寫程式，網路隨便抓免費模型來用`（硬碟爆掉＋忘記標 CC BY 4.0 出處）。
- **正確寫法對照**：事前核對授權、建 `credits.md`、鎖定 `REMOTION_TMP` 路徑。

### #11 60 秒病毒式 8 拍原創故事腳本生成器（3D 卡通短片專用）
- **適用情境**：把一個查證過的真實奇聞／歷史／科學故事，寫成完全對齊 3.7 字/秒節奏與 8 拍結構的原創短片腳本。
- **英文提示詞（可直接複製）**：
```text
Write an original 55–70 second animated short script (target 3.7 words/sec English or 4.0 chars/sec Traditional Chinese; median sentence ~13.5 words) about verified true story 【TRUE_STORY_AND_SOURCES】 with everyday physical analogy 【ANALOGY】.
Follow the proven 8-beat structure strictly:
1) Hook (10–16 words, paradox stated as fact, ZERO intro/greeting, starts at frame 1–4)
2) Setting (year, place, concrete numbers, present tense)
3) Escalation (3–4 visual beats, each bigger, with short in-character lines & 1–2 fact-based exaggeration jokes)
4) Snap / Breaking Point
5) Deadpan double line ("Luckily... / Unluckily...")
6) Pivot ("You see,") + everyday physical analogy explanation
7) Consequence (the real rule/change it created)
8) Ironic callback twist (ends on the exact last word, ZERO outro/CTA).
Hard Rule: NEVER narrate what the viewer already sees on screen; list verified sources at top of SCRIPT.md.
```
- **中文翻譯**：
```text
為已查證真實故事【真實故事與來源】與日常物理類比【日常類比】撰寫 55–70 秒原創動畫短片腳本（英文 ~3.7 字/秒或繁中 ~4.0 字/秒，句長中位 ~13.5 字）。
嚴守 8 拍結構：
1) 反常識鉤子（10–16 字直接講悖論，零開場寒暄，第 1–4 幀開口）
2) 背景設定（年份、地點、具體數字、現在式）
3) 3–4 階視覺升級（每階更大，含短角色台詞與 1–2 個基於事實的誇張笑點）
4) 崩壞瞬間
5) 冷面雙句（「幸好……／不幸的是……」）
6) 轉折詞（「你看，」）＋日常類比解說原理
7) 後果（催生的新規則）
8) 諷刺呼應反轉（最後一字即結束，零片尾 CTA）。
鐵律：絕不唸出畫面已經看得到的動作；SCRIPT.md 頂部列出查證出處。
```
- **為什麼專業**：直接套用 20/20 爆款實測驗證的 8 拍語速公式，兼顧 100% 事實原創與極高完播率。
- **填空位置**：`【TRUE_STORY_AND_SOURCES】`、`【ANALOGY】`。
- **不合格寫法舉例**：`大家好歡迎回到本頻道，今天我們要介紹一座 1831 年倒塌的橋……`（前 5 秒直接掉 50% 觀眾）。
- **正確寫法對照**：第 1 幀直拋悖論鉤子＋8 拍推進＋日常類比＋最後一字乾脆收尾。

### #12 配音 `words.json` 逐字時間軸與「提前 0–3 幀」節拍表
- **適用情境**：拿到 `voice.wav` 後，轉出精確毫秒級 `words.json`，並把每個視覺笑點與角色表情提前 0–3 幀對齊。
- **英文提示詞（可直接複製）**：
```text
Given word-level timestamps in 【WORDS_JSON】 (30 fps, total duration 【DURATION_S】s), generate a frame-accurate beat sheet for `story.ts`.
Hard Rules:
1) Map every punch word, joke reveal, and mood shift to an exact 30fps frame number `f`.
2) Schedule EVERY visual reaction (expression swap, prop pop, camera kick, flash cut) 0 to 3 frames BEFORE its trigger word lands (0–100 ms lead).
3) Verify voice starts at frame 1–4 and total silent gaps >0.25s stay under 1.0 s across the entire short.
4) Lock all time constants so downstream `audio/mix.py` never drifts out of sync.
```
- **中文翻譯**：
```text
依據【words.json時間軸】（30 fps、總長【秒數】秒），產出 `story.ts` 逐幀節拍表。
硬規則：
1) 將每個重擊字、笑點揭露與情緒轉折對應至精確 30fps 幀號 `f`。
2) 所有視覺反應（換表情、道具跳出、鏡頭震動、白閃切）皆提早 **0–3 幀（0–100ms）** 落在觸發字之前。
3) 核對人聲於第 1–4 幀開口、全片 >0.25 秒空白總長 <1.0 秒。
4) 鎖死全部時間常數，確保下游 `audio/mix.py` 絕不跑拍。
```
- **為什麼專業**：大腦處理視覺比聽覺略慢幾十毫秒，畫面提早 0–3 幀命中關鍵字會讓觀眾覺得剪輯「爽到起雞皮疙瘩」。
- **填空位置**：`【WORDS_JSON】`、`【DURATION_S】`。
- **不合格寫法舉例**：`自己大概估一下第 5 秒換鏡頭、第 10 秒換表情`（跟配音永遠差半拍）。
- **正確寫法對照**：全部鎖死在 `words.json` 精確幀號且視覺提早 0–3 幀。

### #13 `story.ts` 完整分鏡與攝影機總表生成器
- **適用情境**：在 `src/videos/<專案名>/story.ts` 一次寫好全片鏡頭、光線模式、轉場、景深與前景物件合約。
- **英文提示詞（可直接複製）**：
```text
Generate `story.ts` for our 30fps Three.js+Remotion short 【PROJECT_NAME】 based on beat sheet 【BEAT_SHEET】. Export clean typed contracts shared across all 5 sandboxes:
- `SHOTS`: { id, a, b, light: "day" | "golden", crowdMode, tau }
- `XFADE`: 6–8 frame crossfades ONLY at place/time changes
- `FLASH_AT`: 4-frame white flash right after the hook
- `CAMS`: per-shot camera keys `{ f, dur, cut?, s: f => ({ pos, look, fov, roll }) }`
- `KICKS`: impact flip-shakes decaying over 7 frames
- `dofAt(f)`: cInf blur radius per beat (15–16 CU, 10–12 MS, 0 WS)
- `FOREGROUND`: framing props present in ~1/3 of shots (strictly >=2.0 m from lens).
```
- **中文翻譯**：
```text
依據節拍表【節拍表】為 30fps Three.js＋Remotion 短片【專案名】產出 `story.ts`，匯出供 5 個沙盒共用的強型別合約：
- `SHOTS`（鏡頭起訖幀、白天／黃昏光線、群眾模式、故事時間 tau）
- `XFADE`（僅在時空轉換處用 6–8 幀淡入淡出）
- `FLASH_AT`（鉤子後 4 幀白閃）
- `CAMS`（每鏡攝影機關鍵幀：位置、視點、FOV、傾角）
- `KICKS`（7 幀反號衰減撞擊震動）
- `dofAt(f)`（逐拍景深表：特寫 15–16、中景 10–12、遠景 0）
- `FOREGROUND`（約 1/3 鏡頭配置前景框景道具，嚴禁距鏡頭 <2.0m）。
```
- **為什麼專業**：把全片導演決策集中在單一強型別合約 `story.ts`，讓 5 個平行 AI 代理改各自檔案絕不互相打架。
- **填空位置**：`【PROJECT_NAME】`、`【BEAT_SHEET】`。
- **不合格寫法舉例**：`把鏡頭座標、景深和燈光全部硬寫死在主元件 TSX 裡`（一改鏡頭全檔崩壞、無法分工）。
- **正確寫法對照**：全部抽取成 `story.ts` 匯出常數合約。

### #14 Smootherstep 18–40 幀對稱滑順運鏡路徑生成器
- **適用情境**：修復初版「3 幀暴力瞬移（峰值 115–488 px/f）」的暈眩感，改成院線卡通滑順運鏡。
- **英文提示詞（可直接複製）**：
```text
Refactor camera transitions in `story.ts` for shot(s) 【SHOT_IDS】. Replace any snappy 3-frame jump (>30 px/f at 720p) with either:
(A) a clean 1-frame hard cut for big spatial jumps, OR
(B) a symmetric smootherstep ease-in-out glide lasting 18–40 frames (median ~23 frames: ~10 f ease-in, ~10 f ease-out) keeping peak screen motion <=25 px/f at 720p (median 14–16 px/f).
Add subtle dramatic Dutch rolls of 4.0–4.6 degrees ONLY on escalation/tilt beats. Return exact TypeScript keyframe code.
```
- **中文翻譯**：
```text
重構 `story.ts` 中鏡頭【鏡頭編號】的運鏡轉場。將任何 3 幀暴力瞬移（720p 下 >30 px/f）替換為：
(A) 大空間跳躍改用俐落 1 幀硬切，或
(B) 持續 **18–40 幀（中位 ~23 幀：約 10 幀緩入＋10 幀緩出）** 的對稱 smootherstep 滑順運鏡，峰值速度嚴壓 ≤25 px/f @720p（中位 14–16 px/f）。
僅在升級／傾斜節拍加 4.0–4.6° 輕微荷蘭傾角。回傳可直接貼上的 TypeScript 關鍵幀程式碼。
```
- **為什麼專業**：直接把 `motion.md` 實測的 23 幀對稱曲線寫進程式碼，徹底根除程式動畫最常見的「機械彈跳頭暈感」。
- **填空位置**：`【SHOT_IDS】`。
- **不合格寫法舉例**：`用線性 lerp 在 5 幀內把鏡頭從左甩到右`（瞬間 300 px/f 觀眾直接頭暈滑走）。
- **正確寫法對照**：大跳用硬切、其餘用 18–40 幀 smootherstep 峰值 ≤25 px/f。

### #15 定鏡「永不凍結」微緩推防 QA 抓包提示詞
- **適用情境**：解決 `short_qa.py` 抓出「連續 ≥12 幀像素差 <0.02（凍結幀）」與畫面呆板的問題。
- **英文提示詞（可直接複製）**：
```text
Audit every hold span in `story.ts` 【STORY_TS_EXCERPT】. Ensure ZERO static holds lasting >=4 frames exist anywhere in the short:
- Standard dialogue/explanation holds: add a steady creeping push-in of 0.15%–0.35% per frame (median 0.14–0.22%/f) via subtle dolly or FOV zoom.
- Punch-word / reveal holds: accelerate creep to 0.60%/f.
- Strictly ZERO fake handheld wobble/float.
Output the patched `camAt(f)` function.
```
- **中文翻譯**：
```text
審計 `story.ts`【節錄程式碼】中的所有定鏡段落，確保全片零連續 ≥4 幀完全靜止畫面：
- 一般對白／解說定鏡：加入每幀 **0.15%–0.35%**（中位 0.14–0.22%/f）的穩定緩推（微推軌或 FOV 微縮）。
- 重擊字／爆點定鏡：緩推加速至 **0.60%/f**。
- 嚴禁假手持晃動（Zero handheld float）。
輸出修補後的 `camAt(f)` 函式。
```
- **為什麼專業**：既通過 `short_qa.py` 零凍結幀檢核，又讓畫面像頂級動畫師掌鏡一樣充滿生命呼吸感。
- **填空位置**：`【STORY_TS_EXCERPT】`。
- **不合格寫法舉例**：`角色講話時鏡頭完全固定不動 3 秒`（直接觸發凍結幀警報且留存下降）。
- **正確寫法對照**：一般定鏡 0.15–0.35%/f 緩推、重擊字 0.6%/f、零假手晃。

### #16 7 幀反號衰減撞擊震動（Impact Kicks）生成器
- **適用情境**：橋斷、落水、敲槌、重擊笑點等瞬間，做出像專業卡通一樣拳拳到肉的物理震動。
- **英文提示詞（可直接複製）**：
```text
Implement the `KICKS` impact camera-shake system in `story.ts` for impact frames 【IMPACT_FRAMES_AND_STRENGTHS】.
Rule from motion.md: NEVER use smooth sine waves (feels floaty). Use crisp frame-by-frame sign-flipping impulses `(-1)^dt * amp * exp(-dt * decay)` that decay cleanly to zero within exactly 7 frames (dt = 0..6), affecting screen-space X/Y offset and subtle roll <=2.5 deg. Land dt=0 at 0–2 frames before the SFX transient.
```
- **中文翻譯**：
```text
在 `story.ts` 中為撞擊幀【撞擊幀號與強度】實作 `KICKS` 衝擊震動系統。
依據 `motion.md` 鐵律：嚴禁使用軟綿綿的正弦波；改用每幀反號脈衝 `(-1)^dt * amp * exp(-dt * decay)`，在精確 **7 幀內（dt = 0..6）** 乾淨衰減歸零，驅動畫面 X/Y 偏移與 ≤2.5° 微傾角，且 dt=0 提早 0–2 幀落在音效瞬態前。
```
- **為什麼專業**：每幀反號＋7 幀指數衰減是實測參考片最具「打擊爽感」的數學公式。
- **填空位置**：`【IMPACT_FRAMES_AND_STRENGTHS】`。
- **不合格寫法舉例**：`用 Math.sin(f) 晃個 30 幀`（像坐海盜船暈船，毫無撞擊力）。
- **正確寫法對照**：逐幀正負反號＋7 幀內指數歸零＋提早 0–2 幀對齊音效。

### #17 過場特效：4 幀白閃與 6–8 幀時空淡轉生成器
- **適用情境**：在開頭鉤子進正文、或「1831 年切換到現代／白天切黃昏」時做最俐落的無縫過場。
- **英文提示詞（可直接複製）**：
```text
Configure transitions in `story.ts` and `Bridge.tsx`:
1) `FLASH_AT`: place a 4-frame white flash transition right after the hook at frame 【HOOK_END_FRAME】 (and register it in `planned_white` so `short_qa.py` does not flag it as an error).
2) `XFADE`: place 6–8 frame crossfade dissolves ONLY at true place/time shifts 【TIME_PLACE_SHIFT_FRAMES】.
3) Within the same location, prefer continuous object-following camera glides (e.g., following a flying object or rolling prop) over hard cuts.
```
- **中文翻譯**：
```text
在 `story.ts` 與 `Bridge.tsx` 設定過場特效：
1) `FLASH_AT`：於鉤子結束幀【鉤子結束幀】設 4 幀白閃（並登錄進 `planned_white` 避免 `short_qa.py` 誤報白幀錯誤）。
2) `XFADE`：僅在真正時間／地點切換幀【時空切換幀】使用 6–8 幀淡入淡出。
3) 同一場景內優先用「跟隨飛行／滾動物件的連續運鏡」取代生硬切鏡。
```
- **為什麼專業**：同時寫好白閃節奏與 QA 白名單，避免驗片時把刻意的 4 幀白閃誤判成算圖白屏故障。
- **填空位置**：`【HOOK_END_FRAME】`、`【TIME_PLACE_SHIFT_FRAMES】`。
- **不合格寫法舉例**：`每個鏡頭中間都亂加旋轉、縮放、百葉窗花俏轉場`（廉價感爆棚）。
- **正確寫法對照**：鉤子後 4 幀白閃＋時空切換 6–8 幀淡轉＋同景連續跟拍。

### #18 物件防切邊＋前景框景（FOREGROUND）安全距離守衛
- **適用情境**：為 ~1/3 鏡頭配置前景樹枝、欄杆、建築角增加 3D 層次，同時徹底杜絕「前景變一坨切邊色塊」穿幫。
- **英文提示詞（可直接複製）**：
```text
Design `FOREGROUND` framing props for ~1/3 of shots in `story.ts` and write a build-time safety validator for 【SHOT_LIST】.
Hard Readability Rules (from SKILL.md):
1) Every foreground prop or floating object MUST stay >=2.0 meters from the camera lens on EVERY frame of a moving camera (closer than ~2m turns into an unrecognizable cut-off blob).
2) Any foreground bush/prop clipped by frame edge must remain clearly recognizable or be removed.
3) Balcony/bridge railings must NEVER slice horizontally across characters' chests; raise camera lens height to ~2.5 m so rails cross legs instead of torsos.
Output the validator script and clean `FOREGROUND` table.
```
- **中文翻譯**：
```text
為 `story.ts` 中約 1/3 鏡頭設計 `FOREGROUND` 前景框景道具，並撰寫【鏡頭清單】的建置期安全檢查器。
易讀性硬規則（出自 `SKILL.md`）：
1) 任何前景道具或漂浮物在移動鏡頭的「每一幀」都必須距鏡頭 **≥2.0 公尺**（小於 2m 會變成巨大切邊色塊）。
2) 被畫面邊緣切到的前景灌木若認不出形狀（像綠球）必須直接移除。
3) 陽台／橋梁欄杆嚴禁橫切角色胸口；把鏡頭抬高至 ~2.5m 讓欄杆切在腿部而非軀幹。
輸出檢查腳本與乾淨 `FOREGROUND` 表。
```
- **為什麼專業**：直接把 Mr omi 審圖抓出的 3 大最痛前景穿幫（「河面浮帽衝進鏡頭」「綠球灌木」「欄杆切胸」）寫成自動防呆檢查。
- **填空位置**：`【SHOT_LIST】`。
- **不合格寫法舉例**：`在鏡頭前面隨便放兩棵灌木增加景深`（鏡頭一推直接撞成整片糊綠塊）。
- **正確寫法對照**：逐幀計算物件距鏡頭 ≥2.0m＋鏡頭抬高 ~2.5m 避開欄杆切胸。

### #19 Three.js 彩色卡通 3D 小鎮／場景建置器（`build.ts`）
- **適用情境**：用程式碼快速蓋出有底座、簷口、窗台、煙囪與豐富層次的 3D 卡通場景，不空洞不塑膠。
- **英文提示詞（可直接複製）**：
```text
Write `build.ts` to procedurally construct our 3D toon world for 【SETTING_NAME】 in Three.js.
Architecture & Material Rules (from SKILL.md & textures.md):
1) Houses/buildings: varied heights (7.0 m, 8.4 m, 9.8 m), detailed with plinth, cornice, window sills, door hoods, steps, chimney + pot (never plain flat cubes).
2) Muted saturated storybook albedos: brick, cream, ochre, terracotta, warm beige stone (saturation reduced -35% from neon storybook), wood deck ochre C* ~51–58 (L* 72–80), dark iron L* >=19 (never pure black, never lemon yellow, never lavender lit faces).
3) Load free Kenney CC0 kit props and AUTOMATICALLY recolour their default teal materials by material name.
4) Set any painted sign face material to `unlit` (MeshBasicMaterial) so side sunlight never turns it unreadable grey-blue.
```
- **中文翻譯**：
```text
撰寫 `build.ts` 以 Three.js 程式建構【場景名稱】的 3D 卡通世界。
建築與材質鐵律：
1) 房屋高度錯落（7.0m／8.4m／9.8m），具底座、簷口、窗台、門雨遮、台階與煙囪（絕非光禿方塊）。
2) 克制飽和色盤：磚紅、奶油、赭黃、陶土、暖灰石（比童話色降飽和 35%）、木甲板 L* 72–80（C* 51–58）、暗鐵 L* ≥19（絕不純黑、絕不檸檬黃、絕不亮面發紫）。
3) 載入免費 Kenney CC0 物件並依材質名「自動重染」原本偏青綠的預設色。
4) 所有彩繪告示牌正面設為 `unlit`（MeshBasicMaterial），避免側光照成看不清的灰藍色。
```
- **為什麼專業**：把建築細部構造、L*/C* 彩度區間、Kenney 重染與告示牌 unlit 坑一次全解。
- **填空位置**：`【SETTING_NAME】`。
- **不合格寫法舉例**：`用 BoxGeometry 放十個亮黃色方塊當房子`（一眼廉價學生作業感）。
- **正確寫法對照**：錯落高度＋6 種建築細部＋降飽和實測色盤＋Kenney 重染＋告示牌 unlit。

### #20 攝影機視線遮擋自動剔除系統（防鏡頭撞進牆壁）
- **適用情境**：程式自動建城與多鏡頭切換時，防止某顆運鏡路徑被一棟房子或樹完全擋住鏡頭。
- **英文提示詞（可直接複製）**：
```text
Implement an automatic camera sight-line culler in `build.ts` / `world.ts` for all camera trajectories in `story.ts`.
Before rendering, sample every shot's camera ray (pos -> lookAt) every 5 frames, cast Three.js Raycaster rays against non-hero scenery meshes (houses, trees, props), and automatically relocate or hide any mesh intersecting the camera-to-subject corridor or lying within 2.0 m of any camera position. Print a JSON summary of culled/moved meshes for inspection.
```
- **中文翻譯**：
```text
在 `build.ts`／`world.ts` 中為 `story.ts` 的全部運鏡軌跡實作「視線遮擋自動剔除器」。算圖前每 5 幀取樣一次攝影機位置到注視點的射線（Raycaster），偵測所有擋住鏡頭到主角視線走廊或距鏡頭 <2.0m 的非主角建築／樹木，自動移位或隱藏並輸出 JSON 異動清單。
```
- **為什麼專業**：程式寫動畫最常出現「第 8 鏡鏡頭剛好穿進一棟房子的牆壁裡全畫面變一塊磚」，這 20 行射線檢查直接根治。
- **填空位置**：無（直接接入專案 `story.ts`）。
- **不合格寫法舉例**：`等 2K 全片算完 10 分鐘才發現第 6 鏡被樹葉擋死`（浪費大量算圖時間）。
- **正確寫法對照**：開算前 Raycaster 每 5 幀自動掃描並剔除遮擋物。

### #21 HD Canvas2D 手繪質感材質生成器（`paint.ts`）
- **適用情境**：不用外部付費貼圖，直接用程式碼在 Canvas2D 畫出帶細膩深色磚縫、木紋與層次的水彩手繪質感貼圖。
- **英文提示詞（可直接複製）**：
```text
Write `paint.ts` to generate HD procedural Canvas2D textures (1024x1024, crisp anisotropic filtering) for 【SURFACE_TYPES: wood deck / brick wall / stone / river water】 matching `textures.md`:
- Paint every surface as clean, flat saturated colour fields with large-shape tonal variation only.
- Paint board gaps, mortar joints, and seams as crisp dark tints (NOT pure black) targeting 3–5 px width at 1080x1920 with sharp edges (avoid blurry 4–6 px ramps).
- Water texture: add a clear depth gradient from shallow bank to deep center, with sparse organic horizontal ripples (never uniform vertical streaks).
```
- **中文翻譯**：
```text
撰寫 `paint.ts` 程式生成 1024×1024 HD Canvas2D 手繪貼圖（含各向異性過濾），覆蓋【表面類型：木甲板／磚牆／石塊／河水】並對齊 `textures.md`：
- 以乾淨飽和的平塗色塊配大形體明暗變化。
- 木縫／磚縫畫成銳利深色調（非純黑），1080p 下寬 **3–5 px**、邊緣俐落（絕不糊成 4–6px 模糊帶）。
- 水面具備岸淺中深的深度漸層與稀疏自然橫向波紋（絕不均勻排成垂直條紋）。
```
- **為什麼專業**：完全不用找外部貼圖，純 Canvas2D 就能生成零版權、與墨線粗細完全契合的手繪卡通材質。
- **填空位置**：`【SURFACE_TYPES】`。
- **不合格寫法舉例**：`直接給材質套純色 MeshStandardMaterial 或隨便上噪點`（看起來像塑膠積木）。
- **正確寫法對照**：平塗色塊＋3–5px 銳利暗縫＋水深漸層＋零垂直條紋。

### #22 三層漸層立體卡通雲＋天空著色器（`world.ts`）
- **適用情境**：把第一版「發灰死平天空＋單色白雲」升級成參考片高彩度通透藍天／暖桃黃昏天與三層淡紫底雲朵。
- **英文提示詞（可直接複製）**：
```text
Write the sky dome shader, atmospheric fog, and 3-tone clouds in `world.ts` and `lights.ts` matching `STYLE_BIBLE.md` and `textures.md`:
- Day sky: top `#3e7fd2` -> horizon `#b8d0ec` (horizon ~1.28x brighter, high chroma C* 40–89); fog strictly equals horizon colour starting 25 m -> 300 m (~15% blue haze past 60 m).
- Golden sky: peach-gold horizon `#ffc47c` -> dusk mauve-violet top `#8a6f8a`; glowing backlit sun disc `#ffcf9e` (HDR >1.0 for selective bloom); peach fog past 50 m.
- Clouds: NEVER single flat white; shade in 3 distinct colour bands (warm sunlit top, bright cream mid, soft lavender-violet underside).
```
- **中文翻譯**：
```text
在 `world.ts` 與 `lights.ts` 撰寫天空著色器、大氣霧與三層雲朵：
- 白天：天頂 `#3e7fd2` → 地平線 `#b8d0ec`（地平線亮 ~1.28 倍、高彩度 C* 40–89）；霧氣嚴格等於地平線色（25→300m，60m 外約 15% 藍霧）。
- 黃昏：蜜桃金地平線 `#ffc47c` → 暮紫天頂 `#8a6f8a`；逆光太陽圓盤 `#ffcf9e`（HDR >1.0 觸發局部微光）；50m 外淡桃霧。
- 雲朵：絕不單一平白，改分三色帶（暖白向陽頂、奶油中段、淡薰衣草紫雲底）。
```
- **為什麼專業**：天空與遠景霧氣佔了 40% 畫面面積，只要把天頂→地平線色盤與三層淡紫底雲朵寫死，整個 3D 世界立刻從廉價遊戲跳升成電影卡通。
- **填空位置**：無（直接套用實測數值）。
- **不合格寫法舉例**：`背景設純天藍色、雲朵放白色球體`（一眼低配感）。
- **正確寫法對照**：寫死雙時段漸層 Hex、霧氣＝地平線色與三層淡紫底雲朵。

### #23 兩段式卡通著色器與 `untone()` 色彩保護（`shade.ts`）
- **適用情境**：在 Three.js 裡實作乾淨的二階卡通明暗（Two-Tone Toon Shading），讓亮面通透、暗面不發灰不泥濘。
- **英文提示詞（可直接複製）**：
```text
Write `shade.ts` providing custom two-tone toon shading and an `untone()` helper for Three.js materials.
Requirements:
- Day preset: lit multiplier [1.58, 1.50, 1.33], shade multiplier [0.30, 0.29, 0.36], and cool shadow lift [0.05, 0.06, 0.11] applied ONLY inside shadow regions (so lit faces stay crisp warm while shadows retain ~0.49–0.52 luminance ratio and colour saturation).
- Golden preset: warm key toward `#FFB36B` x1.5, stylized violet-blue shadow override (facade ≈ `#444380`, CIELAB b* negative) so shadows NEVER turn muddy brown.
- Sun direction stays camera-relative and frozen per shot so panning never causes distracting shadow swimming.
```
- **中文翻譯**：
```text
撰寫 `shade.ts` 提供 Three.js 自訂二階卡通著色與 `untone()` 輔助函式：
- 白天預設：亮面係數 `[1.58, 1.50, 1.33]`、暗面 `[0.30, 0.29, 0.36]`，冷藍提亮 `[0.05, 0.06, 0.11]` **僅套用在陰影區**（讓亮面溫暖乾淨，陰影保持 ~0.49–0.52 亮度比且不失彩度）。
- 黃昏預設：主光 `#FFB36B ×1.5`、強制風格化藍紫陰影（建築暗面 ≈ `#444380`、`b* < 0`）徹底杜絕泥褐色陰影。
- 太陽方向採「相對於鏡頭固定、每鏡凍結」，運鏡時絕不出現陰影亂跑閃爍。
```
- **為什麼專業**：直接把 `SKILL.md` 歷經 4 輪驗證的最終係數原封不動寫成著色器，一跑就有頂級卡通光影。
- **填空位置**：無（直接複用實測係數）。
- **不合格寫法舉例**：`直接用 Three.js 預設 MeshToonMaterial 配白光`（暗部發黑發灰、黃昏變泥巴色）。
- **正確寫法對照**：精確亮暗係數＋陰影限定冷提亮＋黃昏風格化藍紫影＋每鏡凍結太陽方向。

### #24 歷史／科普類比場景快速搭建器（如「公園秋千雙繩安全版」）
- **適用情境**：腳本第 6 拍需要一個「日常生活類比場景」（如推小孩盪鞦韆解釋共振、水塔解釋血壓）時，快速建出零誤讀穿幫的 3D 場景。
- **英文提示詞（可直接複製）**：
```text
Build the everyday analogy sub-scene for 【ANALOGY_CONCEPT】 in `build.ts` and `toon.ts`.
Strict Visual-Readability Checklist:
- If building a swing: ALWAYS draw TWO distinct taut ropes connected to a wide wooden plank with the character seated BETWEEN them, supported by a clear A-frame whose legs stay outside the swing arc (a single rope behind a character reads as a hanging — STRICTLY FORBIDDEN).
- If building flags/emblems: verify exact historical accuracy for 【YEAR_AND_COUNTRY】 (e.g. St George's cross for 1831 England; avoid accidental modern foreign flag colour combos).
- Keep background clutter minimal and apply DOF `cInf = 7 px` at 1080p so the analogy reads in 0.5 seconds.
```
- **中文翻譯**：
```text
在 `build.ts` 與 `toon.ts` 建立日常類比子場景【類比概念】。
嚴格視覺易讀檢核：
- 若畫秋千：必畫「兩條清晰繃緊繩索」連至寬木板、角色坐於兩繩之間，外配 A 字支架（單繩在角色背後會被看成上吊——絕對禁止）。
- 若畫旗幟／徽章：必核對【年份與國家】史實（例如 1831 英國用聖喬治十字旗，避免紅底黃星誤撞越南國旗）。
- 背景極簡並設景深 `cInf = 7 px @1080p`，讓類比 0.5 秒就看懂。
```
- **為什麼專業**：直接繼承 Mr omi 審圖抓包過的「單繩秋千像上吊」「旗幟撞國旗」血淚避雷經驗。
- **填空位置**：`【ANALOGY_CONCEPT】`、`【YEAR_AND_COUNTRY】`。
- **不合格寫法舉例**：`隨便畫一條線吊著一個小人前後晃`（直接觸發觀眾反感甚至平台自殘誤判下架）。
- **正確寫法對照**：雙繩寬板＋A 字外架＋史實旗幟考據＋7px 乾淨景深。

### #25 2D 卡通特效精靈圖（爆炸／水花／音符／速度線）疊加器
- **適用情境**：在 3D 場景裡疊加卡通風的 2D 濺水、塵埃、閃光、音符、速度線，讓撞擊與笑點瞬間活起來。
- **英文提示詞（可直接複製）**：
```text
Create flat 2D cartoon VFX sprite cards in `cast.ts` / `toon.ts` for beats 【VFX_BEATS: splash / dust puff / sparkle / speed lines / music notes / shock aura】.
Rules:
1) Render crisp hand-drawn 2D Canvas2D sprites on camera-facing billboards placed on the `NOINK` layer (so world ink does not double-outline them).
2) Animate on ones (30 fps) with punchy 4–10 frame lifespans landing 0–2 frames before the matching SFX transient.
3) Keep sprite colours inside the scene's light palette (never neon glowing unless threshold >1.0 intended for bloom).
```
- **中文翻譯**：
```text
在 `cast.ts`／`toon.ts` 為節拍【特效節拍：水花／塵霧／火花／速度線／音符／衝擊波】製作 2D 卡通精靈圖卡板：
1) 以手繪感 Canvas2D 繪製面向鏡頭的卡板並放入 `NOINK` 圖層（防止 3D 世界墨線重複描邊）。
2) 以一拍一（30fps）俐落動畫、4–10 幀短壽命，提早 0–2 幀對齊音效瞬態。
3) 色彩融入場景光色（除刻意觸發 bloom 的 >1.0 高光外絕不刺眼螢光）。
```
- **為什麼專業**：2D 手繪特效卡板混在 3D 世界裡既有強烈卡通喜感，算圖成本又近乎零。
- **填空位置**：`【VFX_BEATS】`。
- **不合格寫法舉例**：`在 Three.js 裡寫實模擬十萬顆流體粒子濺水`（算圖慢十倍又跟卡通畫風完全不搭）。
- **正確寫法對照**：手繪 2D 特效精靈卡板＋`NOINK` 圖層＋4–10 幀俐落壽命對齊音效。

---

### #26 2D 豆頭火柴肢角色繪製 API（`toon.ts` 黃金比例鎖死）
- **適用情境**：設計本頻道 100% 原創的 2D 卡通角色卡板（火柴肢＋豆頭＋深梅紫手繪粗細線），徹底取代醜陋 SVG 火柴人。
- **英文提示詞（可直接複製）**：
```text
Write `toon.ts` Canvas2D character drawing library (600x1000 design canvas, shoe soles pinned strictly at y = 975) for original character(s) 【ORIGINAL_CHARACTER_ROLES】.
Hard Proportional Constants (measured from characters.md — DO NOT deviate):
- Total adult height: 3.5 head-heights (legs = 1.4 HH).
- Bean head: H/W = 0.93–0.94 (slightly rounder/wider than tall, slightly pointed crown, narrower chin, ~10% natural left/right asymmetry, NOT a tall egg or sterile circle).
- Stick limbs: stroke width = 0.055 * headWidth, finished with crisp ink-dot hands.
- Outline: dark plum `#241726` variable-width pen (3x thicker on bottom/shadow side than top).
- Face: brightness ~0.93, eye spacing = 0.26 * headWidth, ZERO blush, ZERO glossy eye highlights.
```
- **中文翻譯**：
```text
為原創角色【原創角色清單】撰寫 `toon.ts` Canvas2D 繪製庫（600×1000 設計畫布、鞋底嚴格鎖死於 y=975）。
硬比例常數（出自 `characters.md` 實測，不准亂改）：
- 成人總高 **3.5 頭高**（腿長 1.4 頭高）。
- 豆形頭：**H/W = 0.93–0.94**（略圓略寬於高、頂端微尖、下巴微收、約 10% 自然左右不對稱，絕非長蛋或死板正圓）。
- 細棍四肢：線寬 **0.055 × 頭寬**，配俐落墨點小手。
- 外框線：深梅紫 `#241726` 粗細變化筆觸（底部陰影側比頂部厚 **3 倍**）。
- 臉部：亮度 ~0.93、眼距 0.26 × 頭寬、**零腮紅、零眼珠高光點**。
```
- **為什麼專業**：直接把 38 顆參考頭實測出的 7 個黃金數字寫成常數，畫出來的火柴肢卡通角色立刻具備千萬訂閱頻道級靈氣。
- **填空位置**：`【ORIGINAL_CHARACTER_ROLES】`。
- **不合格寫法舉例**：`用 SVG 畫正圓頭配 5px 均勻黑線火柴人`（一眼僵硬、完全不能看）。
- **正確寫法對照**：600×1000 畫布＋3.5 頭高＋H/W 0.94 微不對稱豆頭＋深梅紫 3 倍底粗變寬線。

### #27 14 種極簡高辨識表情庫生成器（對齊 `words.json` 瞬間切換）
- **適用情境**：讓 2D 豆頭角色靠極簡眉眼嘴變化就能演活冷面幽默、震驚、懷疑、得意、慌張。
- **英文提示詞（可直接複製）**：
```text
Build a 14-expression face library inside `toon.ts` for our bean-head character (eye spacing 0.26 W, zero blush, zero eye specular dots): 【LIST_14_EXPRESSIONS: e.g. neutral, smug, deadpan, shocked, worried, furious, sideeye, confused, proud, panic, wince, shouting, relieved, stunned】.
Each expression is parameterized purely by brow angle/height, eye lid crop, pupil offset, and mouth bezier curve so `cast.ts` can snap cleanly on frame `f` (0–3 frames before the trigger word in `words.json`) with zero morphing glitches.
```
- **中文翻譯**：
```text
在 `toon.ts` 為豆頭角色建構 14 種高辨識表情庫（眼距 0.26 頭寬、零腮紅零眼高光）：【14種表情清單：平靜、得意、冷面、震驚、擔憂、憤怒、斜眼、困惑、驕傲、慌張、吃痛、大喊、鬆一口氣、呆滯】。每種表情純以眉角／眉高、眼瞼裁切、瞳孔偏移與嘴部貝茲曲線參數化，供 `cast.ts` 在關鍵字前 0–3 幀俐落瞬間切換、零變形穿幫。
```
- **為什麼專業**：只動眉眼嘴四組幾何參數，一秒切換 14 種生動情緒，連小縮圖都能一眼讀懂角色內心戲。
- **填空位置**：`【LIST_14_EXPRESSIONS】`。
- **不合格寫法舉例**：`只做微笑跟生氣兩種臉從頭用到尾`（角色僵死像木偶）。
- **正確寫法對照**：14 種參數化表情隨 `words.json` 提早 0–3 幀精準切換。

### #28 角色走路彈跳、前傾與 0.8m 踩實步幅動畫器（`cast.ts`）
- **適用情境**：消除角色「腳在地上滑冰」的廉價感，做出有彈性、腳步踩實的 30fps 一拍一走路循環。
- **英文提示詞（可直接複製）**：
```text
Implement realistic cartoon walk/march cycles in `cast.ts` matching `motion.md` and `characters.md`:
- Animate strictly on ones (30 fps), ZERO artificial line boil, ZERO smear frames, ZERO idle breathing loops.
- Vertical body bob: 3%–7% of body height (default 5%) synced cleanly to foot contact.
- Forward torso lean: 1–7 degrees proportional to speed.
- Stride length: planted 0.8 m per step so feet NEVER slide across ground textures.
- Automatic blinks every 0.5–2.3 seconds (seeded deterministic RNG per character) lasting exactly 4 frames.
```
- **中文翻譯**：
```text
在 `cast.ts` 實作符合 `motion.md` 與 `characters.md` 的彈跳踩實走路循環：
- 嚴格一拍一（30fps），零假線條抖動、零殘影抹糊、零無意義待機晃動。
- 上下彈跳幅度為身高 **3%–7%（預設 5%）**，精準對齊著地節拍。
- 軀幹前傾 **1–7°** 隨速度調整；每步 **0.8m** 腳底踩實地面絕不滑冰。
- 每個角色依固定隨機種子每 **0.5–2.3 秒** 自動眨眼一次、每次精確 **4 幀**。
```
- **為什麼專業**：5% 彈跳＋0.8m 踩實步幅＋4 幀自然眨眼，讓扁平 2D 角色在 3D 路面走起來像有真實重量一樣生動。
- **填空位置**：無（直接接入 `cast.ts`）。
- **不合格寫法舉例**：`只平移角色 X 座標，兩條腿隨便前後擺動`（腳步嚴重滑冰、廉價感十足）。
- **正確寫法對照**：步幅 0.8m 鎖地＋5% 彈跳＋1–7° 前傾＋4 幀確定性眨眼。

### #29 2D 角色卡板「接收真實 3D 光影」著色器（`cardshade.ts`）
- **適用情境**：把 2D 卡通角色自然融進 3D 世界，避免角色亮得像「貼在螢幕上的白色貼紙」跟場景格格不入。
- **英文提示詞（可直接複製）**：
```text
Write `cardshade.ts` so every 2D character billboard in `cast.ts` receives real 3D scene lighting without emissive glow:
1) Place all character billboards on the `NOINK` layer (never double-outlined by 3D world ink).
2) Tint character cards dynamically by the active shot's `LIGHTS` preset (warm sunlit day vs golden-hour violet shadow).
3) Cast tight ground contact shadows (~0.5 opacity directly under soles at y=975) + sun-direction shadow tail by day.
4) Golden-hour rim light: apply strictly as an INNER rim on head and torso ONLY (NEVER an offset outer copy, which turns hats into ugly picture frames).
```
- **中文翻譯**：
```text
撰寫 `cardshade.ts` 讓 `cast.ts` 的 2D 角色卡板自然接收 3D 場景光影（絕非自發光貼紙）：
1) 所有角色卡板全置於 `NOINK` 圖層（不被 3D 世界黑墨線雙重描邊）。
2) 隨當前鏡頭 `LIGHTS` 預設動態受光（白天暖陽 vs 黃昏藍紫陰影）。
3) 腳底 y=975 投出緊貼接觸陰影（不透明度 ~0.5）＋白天順太陽方向長影。
4) 黃昏金邊逆光：僅畫於頭與軀幹的「內緣輪廓」（絕不用外偏移副本，否則帽子會變成醜陋相框）。
```
- **為什麼專業**：這一步正是「2D 角色像真的活在 3D 世界裡」而不是「廉價貼紙飄在空中」的分水嶺！
- **填空位置**：無（直接複用至專案 `cardshade.ts`）。
- **不合格寫法舉例**：`角色用 MeshBasicMaterial 純亮顯示、腳底沒陰影`（像剪貼簿硬貼上去）。
- **正確寫法對照**：`NOINK` 隔離＋受場景光染＋腳底 0.5 接觸影＋僅限內緣金光。

### #30 群眾隊伍（如 74 名士兵）高效能實例化與錯峰表演（`cast.ts`）
- **適用情境**：需要同時畫幾十到幾百個 2D 角色（如齊步走軍隊、圍觀群眾、歷史隊伍）又不讓 Remotion 卡死。
- **英文提示詞（可直接複製）**：
```text
Build a high-performance crowd manager in `cast.ts` for 【CROWD_COUNT】 2D billboard characters performing 【CROWD_MODES: e.g. marching_in_step / panic_scatter / cheering / strolling】.
Requirements:
- Reuse cached offscreen Canvas2D sprite sheets per outfit/expression variant instead of redrawing every frame.
- Support both synchronized beats (e.g. marching strictly in lockstep on beat) and organic per-agent phase offsets (seeded height ±4%, stride phase, blink offset) when `crowdMode` switches to casual strolling.
- Keep all billboards facing camera azimuth smoothly without flipping upside down on overhead shots.
```
- **中文翻譯**：
```text
在 `cast.ts` 建構高效能群眾管理器，驅動【人數】位 2D 卡板角色演出【群眾模式：齊步走／驚慌四散／歡呼／散步】：
- 依服裝與表情變體快取離屏 Canvas2D 精靈表，絕不每幀重畫。
- 支援同步節拍（如齊步踏拍）與自由模式（依固定種子微調身高 ±4%、步伐相位、眨眼錯開）。
- 卡板僅水平朝向鏡頭方位角，俯拍時絕不翻轉倒立。
```
- **為什麼專業**：快取精靈表讓 74 名士兵在一般筆電都能流暢 4 fps 算完 2K，且水平朝向鎖死避免俯拍紙片人倒頭栽。
- **填空位置**：`【CROWD_COUNT】`、`【CROWD_MODES】`。
- **不合格寫法舉例**：`用 for 迴圈每幀重畫 74 張 600×1000 Canvas`（記憶體瞬間爆炸、算圖慢 20 倍）。
- **正確寫法對照**：離屏快取精靈表＋確定性相位錯開＋僅鎖水平面向鏡頭。

### #31 貼紙式 28 表情與服裝快速換裝系統（借鑑 `UGnDQQ16iyc`）
- **適用情境**：想把同一套 3D 卡通或方塊人身體骨架快速變出「新手、高手、駭客、媽媽」或不同歷史身分角色。
- **英文提示詞（可直接複製）**：
```text
Design a modular sticker-face & swap-costume texture system (inspired by source #54) for 【CHARACTER_ARCHETYPES_LIST】.
- Keep ONE clean base body rig/card proportions.
- Generate 28 transparent PNG sticker faces covering full comedic & dramatic range, mapped by string tag in `story.ts`.
- Generate swappable torso/outfit decals + hat/hair attachments with explicit forward-vector validation (prevent hair/hats attaching backwards).
```
- **中文翻譯**：
```text
為【角色類型清單】設計模組化「貼紙表情＋快速換裝」系統（借鑑來源 #54）：
- 鎖定同一套標準基礎骨架／卡板比例。
- 產出 28 張透明 PNG 貼紙臉涵蓋全喜劇與戲劇情緒，於 `story.ts` 以標籤名一鍵切換。
- 產出可替換服裝貼圖與帽子／髮型配件，並加入朝向向量驗證（防髮型反戴穿幫）。
```
- **為什麼專業**：做一次 28 表情貼紙庫，整季 30 支影片換個服裝貼圖就能光速開拍新故事，產能直接翻 5 倍。
- **填空位置**：`【CHARACTER_ARCHETYPES_LIST】`。
- **不合格寫法舉例**：`每做一支新片都從頭重建模、重畫臉`（耗時太久且角色比例容易跑掉）。
- **正確寫法對照**：一骨架＋28 表情貼紙＋朝向驗證防反戴髮型。

### #32 手持道具精準鎖手與逐幀數值防穿幫檢查（借鑑 `1mZ7cCHVJTk`／`2sdhUgGsgOM`）
- **適用情境**：角色拿著劍、鐵鎚、手機、咖啡杯或樂器時，根治 AI 3D 最常翻車的「道具懸浮在手旁邊／穿模」。
- **英文提示詞（可直接複製）**：
```text
Constrain handheld prop 【PROP_NAME】 strictly to character 【CHAR_ID】's hand bone/anchor across frames 【START_F】–【END_F】.
Write a numerical per-frame verification script that measures exact Euclidean distance between the hand grip socket and prop handle origin on EVERY frame, plus finger-curl contact check (for 3D rigs) or 2D ink-dot hand overlap check (for 2D cards). Fail the build if worst-frame drift exceeds 【TOLERANCE_MM】 mm and print the exact worst frame number.
```
- **中文翻譯**：
```text
將手持道具【道具名】在幀【起始幀】–【結束幀】嚴格約束至角色【角色ID】手部錨點。撰寫逐幀數值檢查腳本，在「每一幀」量測手部握點與道具握柄原點的歐氏距離（3D 骨架另檢手指彎曲接觸、2D 卡板檢墨點手重疊）。凡最差幀偏移超過【容差mm】mm 即建置失敗並印出最差幀號。
```
- **為什麼專業**：Mr omi 在兩支教學都強調「手與道具分離是 AI 3D 第一死穴」；逐幀歐氏距離檢查直接把這類穿幫歸零。
- **填空位置**：`【PROP_NAME】`、`【CHAR_ID】`、`【START_F】`、`【END_F】`、`【TOLERANCE_MM】`。
- **不合格寫法舉例**：`靠肉眼只看第 1 幀有握住就交件`（角色一揮手第 45 幀道具飛到半空中）。
- **正確寫法對照**：約束錨點＋逐幀歐氏距離數值檢查並印出最差幀。

### #33 角色「零抄襲參考頻道」原創造型差異化稽核
- **適用情境**：用參考片學到 3.5 頭高與豆頭比例後，確保我方設計出來的角色 100% 原創、絕不撞臉參考頻道人物。
- **英文提示詞（可直接複製）**：
```text
Audit our original character roster 【OUR_CHARACTERS_SPEC】 against the copyright firewall rule in SKILL.md:
1) Verify we adopted ONLY general mathematical proportions (3.5 HH, H/W 0.94, 0.055 limb width, plum outline) and ZERO specific character designs, costumes, signatures, or jokes from any reference channel.
2) Ensure each recurring character in our channel has a distinct silhouette, hat/hair shape, and 2-color wardrobe signature unique to our channel IP.
Output PASS or specific design differentiation tweaks.
```
- **中文翻譯**：
```text
依 `SKILL.md` 版權防火牆審計我方原創角色表【我方角色規格】：
1) 確認僅採用通用數學比例（3.5 頭高、H/W 0.94、0.055 細肢、深梅紫線），零複製任何參考頻道的特定造型、服裝或梗。
2) 確認本頻道每位角色皆有專屬剪影、髮帽輪廓與雙色服裝指紋。
輸出 PASS 或差異化調整建議。
```
- **為什麼專業**：學數學比例不抄角色設計，才能安心長期營利、永不吃抄襲或版權下架。
- **填空位置**：`【OUR_CHARACTERS_SPEC】`。
- **不合格寫法舉例**：`直接把參考頻道的主廚或牛仔造型改個顏色照搬`（直接侵權）。
- **正確寫法對照**：只取比例數字，100% 重建本頻道專屬角色剪影與服裝。

### #34 獨立第一道 3D 黑墨線後製著色器（`ink.ts` 永不被景深抹掉）
- **適用情境**：根治第一版「3D 建築一條黑線都沒有（0/20）」的致命缺陷，重現參考片 74% 幾何邊都有銳利黑線的卡通神韻。
- **英文提示詞（可直接複製）**：
```text
Write `ink.ts` as a STANDALONE post-processing pass running strictly BEFORE lens blur in `Bridge.tsx` (NEVER merged into the DOF EffectPass, which wipes out ink lines).
Exact Measured Parameters (from SKILL.md & outlines.md):
- Ink colour: `#030303` (near-black), slight fog tint `0.3` far only.
- Screen-space thickness at 1080x1920: **5.1 px near (6 m) -> 3.3 px far (90 m)**, dynamically scaled by `outputHeight / 1920` so 0.5x stills and 1.3333x 2K renders match 100%.
- Edge detection: silhouettes + depth jumps from 1% + normal creases ×0.8 starting at 35 degrees. Zero lines on flat wall/floor joins or sky horizon.
- Exclude layer `NOINK` completely so 2D character cards keep only their own plum outline.
```
- **中文翻譯**：
```text
撰寫 `ink.ts` 作為「獨立第一道」後製 Pass，嚴格排在 `Bridge.tsx` 景深模糊之前（絕不跟 DOF 合併在同一個 EffectPass 導致墨線被抹除）。
實測寫死參數：
- 墨線色：`#030303`，遠景微混霧色 0.3。
- 1080×1920 螢幕寬度：**近 6m 為 5.1 px → 遠 90m 為 3.3 px**，自動乘上 `outputHeight / 1920` 確保 0.5 倍預覽與 2K 成片粗細完全一致。
- 邊緣偵測：輪廓＋深度跳變 1%＋法線折角 ≥35°（×0.8）；牆地平接與天際線不畫線。
- 完全排除 `NOINK` 圖層，讓 2D 角色只保留自己的深梅紫手繪外線。
```
- **為什麼專業**：直接把 Mr omi 耗時最久才解開的兩大深坑——「獨立 Pass 不被 DOF 抹掉」與「乘上 `outputHeight / 1920` 防 2K 線條變細」——一次寫死。
- **填空位置**：無（直接接入 `ink.ts`）。
- **不合格寫法舉例**：`把 OutlineEffect 跟 DepthOfFieldEffect 塞在同一個 EffectComposer Pass 裡`（黑線 100% 消失）。
- **正確寫法對照**：獨立首道 Pass＋法線折角 35°＋`outputHeight / 1920` 縮放＋`NOINK` 排除。

### #35 分辨率自適應圓盤景深模糊器（`lensblur.ts`）
- **適用情境**：解決 Three.js 預設 `DepthOfFieldEffect` 糊不到（僅 0.7px）的問題，做出參考片電影級 15–16px 奶油背景散景。
- **英文提示詞（可直接複製）**：
```text
Write `lensblur.ts` (two-stage pass: `lens pre` -> `lens main`) placed strictly AFTER `ink.ts` in `Bridge.tsx` so background ink lines blur naturally together with distant geometry.
Exact Measured Parameters (from depth.md & SKILL.md):
- Scale every pixel blur radius by `outputHeight / 1920`.
- Drive `cInf` at 1080p directly from `story.ts` `dofAt(f)`: hook/river CU **15–16 px**, close-ups **12–14 px**, medium shots **10–12 px**, park **7 px**, golden sway **5 px**, wides/aerials **0 px**.
- Focus distance locks cleanly onto the eyes of the front-row subject; ensure foreground props (20%–33% of shots) blur softly when ahead of focal plane.
```
- **中文翻譯**：
```text
撰寫 `lensblur.ts`（分兩段 `lens pre → lens main`），嚴格排在 `ink.ts` 之後，讓背景建築的黑墨線跟著景深自然一起虛化。
實測寫死參數：
- 所有模糊半徑乘上 `outputHeight / 1920`。
- 1080p 下 `cInf` 直接讀取 `story.ts` 的 `dofAt(f)`：開場／河面特寫 **15–16 px**、特寫 **12–14 px**、中景 **10–12 px**、公園 **7 px**、黃昏搖晃 **5 px**、全景／空拍 **0 px**。
- 焦距鎖在前排主角雙眼；前景遮擋物自然柔糊。
```
- **為什麼專業**：把墨線排在景深前面，背景黑線就會跟著背景一起柔和虛化，這正是參考片「像真相機拍微縮卡通世界」的靈魂。
- **填空位置**：無（直接接入 `lensblur.ts`）。
- **不合格寫法舉例**：`用預設 bokehScale=2 整片全開景深`（遠景全糊、特寫又不夠糊）。
- **正確寫法對照**：兩段圓盤模糊排在墨線後＋依景別寫死 0–16px `dofAt` 表。

### #36 嚴格後製管線順序鎖死器（`Bridge.tsx` 零錯誤合成）
- **適用情境**：把墨線、景深、微光、色調映射與最終調色串成一條零衝突、MSAA 4、零顆粒的標準 Remotion＋R3F 後製管線。
- **英文提示詞（可直接複製）**：
```text
Assemble the post-processing EffectComposer in `Bridge.tsx` (Remotion + `@remotion/three`) with this EXACT locked pass order:
1) `ink` (standalone pass, NOINK excluded)
2) `lens pre`
3) `lens main`
4) `bloom` (HDR emissives ONLY: threshold = 1.0, intensity = 0.5, levels = 6, radius = 0.6)
5) `NEUTRAL` tone mapping
6) `grade` (tone curve, warm-lifted blacks, uSat 1.08, 0.86 soft vignette)
Configure MSAA = 4. Keep Film Grain strictly OFF (2.5% grain quadruples 2K file size from ~250 MB to 910 MB and turns to mush on YouTube).
```
- **中文翻譯**：
```text
在 `Bridge.tsx`（Remotion＋`@remotion/three`）鎖死以下精確後製 Pass 順序：
1) `ink`（獨立 Pass、排除 NOINK）
2) `lens pre`
3) `lens main`
4) `bloom`（僅套 HDR 發光體：threshold 1.0、intensity 0.5、levels 6、radius 0.6）
5) `NEUTRAL` 色調映射
6) `grade`（色階、暖提暗部、uSat 1.08、0.86 柔暗角）
開啟 MSAA 4；嚴格關閉膠片顆粒（加 2.5% 顆粒會讓 2K 檔暴漲 4 倍至 910 MB 且上傳 YouTube 糊爛）。
```
- **為什麼專業**：後製 Pass 只要換錯兩層順序，整支片不是黑線消失就是顏色爆掉；6 層順序鎖死直接省去 10 小時除錯。
- **填空位置**：無（直接複用至 `Bridge.tsx`）。
- **不合格寫法舉例**：`開 2.5% 膠片顆粒、把 bloom 門檻設 0.4`（整片發霧光、檔體暴增至近 1 GB）。
- **正確寫法對照**：6 層精確順序＋bloom threshold 1.0＋MSAA 4＋關閉顆粒。

### #37 黃昏藍紫陰影＋逆光太陽預設生成器（`lights.ts`）
- **適用情境**：影片中後段切進「解說／轉折／黃昏」時段時，做出絕不發褐、極具電影美感的蜜桃金天配藍紫陰影。
- **英文提示詞（可直接複製）**：
```text
Configure the `golden` lighting preset in `lights.ts` and `shade.ts` matching `lighting.md` and `grade.md`:
- Sun position: camera-relative backlit low sun `azimuth = 6 deg, elevation = 7 deg`, frozen per shot.
- Key light: warm golden toward `#FFB36B` x1.5; HDR sun disc `#ffcf9e` (>1.0 to catch selective bloom).
- Stylized shadow colour: override additive shadows to luminous violet-blue (facade ≈ `#444380`, dark-zone CIELAB `b* ≈ -6`, B-channel shade/lit ratio 1.35–3.04) so ground and walls NEVER turn muddy olive-brown.
- Sky gradient `#ffc47c` horizon -> `#8a6f8a` top; subtle peach fog past 50 m.
```
- **中文翻譯**：
```text
在 `lights.ts` 與 `shade.ts` 設定黃昏預設 `golden`：
- 太陽：相對鏡頭低逆光 `az 6° / el 7°`、每鏡凍結。
- 主光：暖金 `#FFB36B ×1.5`；HDR 太陽圓盤 `#ffcf9e`（>1.0 吃局部微光）。
- 風格化陰影：覆寫為通透藍紫色（建築暗面 ≈ `#444380`、暗區 `b* ≈ -6`、B 通道比 1.35–3.04），徹底杜絕泥褐色。
- 天空漸層 `#ffc47c → #8a6f8a`；50m 外淡桃霧。
```
- **為什麼專業**：靠實測報告發現物理加光永遠算不出參考片的藍紫影，直接用風格化覆寫讓黃昏段落美到像院線動畫。
- **填空位置**：無（直接複用實測常數）。
- **不合格寫法舉例**：`只把 DirectionalLight 改成深橘色`（地面陰影立刻變髒泥巴咖啡色）。
- **正確寫法對照**：低逆光 az 6°/el 7°＋風格化藍紫影 `#444380`＋蜜桃暮紫天。

### #38 夜間／室內藍調解說光線預設生成器（`lights.ts` 擴充）
- **適用情境**：腳本第 6 拍「你看，原理其實是……」進入室內、黑板或冷靜解說橋段時，做出高對比窗光池效果。
- **英文提示詞（可直接複製）**：
```text
Add a third `night_blue` / `interior_pool` lighting preset to `lights.ts` for explanation beats (inspired by STYLE_BIBLE.md).
- Deep luminous cobalt-indigo ambient shadow base `#2A3566` (strictly NO crushed black; keep non-ink p5 >= 0.20).
- Directional warm window light pool `#FFE0A3` (intensity 1.45) that actively tints BOTH the 3D desk/floor AND the 2D character card standing inside the pool.
- Background blurred cleanly at `cInf = 12–14 px` @1080p so viewer focus locks 100% on the explanation prop.
```
- **中文翻譯**：
```text
在 `lights.ts` 新增第三組「夜藍／室內窗光池」預設供原理解說橋段使用：
- 通透靛藍暗部基底 `#2A3566`（零純黑死暗，非墨線 p5 ≥0.20）。
- 方向性暖窗光池 `#FFE0A3`（強度 1.45），同時染亮 3D 桌面地板與站在光池裡的 2D 角色卡板。
- 背景設 `cInf = 12–14 px @1080p` 柔糊，鎖死觀眾視線在解說道具上。
```
- **為什麼專業**：參考頻道擅長用「白天→黃昏→夜藍窗光池」標示故事節奏切換，讓觀眾潛意識立刻感覺進入揭秘高潮。
- **填空位置**：無（直接擴充至 `lights.ts`）。
- **不合格寫法舉例**：`解說段落把整個畫面調成黑漆漆的暗房`（手機觀看一團黑，直接跳出）。
- **正確寫法對照**：通透靛藍暗底（p5 ≥0.20）＋暖窗光池同時照亮 3D 與 2D 角色。

### #39 調色著色器「零純黑＋0.86 暗角」校準器（`grade.ts`）
- **適用情境**：解決初版「暗部死黑（p5 = 0.026）、四角比中間亮（1.46）、彩度發灰（C* 37）」的問題。
- **英文提示詞（可直接複製）**：
```text
Write `grade.ts` final colour-grade shader calibrated strictly to `grade.md` targets:
- Lift non-ink shadow floor to warm-lifted black point ~(35, 19, 20) so non-ink p5 sits near 0.234 (ZERO crushed pure black anywhere).
- Shape midtone curve so day median Y' hits ~0.571 and p99 reaches ~0.967 (crisp near-whites without clipping).
- Boost saturation cleanly via `uSat = 1.08` targeting lit chroma C* p90 ~55.
- Apply gentle corner vignette darkening corners to ~0.86 relative to centre (fixing bright corners).
```
- **中文翻譯**：
```text
撰寫 `grade.ts` 最終調色著色器，嚴格對齊 `grade.md` 實測目標：
- 將非墨線暗部抬升至暖提黑點約 (35, 19, 20)，讓非墨線 p5 ≈ 0.234（全片零死黑）。
- 調整中間調曲線使白天中位 Y' ≈ 0.571、p99 ≈ 0.967（清亮不爆白）。
- 以 `uSat = 1.08` 乾淨提飽和，亮面彩度 C* p90 ≈ 55。
- 加上柔和四角暗角至中心亮度的 ~0.86 倍。
```
- **為什麼專業**：四組數字直接把「灰暗便宜 3D」拉成「通透鮮亮電影卡通」。
- **填空位置**：無（直接接入 `grade.ts`）。
- **不合格寫法舉例**：`套用 S 型高對比曲線把暗部壓黑`（直接違反零純黑鐵律）。
- **正確寫法對照**：暖提黑點 p5 ≈ 0.234＋中位 0.571＋uSat 1.08＋0.86 柔暗角。

### #40 0.5 倍速查靜格算圖與沙盒預覽腳本（`bridge-stills.mjs`）
- **適用情境**：不要每次改完一行碼就傻等 10 分鐘算全片！用 3–8 秒一張的 0.5 倍靜格快速驗收視覺改動。
- **英文提示詞（可直接複製）**：
```text
Write a fast preview stills command and Node helper `scripts/bridge-stills.mjs` for sandbox 【SANDBOX_NAME: cam / world / mat / char / post】 targeting key frames 【KEY_FRAMES_CSV】.
Rules (from SKILL.md):
1) Automatically set `TEMP` and `TMP` to `REMOTION_TMP` using forward slashes only.
2) Support `BRIDGE_ENTRY=src/sandboxes/<sandbox>/index.tsx` so each agent renders only its own sandbox without touching main.
3) Render stills at `--scale 0.5` (3–8 s per frame after ~40 s bundle; remember R3F clamps dpr >=1 so pixel shaders still scale via `outputHeight / 1920`).
```
- **中文翻譯**：
```text
為沙盒【沙盒名：cam／world／mat／char／post】與關鍵幀【關鍵幀號逗號表】撰寫快速靜格預覽指令與 `scripts/bridge-stills.mjs`：
1) 自動以正斜線路徑設定 `TEMP` 與 `TMP` 至 `REMOTION_TMP` 防爆系統碟。
2) 支援 `BRIDGE_ENTRY=src/sandboxes/<沙盒>/index.tsx`，各代理只算自己的沙盒不碰主版。
3) 以 `--scale 0.5` 出靜格（打包 40 秒後每張僅 3–8 秒；後製像素參數已自動隨解析度縮放）。
```
- **為什麼專業**：從「改一次等 10 分鐘」變成「改一次 30 秒看 6 張靜格」，大幅加速 4 輪迭代。
- **填空位置**：`【SANDBOX_NAME】`、`【KEY_FRAMES_CSV】`。
- **不合格寫法舉例**：`每次微調燈光就跑整支 2K 影片算圖`（浪費數小時與大量電力）。
- **正確寫法對照**：靜格先行（Stills before video），0.5 倍速查驗過再合併算全片。

### #41 5 沙盒分檔所有權＋安全合併腳本（防多 AI 互相覆蓋）
- **適用情境**：把耗 Token 的大專案拆給多個免費外部 AI 同時優化，確保「分工作、更要分檔案」，零互相蓋檔衝突。
- **英文提示詞（可直接複製）**：
```text
Set up a 5-sandbox parallel development workflow for project 【PROJECT_NAME】 with strict file ownership:
- cam: `story.ts` ONLY
- world: `world.ts`, `lights.ts`, `shade.ts`, `grade.ts` ONLY
- mat: `paint.ts`, `build.ts` ONLY
- char: `toon.ts`, `cast.ts`, `cardshade.ts` ONLY
- post: `ink.ts`, `Bridge.tsx`, `lensblur.ts` ONLY
Write `scripts/merge_sandboxes.py` to: (1) back up main to `backup/<name>_<timestamp>/`, (2) copy ONLY each sandbox's owned files into main, (3) run `npx tsc --noEmit` checking zero TypeScript errors, (4) re-sync main back to all 5 sandboxes before the next round. Reminder: scratch files inside `out/` must end in `.txt`, NEVER `.ts` (or they break `tsc`).
```
- **中文翻譯**：
```text
為專案【專案名】建置 5 沙盒平行開發流程與嚴格檔案所有權（cam／world／mat／char／post 各自只能改自己擁有的檔案）。撰寫 `scripts/merge_sandboxes.py`：(1) 先備份主版至 `backup/`、(2) 僅複製各沙盒專屬檔案回主版、(3) 跑 `npx tsc --noEmit` 確認零型別錯誤、(4) 將合併後主版同步回全部 5 個沙盒進入下一輪。注意：`out/` 內暫存檔一律用 `.txt` 絕不用 `.ts`（會弄壞 `tsc`）。
```
- **為什麼專業**：Mr omi 實測「多個 AI 同時改同一個專案一定會互相弄壞，不只分工更要分檔案」，這套沙盒合併機制徹底防撞。
- **填空位置**：`【PROJECT_NAME】`。
- **不合格寫法舉例**：`開四個 AI 同時直接修改主資料夾裡的程式碼`（必互相覆蓋、編譯爆紅）。
- **正確寫法對照**：獨立沙盒＋白名單所有權＋自動備份合併＋`tsc` 驗收＋全沙盒回同步。

### #42 並排對照聯絡表（SBS）生成器（`sbs_sheet.py`）
- **適用情境**：每一輪改完程式碼，把「我方靜格」跟「參考風格幀」拼在同一張圖左右並排，一眼抓出細微落差。
- **英文提示詞（可直接複製）**：
```text
Run/generate `scripts/sbs_sheet.py` to stitch a clean side-by-side comparison sheet `out/【PROJECT】/sbs_round【N】.jpg` pairing our rendered stills 【OURS_IMAGES】 on the LEFT with matching-shot-type reference frames 【REF_IMAGES】 on the RIGHT (matched resolution, crisp yellow frame-number labels in top-left corner). Keep each review batch to 1–3 high-clarity images so the verifier AI catches micro defects (ink thickness, shadow hue, silhouette readability).
```
- **中文翻譯**：
```text
執行／產出 `scripts/sbs_sheet.py` 拼出乾淨並排對照圖 `out/【專案】/sbs_round【輪數】.jpg`，左側放我方靜格【我方圖】、右側放同景別參考風格幀【參考圖】（統一解析度、左上角黃字標幀號）。每次送審限制 1–3 張高清晰對照圖，讓審圖 AI 精準抓出墨線粗細、陰影色相與剪影瑕疵。
```
- **為什麼專業**：一次丟 50 張圖給 AI 看它一定會糊弄過關；1–3 張高解析左右並排對照圖才能逼出 100% 精準毒舌的修復單。
- **填空位置**：`【PROJECT】`、`【N】`、`【OURS_IMAGES】`、`【REF_IMAGES】`。
- **不合格寫法舉例**：`只看自己的圖覺得好像還不錯就定案`（沒有右邊參考圖對照，永遠看不出自己暗了兩檔）。
- **正確寫法對照**：同景別左右並排＋左上黃字幀號＋每批 1–3 張毒舌送審。

### #43 易讀性 8 大致命陷阱自動化與視覺審查提示詞
- **適用情境**：最終算圖前必跑的「防笑場／防誤解」總排查，一次掃完所有程式動畫最容易踩的雷。
- **英文提示詞（可直接複製）**：
```text
Inspect every keyframe still of 【PROJECT_NAME】 strictly against the 8 proven Readability Traps from SKILL.md:
1) Swing/hanging trap: any rope/string prop must use clear double-rope & frame geometry (NEVER a single line behind a neck).
2) <2 m lens collision: zero props/flotsam closer than 2 m turning into edge blobs.
3) Edge-clipped foliage: zero unrecognizable "green balls" cut by frame border.
4) Historical flag/symbol accuracy: zero accidental modern/foreign flag lookalikes.
5) Unreadable backlit signs: all painted signs use `unlit` material.
6) Picture-frame rim glow: golden rim strictly inner head/torso only.
7) Chest-slicing railings: lens raised ~2.5 m so rails cross legs, not chests.
8) Static holds >=12 f: every hold creeps 0.15–0.35%/f.
Report PASS or exact frame number + fix for each trap.
```
- **中文翻譯**：
```text
對【專案名】全部關鍵靜格逐一排查 `SKILL.md` 實戰驗證的 8 大易讀性陷阱：
1) 單繩誤看成上吊（必雙繩＋清晰框架）、2) 道具距鏡頭 <2m 切邊變色塊、3) 切邊灌木像不明綠球、4) 旗幟誤撞現代他國國旗、5) 告示牌背光變灰（必設 unlit）、6) 金光外擴把帽子變相框（僅內緣）、7) 欄杆切胸（機位抬高 ~2.5m 改切腿）、8) 連續 ≥12 幀靜止凍結（必緩推）。逐項回報 PASS 或精確幀號修法。
```
- **為什麼專業**：這 8 條全都是實戰算圖真實踩過並被審圖官當場抓包的致命坑，跑一次就能避掉 95% 尷尬返工。
- **填空位置**：`【PROJECT_NAME】`。
- **不合格寫法舉例**：`只檢查程式有沒有報錯就開始算 2K`（程式沒錯但畫面出現單繩秋千或欄杆切脖子）。
- **正確寫法對照**：8 大視覺陷阱逐項打勾清零後才准進入 2K 算圖。

### #44 程式合成音效＋原創配樂事件表生成器（`audio/cues.md` & `sfx.py`）
- **適用情境**：不用花錢買音效包、不怕 Content ID 版權聲明，直接用 Python DSP 程式合成精準對齊每一幀的 SFX 與原創配樂。
- **英文提示詞（可直接複製）**：
```text
Using locked word/beat timings from `words.json` and `story.ts` (duration 【EXACT_SECONDS】 s, 48 kHz stereo 24-bit), generate `audio/cues.md` and `audio/timeline.py` for 【PROJECT_NAME】.
Requirements:
- Map EVERY visual action (footsteps, impacts, whooshes, pops, splashes, wooden/metal creaks, ambient space) to exact millisecond cues landing 0–2 frames with the visual hit.
- Synthesize clean royalty-free SFX via Python DSP (`dsp.py` / `sfx_gen.py`) OR use 100% verified CC0 recordings logged in `assets/sound/LICENSES.md`.
- Compose an original loop-free underscore (`music.py`) with explicit section drops (hard silence at flash cut & dramatic dropout so the twist lands cleanly).
```
- **中文翻譯**：
```text
依據鎖死的 `words.json` 與 `story.ts`（精確時長【精確秒數】秒、48 kHz 立體聲 24-bit），為【專案名】產出 `audio/cues.md` 與 `audio/timeline.py`：
- 將每一個畫面動作（腳步、撞擊、轉場風聲、水花、木鐵吱呀、空間環境音）對齊至精確毫秒並與畫面誤差 ≤2 幀。
- 以 Python DSP（`dsp.py`／`sfx_gen.py`）合成零版權音效，或採用 100% 已登錄 `LICENSES.md` 的 CC0 實錄音檔。
- 撰寫無版權原創配樂（`music.py`），並在白閃與懸念停頓點設乾脆靜音斷點讓反轉重擊落地。
```
- **為什麼專業**：100% 程式合成＋CC0 實錄音檔＝零版權聲明、零月費，而且每個音效都跟畫面精確到毫秒。
- **填空位置**：`【EXACT_SECONDS】`、`【PROJECT_NAME】`。
- **不合格寫法舉例**：`整支片只鋪一首從頭放到尾不變音量的罐頭音樂、零動作音效`（畫面會像無聲默片一樣乾癟）。
- **正確寫法對照**：逐動作毫秒配 SFX＋原創分段配樂＋高潮前乾脆斷點靜音。

### #45 語音觸發音樂避讓＋響度母帶混音器（`audio/mix.py`）
- **適用情境**：把人聲、原創配樂與音效分軌混成廣播級 -15 LUFS、真峰值 ≤ -1.2 dBTP、人聲永遠最清晰的成片音軌。
- **英文提示詞（可直接複製）**：
```text
Configure `audio/mix.py` to master `mix.wav` (48 kHz, stereo, 24-bit, exact duration 【EXACT_SECONDS】 s) plus pre-limiter stems (`stem_voice.wav`, `stem_music.wav`, `stem_sfx.wav`):
- Standard balance: voice unchanged, music baseline +3 dB relative to quiet bed (targeting -9.5 to -10.5 LU below voice per section after ducking), SFX -6 dB.
- Precision Ducking keyed strictly to `words.json` speech spans (NOT noisy audio threshold): depth `-3.0 dB`, `pre = 0.08 s`, `post = 0.12 s`, `attack = 0.07 s`, `release = 0.45 s`.
- Master normalization: **-15.0 LUFS integrated** (within YouTube -14 to -15 LUFS sweet spot), 4x-oversampled look-ahead limiter ceiling **-1.2 dBTP** (strictly <= -1.0 dBTP).
```
- **中文翻譯**：
```text
設定 `audio/mix.py` 輸出 48 kHz 立體聲 24-bit（精確【精確秒數】秒）之 `mix.wav` 與三條分軌（`stem_voice/music/sfx.wav`）：
- 標準平衡：人聲不變、音樂避讓後維持在人聲下 -9.5 至 -10.5 LU（+3 dB 標準）、音效 -6 dB。
- 精準避讓（Ducking）：直接以 `words.json` 說話區間觸發（不用容易誤判的音量門檻），深度 `-3.0 dB`、提前 `0.08s`、延後 `0.12s`、起音 `0.07s`、釋放 `0.45s`。
- 總母帶：**-15.0 LUFS**、4 倍過採樣前瞻限制器上限 **-1.2 dBTP**（嚴格 ≤ -1.0 dBTP）。
```
- **為什麼專業**：直接用 `words.json` 驅動音樂避讓，人聲還沒開口前 80ms 音樂就絲滑讓位、講完後 450ms 自然回升，完全不蓋過人聲又留存三條分軌供 24 國多音軌配音直接抽換人聲！
- **填空位置**：`【EXACT_SECONDS】`。
- **不合格寫法舉例**：`把音樂跟人聲直接疊一起拉個大概音量輸出`（要嘛蓋過人聲、要嘛爆音破表）。
- **正確寫法對照**：`words.json` 精準避讓 -3.0 dB＋-15 LUFS＋-1.2 dBTP 限制器＋保留三條分軌。

### #46 2K 算圖封裝與 `short_qa.py` 全幀防穿幫總檢核
- **適用情境**：正式渲染最終 1440×2560（2K）成片、用 FFmpeg 正確封裝音軌，並用自動化腳本逐幀掃描全片零瑕疵。
- **英文提示詞（可直接複製）**：
```text
Generate the final 2K render, audio mux, and automated frame-by-frame QA shell pipeline for composition 【COMP_NAME】 in project 【PROJECT_NAME】:
1) Verify `REMOTION_TMP` points to a large drive with >=30 GB free.
2) Render 2K vertical (1440x2560): `npx remotion render src/index.ts 【COMP_NAME】 out/【PROJECT_NAME】/video.mp4 --codec h264 --crf 16 --scale 1.3333` (~4 fps, ~10 min for 67 s).
3) Mux audio explicitly skipping Remotion's silent track: `ffmpeg -y -i out/【PROJECT_NAME】/video.mp4 -i audio/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k out/【PROJECT_NAME】/final_2k.mp4`.
4) Run `python3 scripts/short_qa.py out/【PROJECT_NAME】/final_2k.mp4 out/【PROJECT_NAME】/qa shots.json` checking EVERY frame for: black frames (mean <0.04), unplanned white frames (>0.93), frozen spans (>=12 f with diff <0.02), unplanned pop spikes (>3x local median), loudness, and 60-frame sheets. PASS only at 0 defects.
```
- **中文翻譯**：
```text
為專案【專案名】的合成【合成名】產出最終 2K 算圖、音軌封裝與逐幀 QA 指令管線：
1) 確認 `REMOTION_TMP` 指向剩餘 ≥30 GB 之大硬碟。
2) 2K 豎屏算圖（1440×2560）：`npx remotion render ... --codec h264 --crf 16 --scale 1.3333`（約 4 fps，67 秒約 10 分鐘）。
3) 用 FFmpeg `-map 0:v:0 -map 1:a:0` 正確覆寫 Remotion 內建靜音軌並封裝 192k AAC。
4) 執行 `short_qa.py` 逐幀掃描全片：黑幀（<0.04）、意外白幀（>0.93）、凍結段（≥12 幀 diff <0.02）、突跳幀（>3 倍局部中位）、響度與每 2 秒 60 格聯絡表；0 瑕疵才放行。
```
- **為什麼專業**：直接堵死 Remotion 新手兩大坑——「忘記 `-map 0:v:0 -map 1:a:0` 結果成片沒聲音」與「漏掉 1 幀黑屏直接上傳被觀眾罵翻」。
- **填空位置**：`【COMP_NAME】`、`【PROJECT_NAME】`。
- **不合格寫法舉例**：`算完直接上傳，沒跑黑幀／凍結幀掃描`（2,000 幀裡藏 1 幀黑屏肉眼根本看不見）。
- **正確寫法對照**：2K CRF 16＋`-map 0:v:0 -map 1:a:0`＋`short_qa.py` 全幀自動化驗收。

### #47 進階分支：Blender 真 3D 紀錄片長片＋2D 數據圖表混剪（整合來源 #55 `oiVnIoRoDV0`）
- **適用情境**：要做 8–15 分鐘高單價長片（如商業崩盤、世界局勢、人口／經濟紀錄片），用免費 Blender 3D 場景搭配乾淨 2D 數據圖表。
- **英文提示詞（可直接複製）**：
```text
Design a headless Blender Python (bpy) + 2D chart hybrid workflow for a 【DURATION_MIN】-minute 3D documentary about 【DOCUMENTARY_TOPIC】 (100% free local stack: Blender + Poly Haven CC0 textures + free downloaded models).
Rules (from source #55):
1) NEVER let AI build complex realistic hero models from scratch cubes (looks fake/AI); download verified CC0/CC-BY real 3D assets and log every licence in `notes/credits.md`.
2) Fix default "AI 3D fake look": real-world scale, micro surface wear/imperfections, weak natural directional lighting (avoid flat over-lit studio glare), cinematic 35mm/50mm framing, subtle lens distortion.
3) Pair 3D diorama scenes cleanly with hard-coded 2D animated data chart templates (bar, line, map comparison) timed strictly to `words.json`.
```
- **中文翻譯**：
```text
為【時長】分鐘主題【紀錄片主題】設計無頭 Blender Python（bpy）＋2D 數據圖表混剪流程（100% 免費本機組合：Blender＋Poly Haven CC0 材質＋免費模型）：
1) 嚴禁叫 AI 用方塊硬拼寫實主體模型（一看就假）；改下載已查核 CC0／CC-BY 真實 3D 模型並全數登錄 `notes/credits.md`。
2) 修正「AI 3D 塑膠假感」：真實物理比例、表面微磨損、克制弱自然光（避開過亮平光）、35mm／50mm 電影構圖與微鏡頭畸變。
3) 將 3D 沙盤場景與寫死的 2D 數據圖表範本（長條／折線／地圖對比）精準對齊 `words.json` 交錯剪輯。
```
- **為什麼專業**：把 3D 卡通短片技術升級成高單價長片紀錄片武器，直接幫英文商業頻道與中文時事頻道做出百萬訂閱級視覺質感且 0 AI 影片點數消耗。
- **填空位置**：`【DURATION_MIN】`、`【DOCUMENTARY_TOPIC】`。
- **不合格寫法舉例**：`叫 AI 用 Python 程式碼硬刻一台寫實飛機跟整座城市`（必變成醜陋多邊形塑膠模型）。
- **正確寫法對照**：下載真實 CC0 模型＋微磨損弱自然光＋2D 數據圖表精準對拍。

### #48 進階分支：Blender＋開源 Kimodo 動作生成（一句話驅動 3D 角色跑跳）
- **適用情境**：在免費 Blender 場景裡讓 3D 角色做出自然奔跑、驚慌、指著喊叫等全身動作，不用花錢買動作捕捉設備。
- **英文提示詞（可直接複製）**：
```text
Integrate the open-source NVIDIA Kimodo text-to-motion model (`https://github.com/nv-tlabs/kimodo`, free local open-source) with headless Blender Python for shot 【SHOT_ID】 where character 【CHAR_NAME】 performs 【ACTION_SENTENCE: e.g. "An agitated manager gestures sharply and steps back in shock"】.
Workflow:
1) Generate skeletal motion sequence from the single clear action sentence.
2) Retarget cleanly onto our verified free base rig inside Blender, checking foot-ground contact (zero floor clipping or floating).
3) Render a low-res **clay render** (grey matcap preview) first to verify timing & silhouette against our beat sheet BEFORE any texture/lighting render.
```
- **中文翻譯**：
```text
整合開源免費 NVIDIA Kimodo 文字轉動作模型（`github.com/nv-tlabs/kimodo`）與無頭 Blender Python，為鏡頭【鏡頭編號】角色【角色名】生成動作【動作英文描述句】：
1) 由單句精確動作描述產出骨架動作序列。
2) 乾淨重定向至本機免費基礎骨架，檢核腳底著地（零穿地、零懸浮）。
3) 必先算低解析度「灰模白模預覽（Clay Render）」確認節奏與剪影完全對拍，才進貼圖燈光算圖。
```
- **為什麼專業**：吸收來源 #52 與 #54 精華——用開源 Kimodo 一句話就能讓免費 3D 角色流暢演出複雜肢體戲，且強制「灰模先行」省掉 90% 無效算圖。
- **填空位置**：`【SHOT_ID】`、`【CHAR_NAME】`、`【ACTION_SENTENCE】`。
- **不合格寫法舉例**：`用程式硬算 sin/cos 手動旋轉 20 個關節讓 3D 人跑步`（動作必像生鏽機器人）。
- **正確寫法對照**：開源 Kimodo 文字轉骨架動作＋腳底接觸檢核＋灰模先驗節奏。

### #49 進階分支：Blender 無頭多代理共享 GPU 鎖與寫實除噪防閃爍規範（整合來源 #53）
- **適用情境**：本機同時派 2–4 個免費外部 AI 代理跑無頭 Blender 算圖時，防止顯存爆掉當機與寫實 Cycles 畫面閃爍／噪斑。
- **英文提示詞（可直接複製）**：
```text
Enforce the multi-agent Blender stability & clean-render rules (from `ai-film-scene-recreation` templates/agent_rules.md & docs/06_film_look.md) for project 【PROJECT_NAME】:
1) Shared GPU/RAM Lock: before any GPU render/bake (>6 GB RAM), exclusively create `logs/gpu.lock` (wait 20 s & retry if busy; stale after 20 min; ALWAYS delete on exit or error). Never hold lock while thinking/editing.
2) Clean Cycles Render: adaptive threshold ~0.01, albedo + normal denoiser passes, animated seed, indirect clamp, motion blur ON, zero denoiser blotches / waxy skin / fireflies.
3) Mandatory Gate: run a 2-second hardest-close-up flicker test + 1-still-per-second reference sheet + clay cut BEFORE full local render (note: cloud GPU rentals are PAID — do NOT use paid cloud GPUs; render locally in batches).
4) Log every run in `logs/render_log.csv`.
```
- **中文翻譯**：
```text
為專案【專案名】落實多代理 Blender 穩定與無閃爍算圖鐵律（整合來源 #53）：
1) 共享 GPU／RAM 鎖：任何 GPU 算圖／烘焙（>6 GB RAM）前排他建立 `logs/gpu.lock`（忙碌等 20 秒重試、逾 20 分鐘視同過期、結束或報錯必刪），思考與寫碼時絕不佔鎖。
2) 乾淨 Cycles 算圖：自適應門檻 ~0.01、除噪帶 albedo＋normal 通道、動態種子、間接光箝制、開動態模糊，零除噪斑塊、零蠟像皮膚、零螢火蟲白點。
3) 強制閘門：本機算全片前必跑「最難特寫 2 秒防閃爍測試＋灰模全片＋每秒 1 張最終靜格」（註：雲端租 GPU 屬付費項目一律不買，改本機分批免費算圖）。
4) 每次算圖寫入 `logs/render_log.csv`。
```
- **為什麼專業**：直接把 4 代理平行建 3D 大場面的工業級鎖檔防崩潰與零閃爍標準，完整移植到 $0 本機免費流程。
- **填空位置**：`【PROJECT_NAME】`。
- **不合格寫法舉例**：`四個代理同時啟動 Blender Cycles 算圖`（顯卡瞬間 OOM 藍屏當機）。
- **正確寫法對照**：`logs/gpu.lock` 排他鎖＋2 秒特寫防閃爍測試＋灰模與靜格過關才分批本機算全片。

### #50 程式寫動畫「3D 封面靜格一鍵直出」（零文字高 CTR 封面）
- **適用情境**：影片算完直接從同一個 Three.js／Blender 場景裡擺一個專屬「封面誇張特寫機位」，0 成本直出與正片 100% 同風格的零文字 1280×720 封面底圖（借鑑來源 #55 封面技巧）。
- **英文提示詞（可直接複製）**：
```text
Add a dedicated `ThumbShot` camera preset in `story.ts` (1280x720 16:9 for long-form, or 1080x1920 9:16 for Shorts) to render a 100%-style-matched ZERO-TEXT thumbnail base directly from our Three.js/Blender scene 【PROJECT_NAME】:
- Position hero character at X=66% right side with oversized expressive face (face width >=350 px at 720p) displaying peak emotion 【PEAK_EMOTION】 and holding single focal prop 【FOCAL_PROP_BLANK】.
- Keep left X=4%–38% clean blurred background negative space (`cInf = 16 px`) for post-production bold text in Step 11, and bottom-right 180x60 px zone completely empty.
- Boost hero key light +15% and rim contrast cleanly so it pops at 168x94 px mobile size with ZERO in-scene text.
```
- **中文翻譯**：
```text
在 `story.ts` 新增專屬 `ThumbShot` 封面機位（長片 1280×720 或 Shorts 1080×1920），直接從同一個 Three.js／Blender 場景【專案名】直出與正片 100% 同風格的「零文字封面底圖」：
- 主角居右 X=66%、大臉特寫（720p 下臉寬 ≥350px）呈巔峰情緒【巔峰情緒】並持單一空白焦點道具【空白道具】。
- 左側 X=4%–38% 留乾淨虛化負空間（`cInf = 16 px`）給封面後製壓大字（見配套倉庫 [https://github.com/songtengzheng-debug/YT-](https://github.com/songtengzheng-debug/YT-)）；右下角 180×60px 完全淨空。
- 主角主光提亮 +15% 強化輪廓對比，縮至 168×94px 手機小圖一眼爆衝且畫面零文字。
```
- **為什麼專業**：不用另外叫 AI 生圖碰運氣怕撞風格或變臉——直接從 3D 場景轉個鏡頭 5 秒就出完 100% 同臉同畫風的零文字封面底圖！
- **填空位置**：`【PROJECT_NAME】`、`【PEAK_EMOTION】`、`【FOCAL_PROP_BLANK】`。
- **不合格寫法舉例**：`隨便從正片截一張遠景小人畫面當封面`（人臉太小、無留白、CTR 必低於 2%）。
- **正確寫法對照**：專屬 `ThumbShot` 機位＋臉寬 ≥350px＋左側 34% 虛化留白＋零文字交封面後製壓大字。

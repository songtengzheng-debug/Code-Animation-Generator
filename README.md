# 程式動畫生成｜用程式做 3D 卡通短片（three.js＋Remotion）

用程式碼寫出 3D 卡通短片：先把參考片量成數字，再寫自己的原創故事，最後逐格對照品管。

## 這套能做什麼

- 用 **Three.js＋Remotion** 做出「2D 豆頭角色站在彩色 3D 世界」的短片，畫面參數全部用 30 fps 實測數字寫死。
- 提供完整製作手冊 [`SKILL.md`](SKILL.md)，含 **50 個可直接複製的專業提示詞**（量測、分鏡、角色、後製、混音、品管、Blender 進階分支）。
- 附 [`tools/hook_metrics.py`](tools/hook_metrics.py)：先下載參考片，再以每秒 30 張做客觀數字量測，給風格手冊步驟使用。
- 附 [`reference/專業小抄_配色角度焦段光線.md`](reference/專業小抄_配色角度焦段光線.md)：依情緒整行抄配色、焦段、機位與光線。
- 教學來源與授權整理在 [`reference/來源與授權.md`](reference/來源與授權.md)；本倉庫只放連結，不收錄影片逐字稿或參考幀。

## 免費安裝

需要 Node.js 18+、Python 3.10+、FFmpeg。全部走免費工具；付費社群、雲端 GPU、付費 AI 帳號一律不使用。

```bash
# 1. 確認基礎工具
node -v && python3 --version && ffmpeg -version

# 2. 下載免費 MIT 技能範本（可當起手專案）
git clone https://github.com/mromidev/claude-animated-shorts.git ~/cartoon-3d-skill

# 3. 建立 Remotion + Three.js 專案
mkdir -p ~/my-cartoon-short && cd ~/my-cartoon-short
npm init -y
npm install remotion @remotion/cli @remotion/three three @types/three react react-dom

# 4. 量測工具依賴
pip install numpy pillow opencv-python-headless yt-dlp

# 5. 把 Remotion 暫存改到大容量硬碟，避免系統碟被塞滿
export REMOTION_TMP="/big-drive/remotion-tmp"
export TEMP="$REMOTION_TMP"
export TMP="$REMOTION_TMP"
mkdir -p "$REMOTION_TMP"
```

**Remotion 授權**：個人與 3 人以下公司免費；超過 3 人的公司需另購商業授權。使用前請看 [remotion.dev/license](https://www.remotion.dev/license)。

## 怎麼用

1. **先下載參考片**：只在本機私下研究，禁止上傳、轉發，也禁止抄對方故事、角色或鏡頭。
2. **每秒 30 張量測，寫風格手冊**：用 `python3 tools/hook_metrics.py` 與抽幀聯絡表，把墨線、景深、運鏡、角色比例、光線、材質、調色寫成數字，不寫形容詞。
3. **自己的原創故事**：用查證過的真實奇聞／歷史／科學故事，加上一個日常生活類比。
4. **分鏡**：把鏡頭、運鏡、景深、前景遮擋寫進 `story.ts`，並對齊配音逐字時間軸。
5. **靜格對照**：先出 0.5 倍靜格，再做「我方｜參考」並排圖，逐項打分、只重修沒過的檔案。
6. **渲染與混音**：2K 算圖後封裝音軌，響度鎖在 -14 至 -15 LUFS。
7. **逐格品管**：掃描黑幀、意外白幀、凍結段、突跳幀與響度，0 錯誤才進入封面與上架。

詳細步驟、黃金數值與 50 個提示詞都在 [`SKILL.md`](SKILL.md)。

## 禁止事項

**舊式簡陋 HTML／SVG／GSAP 程式火柴人一律禁止。** 要用程式寫動畫，只能走本手冊的 Three.js＋Remotion（或 Blender 真 3D）做法。

## 配套倉庫

選題、劇本、配音、剪輯、封面、上傳與營利檢查，見配套流程：

[https://github.com/songtengzheng-debug/YT-](https://github.com/songtengzheng-debug/YT-)

該倉庫將更名為 `AI-Video-Auto-Pipeline-Image-Video-Voice-Edit`；GitHub 會自動轉址。

## 授權

本倉庫以 [MIT License](LICENSE) 釋出。第三方教學、開源倉庫與 Remotion 授權見 [`reference/來源與授權.md`](reference/來源與授權.md)。

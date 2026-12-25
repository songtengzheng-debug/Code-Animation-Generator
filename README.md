# 程式動畫生成｜用程式做 3D 卡通短片（three.js＋Remotion）

用程式碼寫出 3D 卡通短片：先量參考片的真實數字，再寫自己的原創故事，不再靠感覺猜畫面。

## 這個倉庫做什麼

這是一套免費、可照做的程式動畫製作手冊。主力路線是 **three.js＋Remotion**：2D 豆頭角色站在有黑墨線、有景深、有暖光的彩色 3D 世界裡。進階路線可用 Blender 做真 3D。每一個視覺與聲音參數都用每秒 30 張的實測數字寫死。

## 功能

- 主技能手冊 `SKILL.md`：11 階段流水線、實測黃金數值、50 個可直接複製的專業提示詞
- `tools/hook_metrics.py`：先下載參考片，再以 30 fps 量測客觀數字，供撰寫風格手冊使用
- `reference/專業小抄_配色角度焦段光線.md`：依情緒整行照抄配色、焦段、機位與光線
- `reference/來源與授權.md`：6 支教學影片與免費 GitHub 倉庫的連結、授權，以及付費項目說明
- 多代理分檔：鏡頭、世界、材質、角色、後製各自鎖檔，避免互相覆蓋
- 靜格並排對照與逐格品管：先過 0.5 倍靜格，再算 2K 成片

## 硬性規定

**禁止使用簡陋的 HTML／SVG／GSAP 火柴人動畫。** 那種畫面完全不能看。程式寫動畫只走本手冊的 three.js＋Remotion（或進階 Blender）路線。

參考片只供本機私下拆解風格數字。嚴禁上傳、公開、轉發，也嚴禁抄襲對方的故事、角色或鏡頭。本倉庫不收錄影片逐字稿或參考畫面，請自行打開下方連結觀看。

## 免費安裝

需要 Node.js 18+、Python 3.10+、FFmpeg。全部使用免費工具。

```bash
# 1. 確認基礎工具
node -v && python3 --version && ffmpeg -version

# 2. 下載免費 MIT 技能倉庫（可當專案起手範本）
git clone https://github.com/mromidev/claude-animated-shorts.git ~/cartoon-3d-skill

# 3. 建立 Remotion + Three.js 專案
mkdir -p ~/my-cartoon-short && cd ~/my-cartoon-short
npm init -y
npm install remotion @remotion/cli @remotion/three three @types/three react react-dom

# 4. 量測工具依賴
pip install numpy pillow opencv-python-headless yt-dlp

# 5. 把 Remotion 暫存改到大容量硬碟，避免系統碟被塞爆
export REMOTION_TMP="$HOME/remotion-tmp"
export TEMP="$REMOTION_TMP"
export TMP="$REMOTION_TMP"
mkdir -p "$REMOTION_TMP"
```

Remotion 對**個人與 3 人以下公司免費**。超過 3 人的公司需購買商業授權，使用前請確認 [remotion.dev/license](https://www.remotion.dev/license)。

付費項目（Skool 社群、雲端租 GPU、付費 AI 帳號）本套一律不使用。

## 怎麼用

照這個順序做，不要跳步：

1. **先下載參考片**：把約 20 支同風格短片下載到本機，只做私下研究。
2. **每秒 30 張量測寫風格手冊**：執行 `python3 tools/hook_metrics.py <影片或網址> --out ./analysis_out`，再用 `SKILL.md` 的量測提示詞寫出只含數字的風格手冊。
3. **自己的原創故事**：寫 55–70 秒、有因果的真實奇聞或科普故事，加上一個日常生活類比。
4. **分鏡**：把配音時間軸鎖進 `story.ts`，鏡頭、景深、前景道具一次寫清楚。
5. **靜格對照**：先算 0.5 倍靜格，和參考風格幀左右並排，逐項打分並依幀號修復。
6. **渲染與混音**：靜格過關後再算 2K，用 FFmpeg 封裝人聲、配樂與音效。
7. **逐格品管**：掃描黑幀、意外白幀、凍結段、突跳幀與響度，0 錯誤才算完成。

詳細參數、提示詞與不合格時只重做哪一塊，全部寫在 [`SKILL.md`](SKILL.md)。

## 配套倉庫

選題、劇本、配音、字幕、標題封面、上傳與營利檢查，見配套倉庫：

[https://github.com/songtengzheng-debug/YT-](https://github.com/songtengzheng-debug/YT-)

該倉庫將更名為 `AI-Video-Auto-Pipeline-Image-Video-Voice-Edit`。舊網址會由 GitHub 自動轉址。

## 授權

本倉庫以 [MIT License](LICENSE) 釋出，著作權人為 `songtengzheng-debug`。

第三方教學、開源倉庫與 Remotion 授權見 [`reference/來源與授權.md`](reference/來源與授權.md)。

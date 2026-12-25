#!/usr/bin/env python3
"""
hook_metrics.py — 免費 30 fps（每 33.3 ms）爆點客觀數字量測工具（程式動畫風格手冊步驟專用）

用途：
  1. 若輸入為網址（YouTube 等），先用 yt-dlp 下載最高畫質原始幀率 MP4、完整資訊 JSON 與字幕到本地資料夾
     （僅供個人離線研究，嚴禁二次上傳，分析完畢請刪除原檔）。
  2. 用 ffprobe 記錄原始解析度、原始幀率（FPS）、片長與音軌，驗證檔案完整（非殘檔、有音軌、時長吻合）。
  3. 用 ffmpeg 均勻抽樣成 30 fps（每 1/30 秒 = 33.33 ms 一幀，t = n/30 s；若原片為 24/25 fps 會標註重複幀）。
  4. 逐幀計算客觀視覺與音訊數值，輸出：
     - per_frame_30fps.csv（每幀一行，所有數字一目了然）
     - top_hooks_summary.txt（繁體中文白話爆點摘要，列出符合數字門檻的爆點時間點）

免費環境需求：
  必備：ffmpeg, ffprobe, yt-dlp, python3, numpy, pillow
  選配（強烈建議，啟用精確 Farneback 光流與 Haar 人臉框偵測）：opencv-python-headless
  安裝指令：pip install numpy pillow opencv-python-headless yt-dlp

使用方式：
  python3 hook_metrics.py "https://www.youtube.com/watch?v=影片ID" --out ./analysis_out
  python3 hook_metrics.py ./local_video.mp4 --out ./analysis_out
"""

import argparse
import csv
import json
import math
import os
import shutil
import statistics
import subprocess
import sys
import wave
from pathlib import Path

try:
    import numpy as np
except ImportError:
    sys.exit("缺少 numpy，請先執行：pip install numpy pillow opencv-python-headless")

try:
    import cv2
    HAS_CV2 = True
except ImportError:
    HAS_CV2 = False
    try:
        from PIL import Image
    except ImportError:
        sys.exit("缺少 opencv-python 或 Pillow，請執行：pip install pillow opencv-python-headless")


# ===== 99 分客觀爆點數字門檻（不憑感覺，全看數字）=====
THRESHOLDS = {
    "scene_cut_score": 0.35,       # 畫面變化分數 >= 0.35 判定為切鏡（0~1）
    "luma_jump": 25.0,             # 相鄰幀亮度突變 >= 25（0~255，約 10% 亮度跳動）
    "sat_jump": 22.0,              # 相鄰幀飽和度突變 >= 22（0~255）
    "hue_shift_deg": 25.0,         # 主色相偏移 >= 25 度
    "motion_spike_mult": 2.5,      # 動態速度 >= 全片中位數的 2.5 倍
    "audio_jump_db": 6.0,          # 100ms（3幀）內音量突升 >= +6.0 dB
    "audio_peak_hot_db": -6.0,     # 單幀瞬時峰值 >= -6.0 dBFS（重音／爆點音效）
    "face_closeup_pct": 12.0,      # 人臉面積佔比 >= 12%（強情緒近景／特寫）
    "fast_cut_shot_s": 2.0,        # 單鏡長度 <= 2.0 秒（高張力快剪）
    "speech_rms_db": -32.0,        # 33.3ms 音訊 RMS >= -32 dBFS 視為有人聲／有效主聲
}


def run_cmd(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"指令失敗: {' '.join(cmd)}\n{r.stderr[:800]}")
    return r


def download_video(url: str, out_dir: Path):
    """第一步：用 yt-dlp 下載最高畫質原始幀率 MP4＋說明JSON＋字幕"""
    dl_dir = out_dir / "downloaded_private_study"
    dl_dir.mkdir(parents=True, exist_ok=True)
    tpl = str(dl_dir / "%(id)s.%(ext)s")
    cmd = [
        "yt-dlp",
        "-f", "bv*+ba/b",
        "--merge-output-format", "mp4",
        "--write-info-json",
        "--write-subs",
        "--write-auto-subs",
        "--sub-langs", "en,zh-Hant,zh-Hans,zh",
        "-o", tpl,
        url,
    ]
    print("[1/5] 正在用 yt-dlp 下載原始最高畫質影片到本地（僅供個人研究，嚴禁二次上傳）...")
    run_cmd(cmd, check=True)
    mp4s = sorted(dl_dir.glob("*.mp4"))
    if not mp4s:
        raise RuntimeError("下載完成但找不到 .mp4 檔案，請檢查網址或網路。")
    mp4_path = mp4s[0]
    info_json = {}
    jsons = sorted(dl_dir.glob("*.info.json"))
    if jsons:
        info_json = json.loads(jsons[0].read_text(encoding="utf-8", errors="replace"))
    return mp4_path, info_json


def probe_and_verify(video_path: Path, expected_duration=None) -> dict:
    """第二步：用 ffprobe 記錄原始 FPS／解析度並驗證檔案完整"""
    if not video_path.exists() or video_path.stat().st_size < 4096:
        raise RuntimeError(f"影片檔案不存在或過小（疑似殘檔）：{video_path}")
    r = run_cmd([
        "ffprobe", "-v", "error",
        "-show_format", "-show_streams",
        "-of", "json", str(video_path)
    ])
    meta = json.loads(r.stdout)
    streams = meta.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not v_stream:
        raise RuntimeError("驗證失敗：找不到視訊軌！")
    if not a_stream:
        print("[警告] 影片沒有音訊軌，音訊欄位將填入 -90 dBFS。")

    fps_str = v_stream.get("avg_frame_rate") or v_stream.get("r_frame_rate") or "30/1"
    num, den = fps_str.split("/") if "/" in fps_str else (fps_str, "1")
    src_fps = float(num) / float(den) if float(den) != 0 else 30.0
    duration = float(meta.get("format", {}).get("duration") or v_stream.get("duration") or 0.0)
    width = int(v_stream.get("width") or 0)
    height = int(v_stream.get("height") or 0)

    if duration <= 0.1:
        raise RuntimeError("驗證失敗：片長異常（<=0.1秒），檔案可能未下載完整。")
    if expected_duration and abs(duration - expected_duration) > max(2.0, expected_duration * 0.05):
        print(f"[警告] 下載片長 ({duration:.2f}s) 與原始資訊 ({expected_duration:.2f}s) 有差異，請確認是否為殘檔。")

    dup_note = ""
    if src_fps < 29.5:
        dup_note = f"注意：原片幀率為 {src_fps:.2f} fps（低於 30 fps），ffmpeg fps=30 會在部分位置複製相鄰幀以對齊每 33.3 ms 時間點。"

    return {
        "width": width,
        "height": height,
        "src_fps": round(src_fps, 3),
        "duration_s": round(duration, 3),
        "has_audio": a_stream is not None,
        "size_bytes": video_path.stat().st_size,
        "dup_note": dup_note,
    }


def estimate_color_temp_k(r_mean: float, g_mean: float, b_mean: float) -> float:
    """用 McCamy 公式從平均 RGB 估算色溫（Kelvin, 2000K–10000K）"""
    r, g, b = r_mean / 255.0, g_mean / 255.0, b_mean / 255.0
    X = 0.4124 * r + 0.3576 * g + 0.1805 * b
    Y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    Z = 0.0193 * r + 0.1192 * g + 0.9505 * b
    s = X + Y + Z
    if s < 1e-6:
        return 5500.0
    x, y = X / s, Y / s
    denom = 0.1858 - y
    if abs(denom) < 1e-5:
        return 5500.0
    n = (x - 0.3320) / denom
    cct = 449.0 * (n ** 3) + 3525.0 * (n ** 2) + 6823.3 * n + 5520.33
    return round(max(2000.0, min(10000.0, cct)), 0)


def extract_audio_33ms(video_path: Path, wav_path: Path, has_audio: bool, num_frames: int):
    """第三步：抽取 16kHz 單聲道 WAV 並計算每 33.33 ms（1/30 秒）窗口的 RMS dBFS 與峰值 dBFS"""
    if not has_audio:
        return [(-90.0, -90.0, 0) for _ in range(num_frames)]
    run_cmd([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(video_path),
        "-ac", "1", "-ar", "16000", "-sample_fmt", "s16",
        str(wav_path)
    ])
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        raw = wf.readframes(wf.getnframes())
    samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    win = sr / 30.0
    res = []
    for i in range(num_frames):
        s0 = int(round(i * win))
        s1 = int(round((i + 1) * win))
        seg = samples[s0:s1]
        if len(seg) == 0:
            res.append((-90.0, -90.0, 0))
            continue
        rms = float(np.sqrt(np.mean(seg * seg)))
        peak = float(np.max(np.abs(seg)))
        rms_db = round(20.0 * math.log10(max(rms, 1e-5)), 2)
        peak_db = round(20.0 * math.log10(max(peak, 1e-5)), 2)
        speech = 1 if rms_db >= THRESHOLDS["speech_rms_db"] else 0
        res.append((rms_db, peak_db, speech))
    return res


def rgb_to_hsv_np(rgb: np.ndarray):
    arr = rgb.astype(np.float32) / 255.0
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    mx = np.max(arr, axis=-1)
    mn = np.min(arr, axis=-1)
    diff = mx - mn
    s = np.where(mx > 1e-6, diff / np.maximum(mx, 1e-6), 0.0) * 255.0
    h = np.zeros_like(mx)
    mask = diff > 1e-6
    rm = mask & (mx == r)
    gm = mask & (mx == g)
    bm = mask & (mx == b)
    h[rm] = (60.0 * ((g[rm] - b[rm]) / diff[rm]) + 360.0) % 360.0
    h[gm] = (60.0 * ((b[gm] - r[gm]) / diff[gm]) + 120.0) % 360.0
    h[bm] = (60.0 * ((r[bm] - g[bm]) / diff[bm]) + 240.0) % 360.0
    return h, s, mx * 255.0


def analyze_video(video_path: Path, out_dir: Path, probe: dict, max_seconds=None):
    frames_dir = out_dir / "frames_30fps"
    frames_dir.mkdir(parents=True, exist_ok=True)

    print("[3/5] 正在用 ffmpeg 均勻抽樣 30 fps 逐幀影像（每 33.3 ms 一幀）...")
    ff_cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(video_path)]
    if max_seconds:
        ff_cmd += ["-t", str(max_seconds)]
    ff_cmd += ["-vf", "fps=30,scale=640:-2", "-q:v", "3", str(frames_dir / "%06d.jpg")]
    run_cmd(ff_cmd)

    frame_files = sorted(frames_dir.glob("*.jpg"))
    n_frames = len(frame_files)
    if n_frames == 0:
        raise RuntimeError("抽幀失敗：沒有產生任何影格。")

    wav_path = out_dir / "audio_16k.wav"
    audio_metrics = extract_audio_33ms(video_path, wav_path, probe["has_audio"], n_frames)

    face_cascade = None
    if HAS_CV2:
        cp = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        if os.path.exists(cp):
            face_cascade = cv2.CascadeClassifier(cp)

    mode_str = "OpenCV 完整模式（Farneback 光流＋Haar 人臉偵測）" if HAS_CV2 else "純 NumPy/Pillow 零依賴模式（安裝 opencv-python-headless 可再啟用 Haar 人臉框）"
    print(f"[4/5] 正在逐幀量測 {n_frames} 幀（{mode_str}）...")

    rows = []
    prev_gray = None
    prev_hist = None
    prev_luma = None
    prev_sat = None
    prev_hue = None
    shot_id = 1

    for idx, fp in enumerate(frame_files):
        if HAS_CV2:
            bgr = cv2.imread(str(fp))
            if bgr is None:
                continue
            h, w = bgr.shape[:2]
            gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
            hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
            b_m, g_m, r_m = cv2.mean(bgr)[:3]
            luma_mean = float(np.mean(gray))
            sat_mean = float(np.mean(hsv[:, :, 1]))
            sat_mask = hsv[:, :, 1] > 25
            dom_hue_deg = float(np.argmax(np.bincount(hsv[:, :, 0][sat_mask], minlength=180)) * 2.0) if np.any(sat_mask) else 0.0
            lap_var = float(cv2.Laplacian(gray, cv2.CV_64F).var())
            edge_pct = float(np.mean(cv2.Canny(gray, 80, 160) > 0) * 100.0)
            hist = cv2.calcHist([hsv], [0, 1], None, [30, 32], [0, 180, 0, 256])
            cv2.normalize(hist, hist)
        else:
            pil_img = Image.open(fp).convert("RGB")
            rgb = np.asarray(pil_img)
            h, w = rgb.shape[:2]
            r_m, g_m, b_m = float(rgb[..., 0].mean()), float(rgb[..., 1].mean()), float(rgb[..., 2].mean())
            gray = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]).astype(np.float32)
            h_arr, s_arr, _ = rgb_to_hsv_np(rgb)
            luma_mean = float(gray.mean())
            sat_mean = float(s_arr.mean())
            sat_mask = s_arr > 25
            dom_hue_deg = float(np.argmax(np.bincount((h_arr[sat_mask] / 2.0).astype(np.int32), minlength=180)) * 2.0) if np.any(sat_mask) else 0.0
            # 2D Laplacian variance
            lap = (-4 * gray[1:-1, 1:-1] + gray[:-2, 1:-1] + gray[2:, 1:-1] + gray[1:-1, :-2] + gray[1:-1, 2:])
            lap_var = float(lap.var())
            gx = np.abs(gray[:-1, 1:] - gray[:-1, :-1])
            gy = np.abs(gray[1:, :-1] - gray[:-1, :-1])
            edge_pct = float(np.mean((gx + gy) > 35.0) * 100.0)
            hist, _ = np.histogramdd(np.stack([h_arr.ravel(), s_arr.ravel()], axis=1), bins=(18, 16), range=((0, 360), (0, 256)))
            hist = hist.astype(np.float32)
            hist /= max(float(np.linalg.norm(hist)), 1e-6)

        cct_k = estimate_color_temp_k(r_m, g_m, b_m)

        if prev_gray is not None:
            if HAS_CV2:
                hist_diff = 1.0 - max(0.0, float(cv2.compareHist(prev_hist, hist, cv2.HISTCMP_CORREL)))
                abs_diff = float(np.mean(cv2.absdiff(prev_gray, gray))) / 255.0
                sp = cv2.resize(prev_gray, (160, 90))
                sc = cv2.resize(gray, (160, 90))
                flow = cv2.calcOpticalFlowFarneback(sp, sc, None, 0.5, 2, 11, 2, 5, 1.1, 0)
                motion_px = round(float(np.mean(np.sqrt(flow[..., 0] ** 2 + flow[..., 1] ** 2))) * (w / 160.0), 3)
            else:
                hist_corr = float(np.sum(prev_hist * hist))
                hist_diff = max(0.0, 1.0 - hist_corr)
                diff_img = np.abs(gray - prev_gray)
                abs_diff = float(diff_img.mean()) / 255.0
                # Gradient-based optical-flow magnitude approximation (px/frame)
                gx_f = np.abs(gray[:, 2:] - gray[:, :-2])[1:-1, :] + 1e-3
                gy_f = np.abs(gray[2:, :] - gray[:-2, :])[:, 1:-1] + 1e-3
                grad_mag = np.sqrt(gx_f ** 2 + gy_f ** 2)
                motion_px = round(float(np.mean(np.minimum(diff_img[1:-1, 1:-1] / np.maximum(grad_mag, 8.0), 15.0))) * 4.0, 3)
            scene_score = min(1.0, round(0.65 * hist_diff + 0.35 * min(1.0, abs_diff * 3.0), 4))
        else:
            scene_score = 0.0
            motion_px = 0.0

        luma_delta = round(luma_mean - prev_luma, 2) if prev_luma is not None else 0.0
        sat_delta = round(sat_mean - prev_sat, 2) if prev_sat is not None else 0.0
        hue_shift = round(min(abs(dom_hue_deg - prev_hue), 360.0 - abs(dom_hue_deg - prev_hue)), 1) if prev_hue is not None else 0.0

        face_count, face_area_pct, face_x_pct, face_y_pct = 0, 0.0, -1.0, -1.0
        if face_cascade is not None:
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.15, minNeighbors=4, minSize=(24, 24))
            face_count = len(faces)
            if face_count > 0:
                fx, fy, fw, fh = max(faces, key=lambda f: f[2] * f[3])
                face_area_pct = round((fw * fh) / float(w * h) * 100.0, 2)
                face_x_pct = round((fx + fw / 2.0) / float(w) * 100.0, 1)
                face_y_pct = round((fy + fh / 2.0) / float(h) * 100.0, 1)

        is_cut = 1 if scene_score >= THRESHOLDS["scene_cut_score"] else 0
        if is_cut:
            shot_id += 1

        rms_db, peak_db, speech_on = audio_metrics[idx]
        ref_idx = max(0, idx - 3)
        audio_delta_db = round(rms_db - audio_metrics[ref_idx][0], 2)
        audio_onset = 1 if audio_delta_db >= THRESHOLDS["audio_jump_db"] else 0

        rows.append({
            "frame_idx": idx,
            "time_s": round(idx / 30.0, 4),
            "time_ms": int(round(idx * (1000.0 / 30.0))),
            "scene_score": scene_score,
            "is_cut": is_cut,
            "shot_id": shot_id,
            "shot_length_s": 0.0,
            "luma_mean": round(luma_mean, 2),
            "luma_delta": luma_delta,
            "sat_mean": round(sat_mean, 2),
            "sat_delta": sat_delta,
            "dominant_hue_deg": round(dom_hue_deg, 1),
            "hue_shift_deg": hue_shift,
            "color_temp_k": int(cct_k),
            "motion_px_per_frame": motion_px,
            "sharpness_laplacian": round(lap_var, 1),
            "edge_density_pct": round(edge_pct, 2),
            "face_count": face_count,
            "face_area_pct": face_area_pct,
            "face_x_pct": face_x_pct,
            "face_y_pct": face_y_pct,
            "audio_dbfs": rms_db,
            "audio_peak_dbfs": peak_db,
            "audio_delta_db_100ms": audio_delta_db,
            "audio_onset": audio_onset,
            "speech_active": speech_on,
            "hook_score": 0,
            "hook_flags": "",
        })
        prev_gray, prev_hist, prev_luma, prev_sat, prev_hue = gray, hist, luma_mean, sat_mean, dom_hue_deg

    shot_counts = {}
    for r in rows:
        shot_counts[r["shot_id"]] = shot_counts.get(r["shot_id"], 0) + 1
    motions = [r["motion_px_per_frame"] for r in rows if r["motion_px_per_frame"] > 0]
    med_motion = statistics.median(motions) if motions else 1.0

    for r in rows:
        r["shot_length_s"] = round(shot_counts[r["shot_id"]] / 30.0, 2)
        flags, score = [], 0
        if r["is_cut"]:
            flags.append(f"CUT(score={r['scene_score']})")
            score += 30
        if abs(r["luma_delta"]) >= THRESHOLDS["luma_jump"]:
            flags.append(f"LUMA_JUMP({r['luma_delta']:+.1f})")
            score += 15
        if abs(r["sat_delta"]) >= THRESHOLDS["sat_jump"]:
            flags.append(f"SAT_JUMP({r['sat_delta']:+.1f})")
            score += 10
        if r["hue_shift_deg"] >= THRESHOLDS["hue_shift_deg"]:
            flags.append(f"HUE_SHIFT({r['hue_shift_deg']}deg)")
            score += 10
        if med_motion > 0 and r["motion_px_per_frame"] >= med_motion * THRESHOLDS["motion_spike_mult"] and r["motion_px_per_frame"] >= 2.0:
            flags.append(f"MOTION_SPIKE({r['motion_px_per_frame']}px)")
            score += 20
        if r["audio_onset"]:
            flags.append(f"AUDIO_JUMP({r['audio_delta_db_100ms']:+.1f}dB)")
            score += 25
        if r["audio_peak_dbfs"] >= THRESHOLDS["audio_peak_hot_db"]:
            flags.append(f"AUDIO_PEAK({r['audio_peak_dbfs']}dBFS)")
            score += 15
        if r["face_area_pct"] >= THRESHOLDS["face_closeup_pct"]:
            flags.append(f"FACE_CLOSEUP({r['face_area_pct']}%)")
            score += 15
        r["hook_score"] = min(100, score)
        r["hook_flags"] = "; ".join(flags)

    csv_path = out_dir / "per_frame_30fps.csv"
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    first3 = [r for r in rows if r["time_s"] <= 3.0]
    cuts_first3 = sum(r["is_cut"] for r in first3)
    top_hooks = sorted([r for r in rows if r["hook_score"] >= 15], key=lambda x: (-x["hook_score"], x["time_s"]))[:20]

    summary_lines = [
        "================ 30 FPS 爆點客觀數字分析報告 ================",
        f"分析檔案：{video_path.name}",
        f"量測模式：{mode_str}",
        f"原始規格：{probe['width']}x{probe['height']} | 原始幀率：{probe['src_fps']} fps | 片長：{probe['duration_s']} 秒 | 音軌：{'有' if probe['has_audio'] else '無'}",
        f"抽樣規格：30 fps 均勻抽樣（每 33.33 ms 一幀），共量測 {len(rows)} 幀",
    ]
    if probe["dup_note"]:
        summary_lines.append(f"幀率提醒：{probe['dup_note']}")
    summary_lines += [
        "",
        "【全片關鍵數字總覽】",
        f"- 總切鏡數：{len(shot_counts)} 鏡（平均單鏡長度：{round(probe['duration_s']/max(1,len(shot_counts)), 2)} 秒）",
        f"- 前 3 秒切鏡數：{cuts_first3} 次（五千萬訂閱標準：前 3 秒至少 1 次強視覺／音訊爆點）",
        f"- 全片動態速度中位數：{round(med_motion, 2)} px/frame（爆點門檻 >= {round(med_motion*THRESHOLDS['motion_spike_mult'], 2)} px/frame）",
        f"- 全片平均亮度 Y：{round(statistics.mean(r['luma_mean'] for r in rows), 1)} / 255",
        f"- 全片平均色溫：{int(round(statistics.mean(r['color_temp_k'] for r in rows), 0))} K",
        f"- 全片語音／主聲覆蓋率：{round(sum(r['speech_active'] for r in rows)/len(rows)*100, 1)}%",
        "",
        "【前 20 名客觀爆點時間點（依 hook_score 排序）】",
    ]
    for r in top_hooks:
        summary_lines.append(
            f"  t={r['time_s']:6.2f}s (第{r['frame_idx']:04d}幀, {r['time_ms']}ms) | 分數={r['hook_score']:3d} | "
            f"切鏡分={r['scene_score']:.2f} | 動態={r['motion_px_per_frame']:.1f}px | 亮度={r['luma_mean']:.0f}({r['luma_delta']:+.0f}) | "
            f"音量={r['audio_dbfs']:.1f}dBFS({r['audio_delta_db_100ms']:+.1f}dB) | 觸發：{r['hook_flags']}"
        )
    summary_lines += [
        "",
        "【合規提醒】本下載影片僅供個人離線拆解學習，嚴禁二次上傳；分析完成請刪除原始下載影片檔。",
    ]
    summary_path = out_dir / "top_hooks_summary.txt"
    summary_path.write_text("\n".join(summary_lines) + "\n", encoding="utf-8")

    shutil.rmtree(frames_dir, ignore_errors=True)
    if wav_path.exists():
        wav_path.unlink()

    print(f"[5/5] 完成！已輸出：\n  - {csv_path}\n  - {summary_path}")


def main():
    ap = argparse.ArgumentParser(description="免費 30 fps（每 33.3 ms）爆點客觀數字量測工具")
    ap.add_argument("source", help="YouTube/影片網址，或本地 .mp4 檔案路徑")
    ap.add_argument("--out", default="./hook_analysis_out", help="輸出資料夾路徑")
    ap.add_argument("--max-seconds", type=float, default=None, help="選填：只分析前 N 秒（例如 30）")
    args = ap.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    expected_dur = None
    if args.source.startswith(("http://", "https://")):
        video_path, info = download_video(args.source, out_dir)
        expected_dur = info.get("duration")
    else:
        video_path = Path(args.source)

    print("[2/5] 正在用 ffprobe 驗證影片完整性與原始幀率...")
    probe = probe_and_verify(video_path, expected_dur)
    print(f"      驗證通過：{probe['width']}x{probe['height']} @ {probe['src_fps']} fps, {probe['duration_s']}s, audio={probe['has_audio']}")
    analyze_video(video_path, out_dir, probe, args.max_seconds)


if __name__ == "__main__":
    main()

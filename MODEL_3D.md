# SG-8 / SG-10 單位趟閘 3D 模型：交接說明

> 給接手的人或 AI。最後更新：2026-12-06
> 配合 `HANDOVER_專頁設計記憶.md` 一齊讀，嗰份係講主頁設計嘅。

---

## 1. 有邊幾個 3D 模型

| 檔案 | 位置 | 用途 | 版本 |
|---|---|---|---|
| `model.html` | GitHub `lke-modelling/metalgateset`，同 Drive 交接資料夾 `site/` | 網頁 3D 模型（three.js），俾人喺瀏覽器睇 | 跟 v1.0.5 腳本 |
| `lke_gateset_sg8_sg10.rb` | Drive `!!Metal Gateset / Sketch up` | SketchUp 整套閘建模腳本，亦可以出 BOM | **v1.0.5** |
| `lke_gateset_parts.rb` | 同上 | SketchUp 獨立組件模型（逐件 Component） | v1.0.0 |
| `無標題.skp` | 同上 | SketchUp 模型檔 | — |

- **網址**：https://lke-modelling.github.io/metalgateset/model.html
- **主頁入口**：喺主頁趟閘立面圖下面嗰個「打開 SG-8 / SG-10 3D 模型」掣。

---

## 2. 依據圖則

- **項目**：美東邨（舊區）公屋重建，Job No. LKE2615，總承建商係中國建築
- **圖則**（全部 Rev.0，2026-04-13）：SG-EL-01/02（立面）、SG-SE-01~12（剖面）、SG-DE-01~05（大樣）
- **型號**：SG-8 / SG-8R、SG-10 / SG-10R。R 型即係左右對調。
- **單位**：mm

---

## 3. 坐標系（三個檔都一樣）

- **X**：沿開口方向。0 係鎖邊嘅結構開口線，即係由走廊望入去嘅**左邊**。
- **Y**：入牆方向。0 係走廊牆面，+Y 係向室內。
- **Z**：向上。0 係完成地面（F.F.L.）。

`model.html` 入面會換算做 three.js 坐標：`(x, y=Z, z=-Y)`，比例 `S=0.001`（mm 轉 m）。

---

## 4. 主要尺寸常數

呢啲常數喺 `model.html` 同 `.rb` 入面數值一樣。改一邊就要同步改另一邊。

| 常數 | 數值 | 意思 |
|---|---|---|
| SO_W × SO_H | 1930 × 2120 | 結構開口 |
| LEAF_W × LEAF_H × LEAF_T | 968 × 2051 × 40 | 閘身 |
| LEAF_Z | 7 | 閘底離地 |
| COVER_PROJ | 35 | 框突出走廊牆面 |
| TRACK_BOT / TRACK_H / TRACK_W | 2062 / 38 / 46 | 頂導軌底面、高度、闊度 |
| BRKT_TOP / FRAME_TOP / COVER_H | 2117 / 2114 / 80 | U 碼頂、側框頂、頂框蓋高度 |
| X_E / X_N_LIP | 65 / 25 | 前側框闊度、後側框唇 |
| LEAF_X_CLOSED / OPEN_GAP | 70 / 13 | 全關位、全開時同後唇嘅距離 |
| HANDLE_X / HANDLE_Z | 160 / 1030 | 拉手位置（拉手離地 1030） |
| LOCK_X / GRAB_Z / ROLLER_X | 75 / 840 / 160 | 鎖、抓手、滾輪位置 |
| PANELS | [40–730]、[1321–2011] | 上、下格柵範圍 |
| PANEL_CTR | 730–1321 | 中央板範圍（591 高） |

### SG-8 同 SG-10 分別（`SPECS`）

| 項目 | SG-8 | SG-10 |
|---|---|---|
| 牆厚 | 200 | 250 |
| 前側框深度 eD | 105 | 155 |
| 前角鐵 eA | 84×42×5 | 134×42×5 |
| 後側框深度 nD | 80 | 135 |
| 後角鐵 nA | 60×50×5 | 100×60×5 |
| 閘身偏移 lo | 18 | 68 |
| 頂框蓋 top/bot | 18 / 15 | 24 / 71 |
| 頂角鐵 | 78×40×3 | 80×64×3 |
| 頂部錨栓 | 橫向入樑面 | 垂直入樑底 |

---

## 5. 組件編號（同物料表、施工圖一致）

| 編號 | 組件 |
|---|---|
| A | 頂軌 40×40×1.2 G.M.S. |
| B1 / B2 | 格柵外框：直 38×15、橫 35×15 |
| C | 格柵條 30×15×1.2，空隙 ≤35 |
| D | Ø20×1.2 圓管（每塊格柵 5 支） |
| E / E1 | 側框（前，鎖邊）同角鐵 |
| F | 中央板 1.2 G.M.S.（591 高） |
| G / G1 / G2 | S.S. 拉手 Ø25×225、拉手腳 Ø16、底座 Ø40×4 |
| H | S.S. 嵌入抓手 120×60（室內面） |
| J | 加強筋 20×38×1.2 |
| K / L | 閘梃（前 / 後）40×40×1.2 |
| M | 底軌 40×40×1.2 |
| N / N1 | 側框（後）同角鐵 |
| O / O2 / O3 | 鋼滾輪 Ø32 連軸承、滾輪桿 Ø9.5、M10 螺母 |
| P / P1 / P2 | 頂導軌 46×38×1.5、U 形碼 40×25×3、頂角鐵 |
| Q | S.S. T 形底導軌 46×15 |
| R | 頂框蓋 1.2 G.M.S. |
| S | RFID 標籤（紅色） |

其他組件：重型插芯趟閘鎖 60×175、鎖芯蓋 Ø75、拇指旋鈕 Ø75、S.S. 鎖扣板 27×140×2、橡膠蘑菇緩衝器 Ø21、橡膠門擋 Ø25。

---

## 6. model.html 結構

- **程式庫**：three.js **0.128.0** 同 OrbitControls，經 jsDelivr CDN 載入。冇網絡就會顯示「3D 程式庫載入失敗」。
- **建模函數**：
  - `box()`：長方體
  - `cyl()`：圓柱
  - `strip()`：將屈板截面路徑拉伸成型
- `build(key)`：按 `SPECS[key]` 重新起成個模型，分做以下幾組：
  - `frame`：側框、頂部、底導軌
  - `leaf`：閘身同五金
  - `refG`：參考結構，即係半透明嘅牆、樑同樓板
- **介面功能**：
  - SG-8 / SG-10 切換
  - R 型鏡像（`scale.x=-1`）
  - 顯示或隱藏結構
  - 開合滑桿 0–100%（`setOpen` 移動閘身）
  - 4 個視角：走廊面、室內面、斜角、頂部大樣
  - 游標指住組件會顯示名稱（Raycaster 讀 `userData.name`）
- **尺寸卡**：由 `renderSpec()` 產生，會顯示全開淨通道。
- **顏色**：跟主頁一樣用石板藍灰 `--accent:#5d7a96`。材質用 `M.gms`、`M.ss` 等，RFID 用紅色。

### 改模型嘅步驟

1. 改尺寸：改檔案頂部嘅常數或者 `SPECS`，並且同步改 `.rb` 腳本。
2. 加組件：喺 `build()` 入面用 `box()` 或 `cyl()` 加，最後一個參數係游標顯示嘅名稱。記得同時更新右邊「組件圖例」。
3. 改完推上 GitHub，大約 1–2 分鐘後網址會自動更新。

---

## 7. SketchUp 腳本用法

### 整套閘：`lke_gateset_sg8_sg10.rb`（v1.0.5）

1. 打開 SketchUp，揀 Window > Ruby Console。
2. 輸入 `load "/路徑/lke_gateset_sg8_sg10.rb"`。
3. 再輸入以下其中一條指令：
   - `LKE::Gateset.build_all`：起 SG-8 同 SG-10（關閘狀態）
   - `LKE::Gateset.build('SG8', state: :open)`：全開
   - `LKE::Gateset.build('SG10', mirror: true)`：SG-10R
   - `LKE::Gateset.export_bom('/Users/xxx/Desktop/gateset_bom.csv')`：輸出物料清單
   - 或者直接用選單 Extensions > LKE Gateset

- **Tags**：LKE-Frame、LKE-Leaf、LKE-Hardware、LKE-Fixings、LKE-Ref-Structure、LKE-Dims。關咗 Ref 就淨係見到閘。

### 獨立組件：`lke_gateset_parts.rb`（v1.0.0）

- `LKE::Parts.build(:se01)`：SG-8 剖面組件
- `LKE::Parts.build(:se02)`：SG-10 剖面組件
- `LKE::Parts.build(:de01)`：五金
- `LKE::Parts.build_all(length: 300)`：全部組件截做 300mm 樣板
- 每件組件都係一個 Component，有屬性 LKE/mark、sheet、length。用 Left 視圖睇截面。

### SketchUp 2024 注意事項（腳本作者實測得出）

- 要先建立 tags 同 materials，先至起 group。
- 空 group 要用臨時 cpoint 撐住，唔可以留空。
- 圓形要用多邊形畫，唔好開圓孔。

---

## 8. 已知限制同待辦

- 頂部標高（導軌、U 碼、頂框蓋）係由 Sec A-A 同 Detail 3 推算出嚟，現場要核實。腳本註明「edit to suit site」。
- `model.html` 冇鑽孔、螺絲細節，亦冇計 Ø21 膠蓋同 2mm 尼龍墊片。待補清單入面仲有呢幾項未列入物料表。
- 錨栓型號喺圖則、物料表同測試報告之間有矛盾（見主頁待補清單），所以 3D 模型冇畫錨栓型號。
- 圖則係 N.T.S.，截面尺寸跟組件表。

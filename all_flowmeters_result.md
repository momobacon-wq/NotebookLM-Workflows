# 所有筆記本流量計尋找結果總覽

此報告針對所有 NotebookLM 的筆記本，查詢其流量計相關資訊。

## 氨氮廢水傳送泵建築立面圖

根據您提供的來源文件，系統中出現的流量計（包含實體設備與管線儀表圖 P&ID 上標示的流量量測元件）整理如下：

**1. 氨水溶液質量流量計 (Aqueous Ammonia Solution Mass Flow Meter)**
*   **1. 廠牌**：MMI [1]。
*   **2. 型號**：科氏力流量計 (Coriolis Flow Meter)，核心處理器 (Core Processor) 為 Model 700 或是 Model 800 系列 [1]。
*   **3. 產地**：未提及。
*   **4. 用在哪？**：安裝於氨水設備滑橇 (Ammonia Skid) 區域，在性能測試期間用於測量氨水溶液的質量流量。其對應的設備標籤包含 G11HSD10BF101 與 G12HSD10BF101 [2]。

**2. 氨氣儲存與供應系統流量計（P&ID 圖面標示）**
*   **1. 廠牌**：未提及。
*   **2. 型號**：未提及（圖面上僅標示儀表符號為流量指示計/流量指示傳送器：FI、FIT、FQI、FQIT） [3, 4]。
*   **3. 產地**：未提及。
*   **4. 用在哪？**：配置於氨氣儲存與供應系統 (Ammonia Storage and Supply System) 的管線上，對應的一、二、三號機設備標籤包含 =C10GKB10 BF301、=C20GKB10 BF301、=C30GKB10 BF301 [4]。此外，緊急洗眼/淋浴設備的管線上亦有供應商提供的流量指示器（如 =C10GKB10 BF501） [3, 5]。

**3. 氨氮廢水處理系統流量計（P&ID 圖面標示）**
*   **1. 廠牌**：未提及。
*   **2. 型號**：未提及（圖面上僅標示儀表符號為流量元件/流量傳送指示器：FE、FI、FQI、FQIT） [6-8]。
*   **3. 產地**：未提及。
*   **4. 用在哪？**：配置於氨氮廢水處理系統 (Ammonia Wastewater Treatment System) 的管線中，用於監測泵浦輸送的流量，例如氨氮廢水緩衝槽泵浦 (=C00GND54GP101/111) 及沉澱廢泥泵浦 (=C00GND60GP101/111) 之後的管線 [6, 7, 9, 10]。

*(備註：文件中另有提及廠牌為德國 SICK AG、型號為 GM700 的設備，但該設備為「氣體分析儀 (Gas Analyzer)」，主要用於量測 NH3、HF、HCl 等氣體濃度，並非流量計 [11-13]；而氨氣/聯氨供應系統的儀控邏輯圖中雖有提及流量開關 (Flow Switch)，如 C10QCB25BF601 [14]，但屬於開關元件而非流量計，故不列入上述明細。)*

## [02] 汽輪機2

根據您提供的最新來源文件與對話紀錄，以下為您整理出系統中所有提及的流量計（包含流量傳送器 Flow Transmitter、流量指示器 Flow Indicator、流量積算儀 Flow Totalizer 以及流量開關 Flow Switch），並依據您的要求列出詳細資訊：

### 1. Emerson (艾默生)
文件中列有多款 Rosemount 系列的差壓型流量傳送器 (Differential Pressure Transmitter - Flow Type)，主要用於蒸汽與飼水系統：
*   **A. 高壓主蒸汽流量傳送器**
    *   **型號**：3051CD4A02B1AWR5DA0S5M5Q4Q8D4P1P9 (搭配 0305RC52B21WR5BEL4 閥組) [1]
    *   **產地**：未提及 [1]
    *   **用在哪**：高壓主蒸汽系統 (HP MAIN STEAM SYSTEM) [1]。
*   **B. 中壓飼水流量傳送器**
    *   **型號**：3051CD3A02B1AWR5DA0S5M5Q4Q8D4P1 (搭配 0305RC52B21WR5BEL4 閥組) [2], [3]
    *   **產地**：未提及 [3]
    *   **用在哪**：高/中壓飼水系統 (HP/IP FEEDWATER SYSTEM)，中壓飼水泵排放管線 [2], [3]。
*   **C. 高壓飼水流量傳送器**
    *   **型號**：3051CD5A02B1AWR5DA0S5M5Q4Q8D4P1P9 (搭配 0305RC52B21WR5BEL4 閥組) [2], [4]
    *   **產地**：未提及 [4]
    *   **用在哪**：高/中壓飼水系統，高壓飼水泵排放管線 [2], [4]。
*   **D. 冷卻空氣熱交換器前飼水流量傳送器**
    *   **型號**：3051CD3A02B1AWR5DA0S5M5Q4Q8D4P1P9 (搭配 0305RC92B21WR5BEL5 閥組) [2], [5]
    *   **產地**：未提及 [5]
    *   **用在哪**：高/中壓飼水系統，進入冷卻空氣熱交換器 (CCA Heat Exchanger) 前的高壓飼水管線 [2], [5]。

### 2. Honeywell Analytics (漢威聯合)
*   **型號**：XNX-AMSV-NNNNN [6]
*   **產地**：未提及 [6]
*   **用在哪**：發電機集電環室 (GEN COLLECTOR COMPARTMENT) 的流量傳送器 (Flow Transmitter) [6]。

### 3. FCI (Fluid Components International)
*   **型號**：0259211080A [6]
*   **產地**：未提及 [6]
*   **用在哪**：發電機出線端子室 (GEN TERMINAL ENCLOSURE) 的流量傳送器 (Flow Transmitter) [6]。

### 4. FineTek (桓達科技)
*   **型號**：SP 系列熱傳導式流量開關 (包含 SP200, SP201, SP202, SP210, SP220, SP170, SP171) [7], [8], [9]
*   **產地**：未提及 [7]
*   **用在哪**：管路流體流速監測與泵浦控制，適用於水 (1~150 cm/s) 與油類 (3~300 cm/s) 系統 [7], [8]（歷史對話中曾提及應用於汽機潤滑油輸送泵）。

### 5. 廠牌未提及之流量相關儀表
以下流量儀表在設備清單中皆有列出功能與位置，但未明確標示廠牌、型號或產地：
*   **A. 氫氣流量積算儀 (H2 Flow Totalizer / Transmitter)**
    *   **廠牌 / 型號 / 產地**：未提及 [10]
    *   **用在哪**：氫氣系統，用於監測與計算每日的氫氣消耗總量 (儀表標籤: FQIC-2950) [10]。
*   **B. 攜帶型氣體分析儀入口流量計 (PGA Gas Sample Inlet Flow Meter)**
    *   **廠牌 / 型號 / 產地**：未提及 [11]
    *   **用在哪**：氫氣系統，用於監測進入攜帶型氣體分析儀 (PGA) 的取樣氣體流量 (儀表標籤: FI-2995) [11]。
*   **C. 氫氣純度分析儀與掃氣流量指示器**
    *   **廠牌 / 型號 / 產地**：未提及 [12]
    *   **用在哪**：氫氣系統 (HPMS) 中，包含純度分析儀 Cell #1 與 #2 的流量指示 (FI-2971, FI-2972)，以及發電機汽機端/集電環端掃氣總流量指示 (FI-2973) [12]。
*   **D. 發電機區一般流量指示器 (Flow Indicator)**
    *   **廠牌 / 型號 / 產地**：未提及 [6]
    *   **用在哪**：發電機出線端子室 (GEN TERMINAL ENCLOSURE) 的就地流量指示 [13], [14], [6]。

## [02] 汽輪機

根據所有來源文件與對話紀錄，以下為您詳細整理系統中涵蓋的所有流量計（包含流量傳送器、流量噴嘴、轉子流量計、流量開關及現場視流器），並依據您的要求列出詳細資訊：

### 1. 差壓式與整合式流量傳送器 (Flow Transmitters)
*   **廠牌**：Emerson (Rosemount) [1, 2]
*   **型號**：3051C 系列（包含 3051CD 差壓傳送器，以及 3051CFA Annubar、3051CFC Compact Orifice、3051CFP Integral Orifice 等整合式流量計） [1-3]
*   **產地**：美國 (USA)、新加坡 (Singapore) [4]
*   **用在哪（系統/位置）**：
    *   **主冷凝水與低壓飼水系統**：冷凝水泵後端、補充水管線等流量測量 [1, 5]。
    *   **凝汽器真空泵 (CVP) 系統**：真空泵密封水入口流量 (C10MAJ20/30/40 BF 001 等) [6, 7]。
    *   **水箱抽真空泵 (WBVP) 系統**：水箱抽真空泵密封水入口流量 (C10MAJ61/62 BF 011 等) [8]。
    *   **高壓旁路系統**：高壓旁路注水流量 (G11MAN11BF001 等) [9]。

### 2. 流量噴嘴 (Flow Nozzles / Flow Elements)
*   **廠牌**：WIKA [10]
*   **型號**：FLC-FN [10]
*   **產地**：未提及
*   **用在哪（系統/位置）**：
    *   **主冷凝水與低壓飼水系統**：冷凝水泵後端、軸封蒸汽冷凝器後端測試點、正常/緊急補充水管線、往 HRSG 低壓省煤器管路 [10, 11]。
    *   **中壓/低壓旁路系統**：中低壓旁路注水流量測量元件 (G11MAN31BF101, C10MAN61BF101 等) [12, 13]。
    *   **高壓/中壓飼水系統**：中高壓飼水泵排放管路、CCA熱交換器前管路 (C10LAB22BF101, G11EKT50BF101 等) [14]。

### 3. 轉子流量計 / 變面積流量計 (Rotameters / Variable Area Flowmeters)
*   **廠牌**：Kometer (Korea Flow Meter Ind. Co., Ltd.) [15]
*   **型號**：GA-10 系列（具體型錄型號包含 GA-101, GA-102, GA-103, GA-104 等） [16]
*   **產地**：韓國 [15]
*   **用在哪（系統/位置）**：
    *   **凝汽器真空泵 (CVP) 系統**：測量空氣與蒸汽混合物排放流量的轉子流量指示器 (C10MAJ20/30/40 BF 002) [17, 18]。

### 4. 熱傳導式流量開關 (Thermal Dispersion Flow Switches)
*   **廠牌**：Finetek (桓達科技) [19]
*   **型號**：SP200 系列（具體包含 SP201 延長型、SP202 高溫型、SP220 經濟型等） [20, 21]
*   **產地**：台灣 [22]
*   **用在哪（系統/位置）**：
    *   **汽機潤滑油傳輸泵系統**：安裝於排放集管 (Discharge header) 用於監控流量與觸發警報 (=S10MVQ20BF001) [23]。

### 5. 現場流量指示器 / 視流器 (Flow Gauges / Sight Flow Indicators)
*   **廠牌**：BH DESIGN [24]
    *   **型號**：BH DESIGN [24]
    *   **產地**：未提及
    *   **用在哪**：HP/IP 飼水系統，馬達與泵的軸承潤滑油排放管路 (C10LAC50BF010, C10LAC50BF011, C10LAC50BF014 等) [25, 26]。 *(註：此廠牌亦提供同系統潤滑油入口的流量限流孔 Flow Orifice)* [26]。
*   **廠牌**：KLINGER [27]
    *   **型號**：KLINGER DESIGN [27]
    *   **產地**：未提及
    *   **用在哪**：HP/IP 飼水系統，Plan 23 冷卻水回流管路 (C10LAC50BF012, C10LAC50BF013 等) [25]。
*   **廠牌**：SOUTHERN LUBRICATION DESIGN [28]
    *   **型號**：SOUTHERN LUBRICATION DESIGN [28]
    *   **產地**：未提及
    *   **用在哪**：HP/IP 飼水潤滑油系統，潤滑油冷卻水出口現場流量指示 (C10LAC50BF017) [28]。 *(註：此廠牌亦提供潤滑油 PCV 脈衝管路的流量限流孔 Flow Orifice)* [28]。

## [01] 氣渦輪發電機

以下是來源文件中提及的所有流量計（包含流量傳送器與流量指示器）之詳細資訊：

*   **Micro Motion (Emerson)**
    1. **廠牌**：Micro Motion (Emerson 旗下) [1]
    2. **型號**：感測器為 CMFHC2M818N2BIEZZX 34270MCRTHTD1CV01PHSP；傳送器為 2700R12BBIEZSX 07244PH [1, 2]
    3. **產地**：未提及 [1]
    4. **用在哪**：GT TCP 科氏力質量流量計 (Coriolis Flowmeter)，標籤為 96FM-4、MG2-4 [1-3]

*   **Swagelok**
    1. **廠牌**：Swagelok [4]
    2. **型號**：VAF-G2-2466-3-0-Y [4]、VAF-G2-2466-3-0-1 (可變面積流量計 G / M 系列) [5, 6]
    3. **產地**：未提及 [7]
    4. **用在哪**：渦輪機機房通風管道流量指示器，標籤為 CKB01BF003、CKB01BF004 等 [4, 8]

*   **Honeywell (Honeywell Analytics)**
    1. **廠牌**：Honeywell [9]
    2. **型號**：XNX / Optima [9]
    3. **產地**：未提及 [9]
    4. **用在哪**：渦輪機機房通風管道流量傳送器 (Flow Transmitter)，標籤為 96HTF-1A、96HTF-1B [9-11]

*   **McCrometer**
    1. **廠牌**：McCrometer [12]
    2. **型號**：VH02-A1SN3-M (晶圓錐型流量計 Wafer Cone Flowmeter) [12]
    3. **產地**：未提及 [12]
    4. **用在哪**：水洗系統之液體流量量測，標籤為 WW-FM-1 [12]

*   **Hedland**
    1. **廠牌**：Hedland [13]
    2. **型號**：H883S-030 (視覺流量計 Visual Flow Meter) [13]
    3. **產地**：未提及 [13]
    4. **用在哪**：水洗系統洗滌劑槽排放流量指示 (Detergent Tank Discharge)，標籤為 FI-WW-1 (或 XDT01BF502) [13, 14]

*   **Emerson (Rosemount)**
    1. **廠牌**：Emerson (Rosemount) [15, 16]
    2. **型號**：
        *   3051CD2A02A1JH2K8M4Z1、3051CD2F02A1JS5E7M5Q4Q8 等 3051CD 系列差壓/流量傳送器 [15, 17]
        *   2051CF 及 3051CF 系列流量計 (包含 3051CFC 緊湊型、3051CFA Annubar 均速管、3051CFP 積分孔板) [16, 18-20]
        *   8700M 系列電磁流量計平台 (8732, 8712 傳送器等) [21]
    3. **產地**：未提及 (文件中僅列出多國防爆認證如美國、加拿大、中國、巴西、韓國等，但未直接標示生產地) [22-25]
    4. **用在哪**：
        *   水洗系統泵出口流量傳送器 (標籤: 96WW-5) [15]
        *   水出口流量差壓傳送器 (標籤: 96PH-F1) [26]
        *   IP 飼水系統孔口差壓流量傳送器 (標籤: 96PH-W7A, 96PH-W7B) [17, 27]
        *   其他泛用氣體、液體與蒸汽流量測量 [28]

*   **FCI (Fluid Components International)**
    1. **廠牌**：FCI [29]
    2. **型號**：02502110804 (流量傳送器) [29]、FS10-A (流量開關) [6]
    3. **產地**：未提及 [29]
    4. **用在哪**：發電機端子箱 (Gen Terminal Enclosure) 流量傳送，標籤為 96HGT-1、96HGT-2、96HGT-3、96HGT-4 [11, 29]

*   **Dwyer**
    1. **廠牌**：Dwyer (Magnehelic) [29, 30]
    2. **型號**：VA25437 [29]
    3. **產地**：未提及 [29]
    4. **用在哪**：發電機端子箱等輔助流量指示器 (Flow Indicator)，對應設備如 CKB01BF020、CKB01BF030 等 [11, 29]

*   **Endress+Hauser (E+H)**
    1. **廠牌**：Endress+Hauser [31]
    2. **型號**：Proline t-mass 65F [31, 32]
    3. **產地**：未提及 [31]
    4. **用在哪**：用於小管徑內的氣體與混合氣體流量測量 (紀錄於控制系統 I/O 清單中，無特定標籤位置) [31, 32]

請問您是否需要針對特定廠牌（如 Rosemount 或 Micro Motion）的防爆認證細節，或是這些流量計在控制系統中的 Tag 接線對應資訊進行深入了解？

## [03] 熱回收鍋爐

根據來源文件與先前的討論紀錄，以下為您詳細整理出所有提及的流量計（包含流量元件、傳送器與流量開關）資訊：

*   **Samil Ind Co., Ltd.**
    *   **1. 廠牌**：Samil Ind Co., Ltd.
    *   **2. 型號**：SFN (流量噴嘴)、SVT (文氏管)、SOP-SOF (孔口板與法蘭) [1-5]。
    *   **3. 產地**：未提及。
    *   **4. 用在哪**：HRSG（熱回收蒸汽發生器）系統各主要管線的流量量測。
        *   SFN：HP/IP 飼水流量、FWHTR（飼水加熱器）出口流量 [4, 5]。
        *   SVT：HP/IP/LP 主蒸汽流量 [4, 5]。
        *   SOP-SOF：各壓段汽鼓連續排放流量、減溫器噴水流量、飼水加熱器再循環流量 [4, 5]。

*   **Endress+Hauser (E+H)**
    *   **1. 廠牌**：Endress+Hauser
    *   **2. 型號**：PMD75 (差壓式流量傳送器) [6-9]。
    *   **3. 產地**：未提及。
    *   **4. 用在哪**：搭配上述 Samil 流量元件，用於 HRSG 系統中量測水與蒸汽流量（如：HP/IP/LP 蒸汽、飼水、連續排放、減溫噴水及 FWHTR 流量等） [6, 9]。

*   **ABB**
    *   **1. 廠牌**：ABB
    *   **2. 型號**：
        *   05ABC [10, 11]
        *   A6231 系列 (包含 A6231/CN61IN、A6231/CN71IN、A6231/CP411A) [10, 12]
        *   A6131 系列 (包含 A6131/CP41IF) [12]
    *   **3. 產地**：未提及。
    *   **4. 用在哪**：水汽循環 (WSC) 與 HRSG 的取樣系統 (Sampling System)。
        *   05ABC：用於取樣冷卻器流量 (Sample Cooler Flow) [10]。
        *   A6231 / A6131：用於水質分析儀（導電度、pH、矽土等）微小進水流量，及冷凝器區域 (Condenser Zone) 取樣流量量測 [10, 12]。

*   **ifm electronic**
    *   **1. 廠牌**：ifm electronic
    *   **2. 型號**：
        *   S15002 [10, 12]
        *   SA4100 [13]
        *   SA5000 [13]
    *   **3. 產地**：德國（文件中列有 ifm electronic gmbh, Essen 地址）[14]。
    *   **4. 用在哪**：
        *   S15002：WSC/HRSG 各取樣點及冷凝器區域之取樣管線流量開關 (Sample Line Flow Switch) [10, 12]。
        *   SA4100：取樣系統之 Purge water header 流量開關 [13]。
        *   SA5000：廠用冷卻水 (Service Water) 入口流量開關 [13]。

*   **Sontay**
    *   **1. 廠牌**：Sontay
    *   **2. 型號**：FS-W [13]
    *   **3. 產地**：未提及。
    *   **4. 用在哪**：取樣系統冰水主機 (Chiller) 管線之低流量警報開關 [13]。

*   **NEW FLOW (NEW-FLOW)**
    *   **1. 廠牌**：NEW FLOW
    *   **2. 型號**：
        *   BF300 系列 (如 BF300-GS-M1-A1-A-A-60-4F-0-L-S-0-N-N-2) [15, 16]
        *   MF200 系列 (如 MF200-T-GS-C1-A-A-60-2F-IP-L-S) [17, 18]
    *   **3. 產地**：未提及（對話紀錄提過為台灣，但規格文件本身未特別標明產地）。
    *   **4. 用在哪**：化學加藥系統中，附帶開關的金屬管流量計。
        *   BF300：用於氨水 (Ammonia) 與聯氨 (Hydrazine) 飼水泵出口管線的流量指示與低流量警報 [15, 16]。
        *   MF200：用於磷酸鹽 (Phosphate) 飼水泵出口管線的流量指示與低流量警報 [17]。

*   **FINETEK**
    *   **1. 廠牌**：FINETEK
    *   **2. 型號**：SP210 (對應編碼如 SPX10000-CACA507MBE-0040 / 0050) [16, 18, 19]。
    *   **3. 產地**：未提及。
    *   **4. 用在哪**：化學加藥系統（氨水與磷酸鹽區）的緊急沖洗洗眼設備 (Safety-Shower with Eye-Wash) 之飲用水入口熱傳導式流量開關 [16, 19]。

*   **Emerson / Rosemount / Micro Motion / Dwyer** (此部分為搭配應用之流量儀表)
    *   **1. 廠牌**：Rosemount / Micro Motion / Dwyer
    *   **2. 型號**：
        *   **電磁流量計 (Rosemount)**：8711ASA15FU... 流量管 搭配 8732EMT1A1... 傳送器 [20]。
        *   **電磁流量計 (Rosemount)**：8705TSA... 流量感測器 搭配 8732EMT2A1... 傳送器 [21]。
        *   **皮托管流量計 (Rosemount/Dwyer)**：3051SMV... 傳送器 搭配 Dwyer DS-400 皮托管 [22]。
        *   **科氏力質量流量計 (Micro Motion)**：4200... 傳送器 (型號 4200112ABIAZZZJATG) [22]。
    *   **3. 產地**：未提及。
    *   **4. 用在哪**：
        *   8711/8732E (DN4)：WSC/HRSG 取樣系統之化學洩水管線 (Chemical drain line) [20]。
        *   8705/8732：洗眼器/緊急沖洗設備 (Potable Water to Eyeshower) 之供水流量 [21]。
        *   3051SMV + DS-400：SCR（選擇性觸媒還原）系統之熱氣體再循環流量 (Dilution Fan A/B Flow) [22]。
        *   Micro Motion 4200：SCR 系統之氨水供應流量 (Ammonia Supply Flow) [22]。

## [06] 全廠公用與輔助系統

綜合所有來源文件與我們先前的對話紀錄，為您詳細條列出系統中有使用到的「流量計」與「流量傳送器」詳細資訊如下：

**1. 超音波流量計 (Ultrasonic Flow Meter)**
*   **1. 廠牌**：RMG [1, 2]
*   **2. 型號**：GT400（文件中亦標示為 USM GT400） [1, 2]
*   **3. 產地**：未提及 [1, 2]
*   **4. 用在哪？**：燃氣計量與分析系統 (Fuel Gas Metering and Analyzing Equipment)，安裝於氣體計量管線上（設備標籤：C00EKU10/20/30BF001、C00EKU20BF001/2） [1, 2]。

**2. 渦流流量計 (Vortex Flow Meter)**
*   **1. 廠牌**：ABB [3, 4]
*   **2. 型號**：FSV430 [3, 4]
*   **3. 產地**：未提及 [3, 4]
*   **4. 用在哪？**：空氣壓縮機組 (Air Compressor Package)，用於量測空氣壓縮機的出口流量（Compressor outlet flow rate，設備標籤：=C00QEA11BF301 等） [3, 4]。

**3. 金屬管面積式流量計 (Metal tube variable area flow meter / Rotameter)**
*   **1. 廠牌**：Tokyo Keiso Taiwan Co., Ltd.（台灣東京計裝） [5, 6]
*   **2. 型號**：AM91LW [5, 6]
*   **3. 產地**：未提及（僅註明製造廠商為 Tokyo Keiso Taiwan Co., Ltd.） [5, 6]
*   **4. 用在哪？**：空氣壓縮機組 (Air Compressor Package) 作為現場指示用（依據對話紀錄，安裝於空氣乾燥機用於再生氣體流量量測） [5, 6]。

**4. 整合型/共面式流量計 (Coplanar Flowmeters)**
*   **1. 廠牌**：Rosemount [7]
*   **2. 型號**：2051CF [7]
*   **3. 產地**：未提及 [7, 8]
*   **4. 用在哪？**：燃氣取樣系統 (Fuel Gas Sampling System) 中，可與阿牛巴 (Annubar) 或各類孔板整合進行流量測量，但文件中未明確記載具體的安裝位置或設備標籤 [7, 8]。

**5. 飲用水儲水槽進水流量計 (Inlet Water Flow Meter)**
*   **1. 廠牌**：未提及 [9]
*   **2. 型號**：未提及 [9]
*   **3. 產地**：未提及 [9]
*   **4. 用在哪？**：公用廠區過濾水/飲用水系統 (Traveling Water System)，安裝於飲用水儲水槽進水端（設備標籤：0-FQI-PO028） [9]。

**6. 飲用水泵排放端流量傳送器 (Flow Transmitter / Indicator)**
*   **1. 廠牌**：未提及 [10]
*   **2. 型號**：未提及 [10]
*   **3. 產地**：未提及 [10]
*   **4. 用在哪？**：公用廠區飲用水/回收水系統 (Potable / Reuse Water System)，安裝於飲用水泵浦排放總管（設備標籤：0-FQIT-PO007） [10]。

**7. 原水輸送泵排放端流量傳送器 (Flow Transmitter / Indicator)**
*   **1. 廠牌**：未提及 [11]
*   **2. 型號**：未提及 [11]
*   **3. 產地**：未提及 [11]
*   **4. 用在哪？**：公用廠區原水系統 (Raw Water System)，安裝於原水輸送泵浦排放總管（設備標籤：0-FIT-RW006） [11]。

---
*(補充說明：除了以上具備計量數據功能的流量計外，在各廠房的 HVAC 空調系統中（如主控制室、海水電解室、開關設備室等），亦有使用到大量的**「流量開關 (Flow Switch)」**。其廠牌皆為 **Honeywell**，型號為 **FS6-1**，產地**未提及**。這些設備主要安裝於冰水主機 (Chiller) 及冷凝器 (Condenser) 的出水端，作為低流量警報觸發之用)* [12-17]。

請問您是否需要我進一步針對上述某一特定系統（例如空氣壓縮機組或公用廠區水系統）的控制儀表提供更詳細的清單？

## 新記事全編紀實

根據來源文件，文件中確實有提及「天然氣流量計」，以下為您整理其相關資訊：

*   **1. 廠牌**：未提及
*   **2. 型號**：未提及
*   **3. 產地**：未提及
*   **4. 用在哪**：用在新複循環機組的**天然氣系統**中 [1, 2]。文件中提到的相關施作項目包含「天然氣流量計裝運整修及塗裝」以及「流量計檢修與拆裝」 [2, 3]。

請問您需要我進一步為您說明文件中關於流量計「檢修與拆裝」或「裝運整修及塗裝」的具體施工步驟與規定嗎？

## SCR 煙氣分析

**1. 差壓式流量傳送器 (Differential Pressure Flow Transmitters)**
*   **廠牌**：Endress+Hauser [1]
*   **型號**：PMD75 [1, 2]
*   **產地**：未提及 
*   **用在哪**：安裝於現場管線系統中進行各項流量測量（搭配流量元件產生差壓）。應用範圍包含：高壓/中壓 (HP/IP) 飼水流量、高壓/中壓/低壓 (HP/IP/LP) 蒸汽流量、HP/RH DESH 噴水流量、中壓/低壓 (IP/LP) 汽鼓連續排放流量，以及 FWHTR 出口與再循環流量等 [1, 2]。

**2. 流量元件 (Flow Elements)**
*   **廠牌**：SAMIL (SAMIL IND CO.,LTD.) [3-6]
*   **型號**：依據量測原理分為三種型號 [6-8]
    *   SFN (流量噴嘴 Flow Nozzle) [7, 9]
    *   SVT (文氏管 Venturi Tube) [8, 10]
    *   SOP-SOF (孔板 Orifice Plate) [6, 11]
*   **產地**：未提及
*   **用在哪**：直接安裝於製程管路上，配合上述的流量傳送器使用。
    *   **SFN (噴嘴)** 用於：HP/IP 飼水流量、FWHTR 出口流量 [12]。
    *   **SVT (文氏管)** 用於：IP/LP 蒸汽流量 [12]。
    *   **SOP-SOF (孔板)** 用於：IP/LP 汽鼓連續排放流量、FWHTR 再循環流量、HP/RH DESH 噴水流量 [12, 13]。

**3. 氣體冷卻器/採樣系統流量計 (Sample Gas Conditioner Flowmeter)**
*   **廠牌**：AGT-PSG [14, 15]
*   **型號**：FM140 / FM150 [14]
*   **產地**：德國 (Germany) [15, 16]
*   **用在哪**：作為 MAK10 氣體冷卻器（MAK10 Sample Gas Conditioner）的選配組件，用於控制與精確調節具侵蝕性的氣體介質流量 [14, 16]。

**4. 氣體分析儀內建流量計 (Analyzer Integrated Flowmeter)**
*   **廠牌**：SICK AG [17, 18]
*   **型號**：未提及（內建於 GMS810 設備中，無獨立型號） [17, 18]
*   **產地**：德國 (Germany) [18]
*   **用在哪**：整合於 SCR 系統的 GMS810 抽取式氣體分析儀 (Extractive Gas Analyzer) 內部，用於監測進入分析儀的氣體流量，若流量偏離設定點將會發出警報 [17, 18]。

## 義瑞法與瑞士經典旅遊線上說明會

**Refining the Approach**

I'm now pivoting towards direct information extraction, focusing on answering the query directly rather than crafting a separate artifact. The initial source (0404義瑞法契約.pdf) proved unhelpful. The current plan is to identify all relevant sources and use a bulleted format for clarity, per the user's instructions. I will use the `[i]` citation style, and adhere to the traditional Chinese language policy.




## 所有文號

根據您提供的來源文件，文件內容主要為工程圖文的「目錄與送審清單」，並未包含各設備實際的規格書或型錄內容。因此，關於流量計的「廠牌」、「型號」與「產地」在這些文件中皆**未提及**。

不過，從文件名稱中可以確認以下系統與設備有使用到流量計相關元件，詳細條列如下：

*   **磁力流量計 (Magnetic Flowmeter)** [1]
    *   1. 廠牌：未提及
    *   2. 型號：未提及
    *   3. 產地：未提及
    *   4. 用在哪：海水電解系統 (Seawater Electrolysis System)

*   **流量指示開關 (Flow Indicator Switch)** [1]
    *   1. 廠牌：未提及
    *   2. 型號：未提及
    *   3. 產地：未提及
    *   4. 用在哪：海水電解系統 (Seawater Electrolysis System)

*   **流量測量設備 (Flow Rate Measuring Device)** [1]
    *   1. 廠牌：未提及
    *   2. 型號：未提及
    *   3. 產地：未提及
    *   4. 用在哪：連續排放監測系統 (Continuous Emission Monitoring System, CEMS)

*   **主流量元件/孔板/文氏管 (Primary Flow Elements, Orifices, Venturi Tube)** [1]
    *   1. 廠牌：未提及
    *   2. 型號：未提及
    *   3. 產地：未提及
    *   4. 用在哪：除礦水儀控系統 (KDE01) 及 廢水處理儀控系統 (Wastewater Treatment System, KWE01)

*   **流量孔板 (Flow Orifices, EM85)** [2]
    *   1. 廠牌：未提及
    *   2. 型號：未提及
    *   3. 產地：未提及
    *   4. 用在哪：一號機組 (Unit 1) 相關設備

*   **磁力流量計 (Magnetic Flow Meter, EN01)** [2]
    *   1. 廠牌：未提及
    *   2. 型號：未提及
    *   3. 產地：未提及
    *   4. 用在哪：一號機組 / 10號機組儀控系統 (Unit 1 / Unit 10 Instrumentation)

*   **流量噴嘴 (Flow Nozzle, EN01)** [2]
    *   1. 廠牌：未提及
    *   2. 型號：未提及
    *   3. 產地：未提及
    *   4. 用在哪：一號機組儀控系統 (Unit 1 Instrumentation)

*   **流量元件 (Flow Element)** [3]
    *   1. 廠牌：未提及
    *   2. 型號：未提及
    *   3. 產地：未提及
    *   4. 用在哪：SCR脫硝分析儀系統 (Selective Catalytic Reduction Analyzer System)

*   **流量開關 (Flow Switch)** [3]
    *   1. 廠牌：未提及
    *   2. 型號：未提及
    *   3. 產地：未提及
    *   4. 用在哪：水汽循環與熱回收煉汽爐之化學加藥系統 (Chemical Feed System of WSC and HRSG)

如果您需要知道確切的廠牌與型號，需要進一步查閱上述對應文號的「Data Sheet (資料表)」、「Catalog (型錄)」或「EOMR (製造完工報告)」。需要我幫您從雲端硬碟中搜尋這些特定文號的實際檔案嗎？

## Demin Polish除礦水精製系統 檔案

根據您提供的系統資料，我為您彙整了所有提及的流量計（包含流量傳送器與轉子流量計），並依據您的要求列出其廠牌、型號、產地及應用位置。

以下是詳細的條列式清單：

**1. Emerson 3051C 系列壓差式流量傳送器**
*   **廠牌**：Emerson (Rosemount) [1, 2]。
*   **型號**：3051C / 3051CD 系列 [1, 3]。
*   **產地**：未提及 [1, 3]。
*   **用在哪**：用於 CVP-A/B/C 系統的軸封水進水流量測量 (SEAL WATER INLET FLOW) [1, 4, 5]，以及 WBVP-A/B 系統的軸封水進水流量測量 [3, 6]。

**2. Emerson 3051CFA 系列阿牛巴流量傳送器 (Annubar Flow Meter)**
*   **廠牌**：Emerson (Rosemount) [2, 7, 8]。
*   **型號**：3051CFA 系列 (例如型號 3051CFADL040ZSUFS1A1... 等) [7, 9]。
*   **產地**：未提及 [7, 8]。
*   **用在哪**：用於除礦水淨化系統 (Demin Water Polishing System) 的 Block 1、Block 2、Block 3 的總進水流量 (System Inlet Flow) 與總出水流量 (System Outlet Flow) 測量 [7, 8, 10, 11]。

**3. Emerson 3051CFC 系列緊湊型孔口板流量傳送器 (Compact Conditioning Flow Meter)**
*   **廠牌**：Emerson (Rosemount) [2, 12, 13]。
*   **型號**：3051CFC 系列 (例如型號 3051CFCDCS030N065033... 等) [12, 13]。
*   **產地**：未提及 [12, 13]。
*   **用在哪**：用於除礦水淨化系統中各區塊 (Block 1/2/3) 的混床 A、混床 B 出水流量測量 (MBP Train A/B outlet flow) [12, 14]，以及樹脂再生進水流量測量 (Regen inlet flow) [15, 16]。

**4. Emerson 8750W 系列電磁流量計 (Magnetic Flowmeter)**
*   **廠牌**：Emerson (Rosemount) [17, 18]。
*   **型號**：8750WDMT2A1FTSA030FA1M4C1G1Q4Q8P05Q5 [17]。
*   **產地**：未提及 [17, 18]。
*   **用在哪**：用於除礦水淨化系統的廢水排放區，量測中和泵浦的排放流量 (Neutralisation pumps discharge flow) 並提供累積流量加總功能 [17-20]。

**5. KOMETER 轉子流量計 (Rotameter)**
*   **廠牌**：KOMETER (Korea Flow Meter Ind. Co., Ltd) [21, 22]。
*   **型號**：GA-101 [21-23]。
*   **產地**：韓國 (Korea) [22, 23]。
*   **用在哪**：用於 CVP-A/B/C 系統的排放端，作為旋轉流量計 (ROTAMETER FLO / DISCHARGE FLOW) [21, 23, 24]。

**6. GF (Georg Fischer) 面積式轉子流量計 (Variable Area Flow Meter)**
*   **廠牌**：GF (George Fischer) [25, 26]。
*   **型號**：335 型 / S710 型 (包含 VAFM 500L/H、VAFM 2500L/H、VAFM 6000L/H，料號如 199335101 等) [25-28]。
*   **產地**：未提及 [25, 26]。
*   **用在哪**：用於除礦水淨化系統 (DWPS) 的化學加藥槽區；主要監控鹽酸 (HCl) 加藥流量、鹽酸稀釋水流量、氫氧化鈉 (NaOH) 加藥流量，以及氫氧化鈉稀釋水流量。此流量計同時附有磁簧極限開關以觸發低流量警報 [25, 27-31]。

**7. Dwyer 流量指示計 (Rate-Master Flowmeter)**
*   **廠牌**：Dwyer [32]。
*   **型號**：Rate-Master Flowmeter 系列 (如 RMA / RMB / RMC，料號 30548316) [32-34]。
*   **產地**：未提及 [32, 33]。
*   **用在哪**：安裝於 Mettler Toledo 水質分析儀 (量測導電度、比導電度、陽離子導電度) 的取樣盤上，作為水樣流通池 (Flow Cell) 前端的取樣水流量指示 [32, 35-37]。

**8. NASH 壓縮機/真空泵系統附屬流量計 (Mass-flow / Volume flow meter)**
*   **廠牌**：NASH (A Gardner Denver Product 設備之附屬組件) [38, 39]。
*   **型號**：未提及 (屬 2BE1 型壓縮機系統之附屬儀表) [39, 40]。
*   **產地**：未提及 [39, 40]。
*   **用在哪**：用於 NASH 壓縮機管線，量測工作軸封液 (Seal liquid) 供應線及外部沖洗液 (Flushing liquid) 供應線的流量 (圖面編號 D14 與 E14) [39-41]。

*(備註：系統中另有零星如緊急沖淋洗眼器使用的「流量開關 FSLL」，因其主要功能為觸發點開關而非實際讀數之流量計，故未在此流量計清單中詳細列出。)*

需要我進一步為您整理這些流量計在 DCDAS（分散式控制系統）中的警報設定值或通訊清單嗎？

## Sampling 取樣系統 

*   **廠牌**：ABB [1]
*   **型號**：A6231/CN61IN [1]
*   **產地**：未提及 [1]
*   **用在哪**：用於多個系統的分析儀取樣流量監測（Analyser Flow），包含熱回收鍋爐（HRSG）各段高/中/低壓汽鼓與蒸汽、高壓分離器排水，以及水與蒸汽循環系統（W/S-Cycle）的冷凝水泵排放集管、輔助蒸汽與冷凝器補水等取樣線 [1-5]。

*   **廠牌**：ABB [1]
*   **型號**：A6231/CN71IN [1]
*   **產地**：未提及 [1]
*   **用在哪**：用於分析儀取樣流量監測（Analyser Flow），主要配置於熱回收鍋爐（HRSG）低壓與中壓汽鼓，以及冷凝水泵排放集管等特定的取樣線上 [6-8]。

*   **廠牌**：ABB [9]
*   **型號**：A6131/CP41IF [9]
*   **產地**：未提及 [9]
*   **用在哪**：熱井取樣系統（Hotwell Sampling System），安裝於冷凝器1與2的各分區（Condenser Zone 1A, 1B, 2A, 2B），作為樣本流量指示與監測（Sample Flow） [9-12]。

*   **廠牌**：ABB [5]
*   **型號**：A6231/CP41IA [5]
*   **產地**：未提及 [5]
*   **用在哪**：熱井取樣系統（Hotwell Sampling System），同樣裝設於冷凝器1與2的各分區（Condenser Zone 1A, 1B, 2A, 2B），用於樣本流量監測（Sample Flow） [5, 10, 13, 14]。

*   **廠牌**：ABB [1]
*   **型號**：05ABC [1]
*   **產地**：未提及 [1]
*   **用在哪**：用於各個取樣冷卻器的冷卻水流量監測（Sample Cooler Flow），包含 HRSG 的高/中/低壓汽鼓與蒸汽、高壓分離器排水、省煤器水（Economiser Water），以及水與蒸汽循環系統（W/S-Cycle）的輔助蒸汽取樣冷卻器 [1, 15-18]。

*   **廠牌**：Flowpoint [19]
*   **型號**：SFS-020-2 / SFS-015-2 [19, 20]
*   **產地**：未提及 [19]
*   **用在哪**：作為各取樣線主冷卻水出口的流量指示器（Flow indicator – Primary coolant outlet） [19, 20]。

*   **廠牌**：Lovibond (Tintometer) [21, 22]
*   **型號**：Rotometer, 19806-087 (測量範圍 25 至 100 ml/min) [21]
*   **產地**：未提及 [21]
*   **用在哪**：作為 PTV 1000 濁度分析儀的流體管理模組配件（Fluidics Manager），用於控制及指示進入分析儀的微量流量 [21]。

請問您需要進一步了解這些流量計在管線上的配置圖面資訊，或是特定取樣線的流量警報設定值嗎？

## 新竹高島縱走：魔幻杉林與雲海全攻略

**Continuing the Scan**

I'm now methodically reviewing a new batch of sources, including restaurant reviews, hiking logs, travel blogs, and a mountain entry platform. I'm expanding my net to include any potential indirect references. Specifically, the weather data may hint at industrial activity that could impact flow meter use, though the likelihood is low. I'm paying close attention to any peripheral mention of businesses.




## 合約

根據所有提供的來源文件，合約規範在全廠多個系統與設備中皆有要求設置流量計（Flow meter / Flow transmitter），但**所有文件中均「未提及」任何流量計的廠牌、型號與產地**。

為符合您的格式要求，以下將廠內有用到流量計的系統與位置進行條列式清晰呈現：

**1. 天然氣與燃料氣系統 (Natural Gas & Fuel Gas System)**
*   1. 廠牌：未提及
*   2. 型號：未提及（規範僅要求為多路超音波流量計 Multi-path ultrasonic type 等）[1, 2]
*   3. 產地：未提及
*   4. 用在哪：天然氣計量站 [2]、通往各氣渦輪機的燃料氣計量管線 [3]、燃料氣區域的燃氣超音波流量計 [1]。

**2. 鍋爐連續排放與閃槽系統 (Continuous Blowdown & Flash Tanks)**
*   1. 廠牌：未提及
*   2. 型號：未提及
*   3. 產地：未提及
*   4. 用在哪：用於測量連續排放流量，以及測量從閃槽（flash tanks）回收的閃式蒸汽流量 [4]。

**3. SCR 系統 (Selective Catalytic Reduction System)**
*   1. 廠牌：未提及
*   2. 型號：未提及
*   3. 產地：未提及
*   4. 用在哪：每個稀釋空氣風扇的供應管線上（dilution air supply line） [5]。

**4. 凝結水與全廠水量平衡系統 (Condensate & Plant Water Balance System)**
*   1. 廠牌：未提及
*   2. 型號：未提及（部分包含流量噴嘴 flow nozzle）[6]
*   3. 產地：未提及
*   4. 用在哪：安裝於軸封蒸汽冷凝器下游（downstream of gland steam condenser） [6]；以及為了進行全廠水量平衡，安裝於凝結水系統、鍋爐給水系統、生水系統、取樣分析與監測系統等進出口 [7]。

**5. 除礦水系統 (Demineralized Water System)**
*   1. 廠牌：未提及
*   2. 型號：未提及（部分要求包含 316 不鏽鋼孔口板、差壓傳送器及流量積分器）[8, 9]
*   3. 產地：未提及
*   4. 用在哪：除礦水輸送泵出口共用集管 [10]、進入冷凝器的進水管線 [11]、淡化水槽出口、生水槽出口、各除礦水儲存槽出口及流出用於再生的管線、活性碳過濾器入口、弱酸/弱鹼離子交換器入口、混床交換器出口 [8, 9]、酸及鹼稀釋水管線、再生/稀釋水泵共用出口、廢水坑泵出口等 [12]。

**6. 飲用水系統 (Potable Water System)**
*   1. 廠牌：未提及
*   2. 型號：未提及
*   3. 產地：未提及
*   4. 用在哪：汽輪機房、主控制室、氣渦輪機房、除礦水處理廠、SCR稀釋槽、345/161kV GIS廠房與開關場電氣室、循環水泵房等各建築物飲用水的分流管（branch header） [13, 14]。

**7. 回收水處理系統 (Recovery Water Treatment System)**
*   1. 廠牌：未提及
*   2. 型號：未提及
*   3. 產地：未提及
*   4. 用在哪：各過濾器進水管、回收水槽進水管、1號回收水傳輸泵出口共用集管 [15]。

**8. 廢水處理系統 (Wastewater Treatment System)**
*   1. 廠牌：未提及
*   2. 型號：未提及（部分指定為符合環保署法規的電磁式流量計 magnetic type flow meter）[16, 17]
*   3. 產地：未提及
*   4. 用在哪：生活廢水/含油廢水/化學廢水/高濃度廢水入口、處理後水排放至EPA取樣坑、雨水儲存池、高級廢水處理系統、回收水儲存槽進出口、不合格流出水回流、污泥濃縮機回流、油水分離器出口、各均衡池泵出口、脫水機進料/清洗泵出口、過濾器反洗泵出口等 [16, 17]。

**9. 逆滲透(RO)、超濾(UF)及海水淡化系統**
*   1. 廠牌：未提及
*   2. 型號：未提及（部分指定為電磁式流量指示傳送器 electromagnetic flow indicating transmitter）[18, 19]
*   3. 產地：未提及
*   4. 用在哪：第一與第二道 RO 高壓泵共用入口 [18, 19]、UF 超濾系統進出口及反洗泵出口、第一與第二道 RO 設備排放口及產品水回流管、RO 處理水/進水/產品水輸送泵出口 [19-21]、滷水緩衝槽進出口、蒸發器與結晶器相關泵出口、除氧器出口、海水輸送泵出口、廢水坑泵出口，以及過濾水至過濾系統管線等 [22-26]。

**10. 循環水監測系統 (CWMS) 與其他出口**
*   1. 廠牌：未提及
*   2. 型號：未提及
*   3. 產地：未提及
*   4. 用在哪：循環水監測系統（CWMS）設備清單中包含的流量測量傳送器 [27]；以及消防或自來水系統的出口共用集管（outlet common header） [28]。

## SICK GMS800 FIDOR 碳氫化合物分析儀操作手冊

根據來源文件，以下是所有提及的流量計（或流量感測器）的詳細資訊。為您整理成條列式如下：

**1. SICK FLOWSIC 系列超音波氣體流量計**
*   **廠牌：** SICK [1]
*   **型號：** FLOWSIC300、FLOWSIC500、FLOWSIC600 [1]
*   **產地：** 德國（Germany）[2]
*   **用在哪？：** 未提及具體安裝系統位置，僅列於 SICK 產品型錄中，作為一般氣體流量測量使用（其中 FLOWSIC500 帶有體積轉換選項）[1]。

**2. TriOS 水質分析單元流量感測器 (Flow rate sensor)**
*   **廠牌：** TriOS [3]
*   **型號：** 未提及 [4]
*   **產地：** 德國（Germany）[3]
*   **用在哪？：** 用於船舶廢氣脫硫系統 (EGCS) 的水質分析單元 (Water Analyzer Unit, WAU) 內部。連接於 TriBox3 控制器的 COM Port 4，用於監測水流量 [3-5]。

**3. Katronic 流量計**
*   **廠牌：** Katronic [6]
*   **型號：** 未提及 [6]
*   **產地：** 未提及 [6]
*   **用在哪？：** 作為經銷商 (Thorne & Derrick) 提供的製程儀錶產品，用於工業製程、爆炸性氣體環境及危險區域 (Hazardous Areas) [6, 7]。

**4. KROHNE 流量計**
*   **廠牌：** KROHNE [6]
*   **型號：** 未提及 [6]
*   **產地：** 未提及 [6]
*   **用在哪？：** 作為經銷商 (Thorne & Derrick) 提供的製程儀錶產品，用於工業製程、爆炸性氣體環境及危險區域 [6, 7]。

**5. EGCS CEMS 校正用流量計**
*   **廠牌：** 未提及 [8, 9]
*   **型號：** 未提及 [8, 9]
*   **產地：** 未提及 [8, 9]
*   **用在哪？：** 用於 EGCS 系統的 CEMS（連續排放監測系統）設備。在執行 SO2 或 CO2 氣體的零點 (Zero Point) 及參考點 (Reference point) 校正時，操作人員需透過此流量計將標準氣體的流量調節並穩定在約 60 L/H [8, 9]。

**6. GMS800 氣體模組內的流量感測器 (Gas flow sensor)**
*   **廠牌：** 未提及（為 SICK 設備之內部感測模組零件）[10]
*   **型號：** 未提及 [10]
*   **產地：** 未提及 [10]
*   **用在哪？：** 內建於 GMS800 系列氣體分析儀的氣體模組 (Gas module) 中。用於測量及自動監測樣品氣體 (Sample gas) 的體積流量（測量範圍 0…100 l/h），當流量過低（如低於設定幫浦容量的 90%）時會觸發警報並自動關閉氣體幫浦以保護系統 [10-12]。

**7. MAC800 多成份分析系統內部流量計 (Flowmeters / Flow indicator system)**
*   **廠牌：** 未提及 [13, 14]
*   **型號：** 未提及 [13, 14]
*   **產地：** 未提及 [13, 14]
*   **用在哪？：** 安裝於 MAC800 分析系統的控制機櫃內部。用於測試氣體 (Test gas) 饋送至探頭時的流量監測，以及旁路 (bypass) 的流量監測指示 [13-15]。

## 黃仁勳：生成式 AI 時代與輝達計算平台未來展望

**Refining Exclusion Criteria**

I'm now refining how to handle missing data and sources that don't mention flow meters. If a specific detail isn't present, I'll indicate "未提及". If "流量計" is entirely absent, the answer will be "無". I'm also preparing to provide citations to the original sources. I have checked a number of sample sources, confirming the absence of flow meter mentions in Samsung's business reports.




## 興達電廠氨氣儲存與廢水處理系統設計圖說

根據所有來源文件，目前找到的流量計資訊如下：

**氨水溶液質量流量計（Aqueous Ammonia Solution Mass flow / Coriolis Flow Meter）**[1], [2]
*   **1. 廠牌：** 未提及（文件中僅在查驗程序的標題提及「MMI Coriolis Meter」，但查驗表單中的製造商與廠牌欄位皆未填寫）[2], [3]
*   **2. 型號：** 未提及（查驗表單的型號欄位為空白，僅在表單的確認問題中提及核心處理器可能為 Model 700 或 800）[2], [3]
*   **3. 產地：** 未提及
*   **4. 用在哪：** 用於**氨水設備滑橇（Ammonia Skid）**，負責量測氨水溶液的質量流量。相關的設備標籤包含 G11HSD10BF101 與 G12HSD10BF101 [1]。

*(註：除上述科氏力流量計外，來源文件中僅提及了「流量開關 Flow Switch」與洗眼器供應商提供的「流量指示器 Flow Indicator」，未再提及其他流量計設備 [4], [5]。)*

請問您是否需要我進一步為您彙整其他類型的儀表（例如：液位計、壓力傳送器或氣體分析儀）的相關資訊清單？

## CEP冷凝水泵

根據所有提供的來源文件，系統中確實有提到使用流量計或流量指示器，但文件中**完全沒有提供任何廠牌、型號與產地資訊**。

以下是文件中提及的流量計及其應用位置的詳細整理：

*   **1. 電磁流量計 (Electromagnetic flow meters)**
    *   **廠牌：** 未提及
    *   **型號：** 未提及
    *   **產地：** 未提及
    *   **用在哪？：** 原廠性能測試台 (Test bed)。用於泵浦出廠前進行性能測試時測量流量 [1-3]。文件中也提到校正清單中包含流量儀表（編號 005-008）[4, 5]。

*   **2. 視覺流量指示器 / 流量計 (Visual flow indicator / Flowmeter)**
    *   **廠牌：** 未提及
    *   **型號：** 未提及
    *   **產地：** 未提及
    *   **用在哪？：** 泵浦的軸封水管線 (Sealing Water pipe) 與循環管線中。用於確認是否有足夠的液體循環，防止機械軸封損壞（圖面標籤如：C10LCC10BF005 等）[6-10]。

*   **3. 流量元件 (Flow element)**
    *   **廠牌：** 未提及
    *   **型號：** 未提及
    *   **產地：** 未提及
    *   **用在哪？：** 泵浦主出水系統管線中。在管線壓力降計算書中被列為產生 0.7 bar 壓降的管線元件 [11]。

需要我為您尋找其他儀表（例如：溫度傳送器、壓力計、震動感測器）的廠牌與型號清單嗎？（文件中針對這些儀表有提供較詳細的廠牌如 WIKA, ABB, Bently Nevada 等）。

## FWP中高壓飼水泵

以下是來源文件中提到的流量計（Sight Flow Indicator / 視流器）詳細資訊：

*   **第一款流量計**
    1. **廠牌**：V AUTOMAT [1]
    2. **型號**：40S-SFI-F-A-1-F1-4 [1]
    3. **產地**：未提及 [1, 2]
    4. **用在哪**：冷卻水管線（COOLING WATER LINE） [2]

*   **第二款流量計**
    1. **廠牌**：KLINGER [3]
    2. **型號**：KLINGER DESIGN [3]
    3. **產地**：未提及 [3, 4]
    4. **用在哪**：泵浦 Plan 23 密封沖洗系統的冷卻水回流管線（PUMP PLAN 23 C.W. RETURN FLOW） [4]

*   **第三款流量計**
    1. **廠牌**：BH DESIGN（Baker Hughes 客製化設計） [5, 6]
    2. **型號**：BH DESIGN [5, 6]
    3. **產地**：未提及 [7, 8]
    4. **用在哪**：
        * 電動馬達的軸承排油出口（EL. MOTOR BEARINGS DISCHARGE OUTLET FLOW） [7]
        * 泵浦的軸承排油出口（PUMP BEARINGS DISCHARGE OUTLET FLOW） [8]

## 機組控制系統DCS試運轉手冊

根據提供的來源文件與對話紀錄，系統中有使用多款流量計相關設備。以下為您條列式詳細整理各流量計的資訊：

**1. 科氏力質量流量計 (Coriolis Mass Flow Meter)**
*   **廠牌：** Emerson (Micro Motion) [1, 2]
*   **型號：**
    *   感測器：CMFHC2 系列（文件中具體紀錄之料號為 `CMFHC2M818N2BIEZZXMCRTHTD1CV01PHSP_34270` 等） [1-3]。
    *   傳送器：2700 系列（具體紀錄之料號為 `2700R12BBIEZSXPH_07244`） [1-3]。
*   **產地：** 未提及（註：校正報告中僅標示校正標準追溯至 NIM-China 中國、NIST-USA 美國、VSL-The Netherlands 荷蘭等國家計量機構，但未明確標示該設備的實際製造地） [4, 5]。
*   **用在哪？：** 用於燃氣燃料流量測量系統（0639 - FUEL GAS FLOW MEASUREMENT SYSTEM），相關設備標籤為 `96FM-4` [6-8]。

**2. 流量監測器 / 流量開關 (Flow Monitor / Flow Switch)**
*   **廠牌：** Fluid Components International LLC (FCI) [9, 10]
*   **型號：** FS10A（文件中列出的具體零件編號包含：`FCI-02592110B0A`、`FCI-050-01173`、`299-00299`、`022311-100A`、`022311-200A` 等） [9, 11-13]。
*   **產地：** 未提及 [9, 11-13]。
*   **用在哪？：** 用於危險氣體偵測系統（Hazardous Gas Detection System）的吸氣式偵測盤中，負責監控取樣管線的空氣流量是否正常。設備標籤包含 `96GDHT-FT-1A`、`96GDHT-FT-1B` 等 [9, 10, 14]。

**3. 可變面積流量計 / 視覺流量指示器 (Variable Area Flow Meter / Visual Flow Gauge)**
（文件中針對此應用列出了三種可替換的廠牌與型號）
*   **選項 A：**
    *   **廠牌：** Swagelok [15-17]
    *   **型號：** VAF-G2-2466-3-0（或標記為 VAF-G2-2466-3-0-Y） [15-17]
    *   **產地：** 未提及 [15-17]
    *   **用在哪？：** 危險氣體偵測系統，作為量程 0-10 SCFH 的視覺流量指示。設備標籤包含 `SCFST-VAF-1A`、`SCFST-VAF-1B` [15-17]。
*   **選項 B：**
    *   **廠牌：** Dwyer [15, 16]
    *   **型號：** VA25437 [15, 16]
    *   **產地：** 未提及 [15, 16]
    *   **用在哪？：** 危險氣體偵測系統的 0-10 SCFH 視覺流量指示 [15, 16]。
*   **選項 C：**
    *   **廠牌：** Matheson [15]
    *   **型號：** FM-1000 [15]
    *   **產地：** 未提及 [15]
    *   **用在哪？：** 危險氣體偵測系統的視覺流量指示 [15]。

**4. 氫氣流量積算儀 (Hydrogen Gas Flow Totalizer)**
*   **廠牌：** 未提及 [18, 19]
*   **型號：** 未提及 [18, 19]
*   **產地：** 未提及 [18, 19]
*   **用在哪？：** 用於發電機氫氣盤（G2B0 - GENERATOR HYDROGEN PANEL），負責氫氣系統的流量統計，設備標籤為 `FQIC-2950` [18, 19]。

## Block1系統說明書

*   **超音波流量計 (Ultrasonic Meter)** [1]
    1. **廠牌**：RMG [1]
    2. **型號**：GT400 [1]
    3. **產地**：未提及 [1]
    4. **用在哪**：用於燃料氣體計量設備 (Fuel Gas Metering Equipment)，安裝於計量站以測量天然氣的消耗量（標籤號：`C00EKU10/20/30BF001`）[1, 2]。

*   **氨氣供應流量傳送器 (Ammonia Supply Flow Transmitter)** [3]
    1. **廠牌**：Micro Motion [3]
    2. **型號**：F025S113CZAIEZZZZUA / 4200I12ABIAZZZAATG [3]
    3. **產地**：未提及 [3]
    4. **用在哪**：用於選擇性催化還原 (SCR) 系統的氨氣供應管線，負責監控注入的氨氣流量（標籤號：`=G11HSD10BF101`）[3]。

*   **熱氣再循環皮托管流量計 (Hot Gas Re-circulation Pitot Tube Flowmeter)** [3]
    1. **廠牌**：Rosemount / Dwyer [3]
    2. **型號**：3051SMV3M12G3R2E11A1AC2K7M5Q4 (Rosemount) / DS-400 (Dwyer) [3]
    3. **產地**：未提及 [3]
    4. **用在哪**：用於 SCR 系統的熱氣再循環管線（稀釋風扇出口處），負責測量用於稀釋氨氣的熱空氣/廢氣流量（標籤號：`=G11HSD11BF101`, `=G11HSD11BF102`）[3]。

*   **緊急沖洗與洗眼器流量計 (Safety Shower & Eyewash Flow Transmitter)** [4]
    1. **廠牌**：Rosemount [4]
    2. **型號**：8732EMT2A1K7M4 / 8705TSA010C1M0K7B3 [4]
    3. **產地**：未提及 [4]
    4. **用在哪**：用於 SCR 氨氣區的緊急淋浴與洗眼器供水管線上，當設備被啟動時偵測水流並觸發警報（標籤號：`=G11QLQ10BF101`）[4]。

*   **連續排放氣體流量計 (Gas Flow Rate Measuring Device)** *(來源：歷史對話紀錄)*
    1. **廠牌**：SICK
    2. **型號**：FLOWSIC100
    3. **產地**：未提及
    4. **用在哪**：用於連續排放監測系統 (CEMS)，安裝於煙囪上以監測排氣流量（標籤號：`C10/20/30CKH01BF002~03`）。

請問您想進一步了解其中哪一款流量計的詳細儀表規格，或是它在系統中的控制與保護邏輯呢？

## GE燃氣發電系統自動程序控制說明文件

在來源文件中，有提到以下用於量測流量的系統模組與感測器。但由於本文件為控制系統的「自動順序（Auto Sequence）」邏輯描述，主要聚焦於系統啟停條件與控制步驟，因此硬體設備的廠牌、型號與產地資訊皆未包含在內。

以下為文件中提及的流量計相關設備：

*   **燃氣流量計模組 (Fuel Gas Flowmeter Skid)**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪？**：屬於全廠公用系統的一部分（設備代號 C00EKU00KC100），在電廠啟動與停機的自動順序過程中，由群組控制系統（Group control）負責監控並發測其啟動與關閉狀態 [1, 2]。

*   **高壓蒸汽流量計/感測器 (Flow HP steam HRSG outlet)**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪？**：安裝於熱回收鍋爐（HRSG）的高壓蒸汽出口（訊號代號如 G11LBA11BF901_ACT_VALUE）。其量測到的流量數值，會被控制系統用來判斷汽輪機（ST）是否達到允許啟動、進入正向流（forward flow）以及 IPC 控制模式的外部條件 [3-5]。

*   **低壓蒸汽流量計/感測器 (Flow LP steam HRSG outlet)**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪？**：安裝於熱回收鍋爐（HRSG）的低壓蒸汽出口（訊號代號如 G11LBA61BF901_ACT_VALUE）。其量測到的流量數值，被用作判斷汽輪機（ST）是否允許進行低壓進汽（LP admission）的外部條件之一 [6]。

由於目前提供的文件缺乏硬體規格細節，需要我幫您在 Google Drive 或網路上進一步搜尋該電廠（興達電廠）的管線與儀表圖（P&ID）或設備規格書，來尋找確切的廠牌與型號嗎？

## GT概念學習資料

以下是綜合來源文件與我們先前對話紀錄中提及的流量計（包含具備流量測量功能的傳送器與指示器）詳細列表：

*   **Swagelok (變面積式流量計)**
    1.  **廠牌**：Swagelok [1-3]。
    2.  **型號**：VAF-G2-2466-3-0-Y（型錄亦涵蓋 G 系列玻璃管與 M 系列金屬管型號）[1-3]。
    3.  **產地**：未提及。
    4.  **用在哪？**：作為現場「流量指示器（Flow Indicator）」，儀表標籤為 CKB01BF003 與 CKB01BF004 [1, 2]。適用於分析儀器應用與中低流量流體的視覺監控。

*   **Micro Motion / Emerson 集團 (科氏力質量流量計)**
    1.  **廠牌**：Micro Motion (Emerson) [4-6]。
    2.  **型號**：傳送器型號為 2700R12BBIEZSX_07244PH；感測器型號為 CMFHC2M818N2BIEZZX_34270MCRTHTD1CV01PHSP [4-6]。
    3.  **產地**：未提及。
    4.  **用在哪？**：應用於燃料氣流量測量系統（Fuel Gas Flow Measurement System，系統 MLI 0639），儀表標籤為 96FM-4 與 MG2-4 [4-6]。

*   **McCrometer (晶圓錐型流量計)**
    1.  **廠牌**：McCrometer [7]。
    2.  **型號**：VH02-A1SN3-M [7]。
    3.  **產地**：未提及。
    4.  **用在哪？**：應用於燃氣輪機的水洗系統（Water Wash System），負責監測水洗管線中清洗水的體積流量，儀表標籤為 WW-FM-1 [7]。

*   **Hedland (目視流量計)**
    1.  **廠牌**：Hedland [8, 9]。
    2.  **型號**：H883S-030 [8]。
    3.  **產地**：未提及。
    4.  **用在哪？**：用於水基流體（Water-Based-Fluids）的流量指示，具體安裝於清潔劑槽排放口（Detergent Tank Discharge），儀表標籤為 FI-WW-1 [8, 9]。

*   **Honeywell (氣體/流量傳送器)**
    1.  **廠牌**：Honeywell [10, 11]。
    2.  **型號**：XNX/Optima [10, 11]。
    3.  **產地**：未提及。
    4.  **用在哪？**：安裝於透平機箱通風管道（Turbine Compartment Ventilation Duct），作為流量傳送器以監測取樣氣流，並結合紅外線感測器進行可燃危險氣體偵測，儀表標籤為 96HTF-1A 與 96HTF-1B [10-12]。

*   **Emerson Rosemount (差壓式流量傳送器與整合型流量計)**
    1.  **廠牌**：Emerson (Rosemount) [13, 14]。
    2.  **型號**：
        *   具體使用型號：3051CD2A02A1JH2K8M4Z1 [13]。
        *   型錄涵蓋型號：2051CF / 3051CF 系列（包含 CFA 阿牛巴流量計、CFC 緊湊型孔板、CFP 整合型孔板流量計）[14-17]。
    3.  **產地**：未提及。
    4.  **用在哪？**：3051CD 型號具體配置為水洗幫浦排放口（Water Wash Pump Discharge）的流量傳送器，儀表標籤為 96WW-5 [13]。型錄中的 CF 系列則廣泛提供氣體、液體與蒸汽的流量測量解決方案 [15, 18]。

*   **Endress+Hauser (E+H) (熱質式質量流量計)** 
    1.  **廠牌**：Endress+Hauser (E+H)。
    2.  **型號**：t-mass 65F。
    3.  **產地**：未提及。
    4.  **用在哪？**：作為氫氣（H2）流量累加傳送器（Flow Totalizer），用於工業氣體與壓縮空氣的直接質量流量測量。*(此項源自對話紀錄資訊)*

*   **Mid-West Instrument (具備流量監測功能之差壓計)**
    1.  **廠牌**：Mid-West Instrument [6, 19, 20]。
    2.  **型號**：Model 130, Model 140 [6, 19, 21, 22]。
    3.  **產地**：美國 (USA) [21, 22]。
    4.  **用在哪？**：在系統清單中主要作為濾網與風扇的差壓指示器（如標籤 PDI-292、PDI-PH-2 等）[6, 19]；但其原廠型錄特別指出，該設備可選配「平方根刻度盤（Square Root dials）」及「流量刻度（Flow Scales）」，直接應用於流量監測與平衡（Flow Monitoring & Balancing）[20, 22]。

## ST汽輪機本體與蒸汽旁通說明

根據您提供的來源文件，各系統中確實有使用多個流量計，但由於這些文件主要為系統與操作說明（System Description / Operating Description），側重於控制邏輯與設備配置，因此並未包含採購或製造商的詳細資訊。

以下為您整理文件中所有提及的流量計資訊：

*   **1. 廠牌：** 未提及
*   **2. 型號：** 未提及
*   **3. 產地：** 未提及
*   **4. 用在哪？（系統、設備或位置）：**
    *   **高/中壓飼水系統 (HP/IP Feedwater System)：** 用於量測氣渦輪機燃料氣體性能加熱器 (GT FGPH) 解耦系統的管線流量，以進行流量控制迴路調節（設備編號：G11/G12EKT50BF001/002/003）[1]。
    *   **高壓汽輪機旁路系統 (HP Turbine Bypass System)：** 用於量測減溫噴水流量，以控制高壓旁路蒸汽的出口溫度（設備編號：G11/G12MAN11BF001/002）[2-4]。
    *   **中壓汽輪機旁路系統 (IP Turbine Bypass System)：** 用於量測減溫噴水流量，搭配熱焓平衡計算，以達到進入冷凝器前所需的蒸汽熱焓與溫度（設備編號：G11/G12MAN31BF001/002）[4, 5]。
    *   **低壓汽輪機旁路系統 (LP Turbine Bypass System)：** 用於量測減溫噴水流量，搭配熱焓平衡計算，以控制低壓旁路蒸汽進入冷凝器前的熱焓與溫度（設備編號：C10MAN61BF001/002）[6, 7]。
    *   **輔助蒸氣系統 (Auxiliary Steam System)：** 用於量測輔助蒸氣減溫器 (Attemperator auxiliary steam) 的噴水質量流量（設備編號：C10/C20/C30LAF31BF001/002）[8, 9]。
    *   **冷再熱蒸汽系統 (Cold Reheat Steam System)：** 配置為高壓汽輪機抽氣 (HP ST Evacuation) 系統的相關儀表（設備編號：C10LBH31BF001/002）[10, 11]。
    *   **熱再熱蒸汽系統 (Hot Reheat Steam System)：** 配置為熱再熱終端減溫器噴水管線的相關儀表（設備編號：G11/G12LAF32BF001/002）[12, 13]。
    *   **低壓蒸汽系統 (LP Steam System)：** 配置為低壓蒸汽管線的相關儀表（設備編號：G11/G12LBA61BF001/002）[14, 15]。
    *   **高壓蒸汽系統 (HP Steam System)：** 配置為高壓蒸汽管線的流量儀表（設備編號：G11/G12LBA11BF001/002），以及高壓終端減溫器噴水管線的流量儀表（設備編號：G11/G12LAE12BF001/002）[16-21]。
    *   **淨排水系統 (Clean Drain System)：** 配置為低壓閃發槽排氣管線減溫器的噴水流量儀表（設備編號：C10LAF71BF001/002）[22, 23]。

若您需要確切的廠牌、型號與產地資訊，建議您可以進一步查閱該專案的**儀表清單 (Instrument Index)** 或**設備資料表 (Data sheets)**。

請問您需要我針對上述某個特定系統（例如：高/中/低壓汽輪機旁路系統）的流量控制邏輯，做更深入的整理與說明嗎？

## GT 專屬儀控系統說明書與技術規範

**Concluding the Review**

I've completed my review of the remaining documents, sources 11 through 17. The search remains fruitless; these documents concern logic diagrams, abbreviations, seismic sensors, pressure sensors, magnetic pickups, short circuit calculations, and thermocouples. They contain generic references like "FE" and "FCV" but lack the specific brand, model, and origin data needed for flow meters. I must reiterate that I have found no extractable information concerning any specific flow meters within the provided documentation.




## AI篩選全黑啟動_格蘭氣封

根據提供的來源文件，文件中確實有提到流量計（流量傳送器，Flow Transmitter / Flow Meter）的使用位置與功能，但這類系統說明與測試計畫文件主要著重於系統控制與標籤號碼，並未涵蓋設備的商業採購資訊。

以下是文件中所提到的流量計詳細資訊：

**1. 輔助蒸汽質量流量傳送器 / 蒸汽流量計 (Auxiliary Steam Mass Flow Transmitters / Steam Flow Meter)**
*   **1. 廠牌：** 未提及 [1-3]
*   **2. 型號：** 未提及 [1-3]
*   **3. 產地：** 未提及 [1-3]
*   **4. 用在哪？：** 用於輔助蒸汽系統中，負責測量輔助蒸汽的質量流量 [1, 2]。具體設備標籤號包含 C10/C20/C30LBG21BF001、C10/C20/C30LBG21BF002、C10LBG10BF001 以及 C10LBG31BF001/002 等 [1, 3-5]。

**2. 減溫注水質量流量傳送器 (Injection Water Mass Flow Transmitters)**
*   **1. 廠牌：** 未提及 [3, 6]
*   **2. 型號：** 未提及 [3, 6]
*   **3. 產地：** 未提及 [3, 6]
*   **4. 用在哪？：** 用於輔助蒸汽系統中，負責測量供應給輔助蒸汽減溫器（Attemperator）的噴水/注水質量流量 [6]。具體設備標籤號包含 C10/C20/C30LAF31BF001 與 C10/C20/C30LAF31BF002 [3, 6]。

文件中僅列出這些流量計的標籤號碼以及其在試運轉計畫（ITPL）中需要進行的預先調試測試（Precommissioning tests）[2, 3]。

您是否需要我協助尋找其他特定設備（如壓力傳送器、溫度傳送器或控制閥）在系統中的位置與標籤號碼？

## 興達電廠燃氣更新計畫：系統操作與安裝手冊

根據來源文件，以下是廠區系統中使用的各類流量計（包含流量指示器與流量傳送器）詳細資訊：

*   **超音波流量計 (Ultrasonic Flow Meter)**
    *   **廠牌**：RMG [1]。
    *   **型號**：GT400 [1]。
    *   **產地**：未提及（文件中僅指出該設備模組供應商為大連派思 Dalian Energas Gas-system Co., Ltd.）[2], [3]。
    *   **用在哪？**：用於燃料氣供應系統中的「燃料氣計量與分析設備」（Fuel Gas Metering and Analyzing Equipment），對應設備標籤包含 C00EKU10/20/30BF001 [2], [4], [1]。

*   **空氣流量指示器 (Flow Indicator)**
    *   **廠牌**：KOMETER（製造商為 KOREA FLOW METER IND.CO.,LTD）[5]。
    *   **型號**：GA-101 [6]。
    *   **產地**：韓國（Korea）[7]。
    *   **用在哪？**：冷凝器空氣移除系統（Condenser Air Removal System），測試流體為空氣，設備標籤包含 C10MAJ20BF002、C10MAJ30BF002 以及 C10MAJ40BF002 [7], [6], [8], [9]。

*   **水用視流器/流量指示器 (Sight Glass)**
    *   **廠牌**：KOMETER（製造商為 KOREA FLOW METER IND.CO.,LTD）[10], [11]。
    *   **型號**：SG-202 [12]。
    *   **產地**：韓國（Korea）[12]。
    *   **用在哪？**：冷凝器空氣移除系統（Condenser Air Removal System），測試流體為水，設備標籤包含 C10MAJ20PG002、C10MAJ30PG002 以及 C10MAJ40PG002 [12], [13], [14], [15]。

*   **整合型流量計與差壓/流量傳送器 (Flowmeters & Differential Pressure Transmitters)**
    *   **廠牌**：Rosemount / Emerson [16], [17]。
    *   **型號**：2051CF 系列流量計（Flowmeters）以及 3051 系列差壓傳送器（搭配孔口板用於流量測量）[18], [19]。
    *   **產地**：新加坡（校正報告中標示出廠工廠為 Factory: Singapore，企業總部位於美國）[20], [19], [21]。
    *   **用在哪？**：廣泛應用於全廠各水與蒸汽系統，例如主冷凝水系統（Main Condensate System）中，對應流量設備標籤包含 C20LCP30BF001 與 C30LCP30BF001 等 [18], [19], [21]。

請問您是否需要進一步查閱特定廠牌（如 KOMETER 或 Rosemount）設備的「校正數據」或「測試滿載流量」等詳細報告？

## Instrument List

根據您提供的所有來源文件，以下為文件中涵蓋到的所有流量計（包含流量傳送器、流量指示計、流量開關及流量元件）之詳細清單，並依據**廠牌**進行分類整理：

*   **廠牌：ABB**
    *   **型號：** A6231/CN61IN, A6231/CN71IN, A6131/CP41IF, A6231/CP41IA, 05ABC [1-3]。
    *   **產地：** 未提及。
    *   **用在哪：** 水汽循環與熱回收鍋爐 (HRSG) 取樣分析系統（包含高/中/低壓蒸汽、凝結水、給水等取樣線之分析儀流量計及取樣冷卻水流量） [1-3]。

*   **廠牌：Ifm electronic**
    *   **型號：** SI5000, SI5002, SA4100 [4-6]。
    *   **產地：** 未提及。
    *   **用在哪：** 水質取樣系統的凝結水、低壓給水、凝汽器各區域之取樣線流量開關；沖洗水主管道 (Purge Water Header) 無流量警報開關 [4-6]。

*   **廠牌：NEW-FLOW (台灣紐浮儀錶)**
    *   **型號：** BF300-GS-M1-A1-A-A-60-4F-0-L-S-0-N-N-2, MF200-T-GS-C1-A-A-60-2F-IP-L-S, BR250S-GS-M1-A1-A-A-60-4F-0-L-S-0-N-N-2, COP (孔口板), PRP (限流板), FF80-50M3/H, FF65-30M3/H, FF20-1.2M3/H, FF40-6M3/H, FS25-R-2-A-2-SPDT-S 等 [7-10]。
    *   **產地：** 未提及。
    *   **用在哪：** 化學加藥系統（氨水、聯氨、磷酸）加藥泵出口流量指示開關與安全淋浴器流量開關 [7, 8]；除礦水、生水與回收水系統之孔口板 (FE) 及限流板 (RO) [9]；RO 濃縮水流量指示器；蒸發器設備除礦水流量開關等 [10]。

*   **廠牌：FINETEK (桓達科技)**
    *   **型號：** SP201-L-BR-A-2-50, SP210 (SPX10000-CACA507MBE-0050) [11, 12]。
    *   **產地：** 未提及。
    *   **用在哪：** 汽機潤滑油傳輸泵出口流量開關 [11]；化學加藥區安全淋浴器與洗眼器之飲用水入口流量開關 [12]。

*   **廠牌：Endress+Hauser (E+H)**
    *   **型號：** PMD75 (差壓型流量傳送器), 65F25-AM4AG1B1BABA (質量流量計), 7F2C50, 7F2C40, 7F2C25, 7F2C80, 7F2C15 (Vortex 渦流流量計) [10, 13, 14]。
    *   **產地：** 未提及。
    *   **用在哪：** 高/中/低壓給水與蒸汽流量、減溫噴水與汽鼓連續沖放流量 [13]；發電機氫氣 (H2) 流量累計傳送器 [14]；RO 系統、蒸發器與凝結水處理系統之管線流量傳送器 [10]。

*   **廠牌：Emerson (艾默生) / Rosemount (羅斯蒙特)**
    *   **型號：** 8750WDMT2A1..., 3051C, 3051CFADL..., 3051CFCDC..., 3051CD2A..., 3051CD3F..., 3051SMV3M... [15-20]。
    *   **產地：** 未提及。
    *   **用在哪：** 海水電解系統 (海水增壓泵、次氯酸鈉產生器、水力漩流器出口) 電磁流量計 [17]；除礦水拋光系統 [20]；凝汽器真空泵 (CVP) 軸封水流量 [19]；燃氣輪機水洗泵出口流量 [15]；SCR系統熱氣體再循環流量 (搭配皮托管) [18]；中壓給水流量傳送器 [16]。

*   **廠牌：Micro Motion (艾默生旗下)**
    *   **型號：** CMFHC2M818N2BIEZZX_34270 (MCRTHTD1CV01PHSP), 2700R12BBIEZSX_07244PH [21]。
    *   **產地：** 未提及。
    *   **用在哪：** 燃氣輪機 (GT) 燃料系統之科氏力質量流量計 [21]。

*   **廠牌：YOKOGAWA (橫河)**
    *   **型號：** EJA110E-JMS4G... (差壓流量傳送器), DY050, DY080, DY100, DY150, DY200, DY250, DY300... (渦流流量計) [22-25]。
    *   **產地：** 未提及。
    *   **用在哪：** 消防水主迴路流量 [26]；除礦水、生水、飲用水、回收水及廢水系統之傳輸泵與管線流量 [22-25]；氨氣稀釋罐流量。

*   **廠牌：KROHNE (科隆)**
    *   **型號：** OPTIFLUX 4050 C, OPTIFLUX 4300 C, IFC050+OPTIFLUX 4050C Integral, DK48/R/RE (轉子流量計) [27-30]。
    *   **產地：** 未提及。
    *   **用在哪：** 海水傳輸泵出口、回收水/廢水/含油廢水傳輸管線 [27, 29]；RO 系統與蒸發器/結晶器給水與沖放電磁流量計 [30]；蒸發器液位沖洗指示；微波塔飲用水流量 [28]。

*   **廠牌：KOMETER (Korea Flow Meter Ind. Co., Ltd.)**
    *   **型號：** KTM-900, KTM-800, DAF, DAF-C, DAF-V, SG-40, PA-20 [31-35]。
    *   **產地：** 韓國 (Korea) [35]。
    *   **用在哪：** 廢水收集系統、UF/RO系統進出水 [31, 33]；過濾器反沖洗、樹脂床再生/稀釋水流量指示 [32]；沖洗水儲槽出口流量開關；溶氣槽廠用空氣入口流量 [34]。

*   **廠牌：Korea Flowmeter (韓國流量計)**
    *   **型號：** GA-101 [35, 36]。
    *   **產地：** 韓國 (Korea) [35]。
    *   **用在哪：** 凝汽器真空泵 (CVP) 之轉子流量計 [36]。

*   **廠牌：PULSAR GREYLINE**
    *   **型號：** DOPPLER TTFM 6.1 [37]。
    *   **產地：** 美國 (USA) [37]。
    *   **用在哪：** 海水電解系統，次氯酸鈉產生器入口流量指示開關 [37]。

*   **廠牌：Panametrics (貝克休斯旗下)**
    *   **型號：** AT6-C1-AT10-8.63..., AT6-C1-AT20-4.5... [38, 39]。
    *   **產地：** 未提及。
    *   **用在哪：** 活性碳過濾器 (ACF) 與超濾 (UF) 反沖洗流量、RO 系統各階段流量、公用廢水 CIP 泵出口之超音波流量傳送器 [38, 39]。

*   **廠牌：AUTROL**
    *   **型號：** APT3100-D [31, 40]。
    *   **產地：** 未提及。
    *   **用在哪：** 樹脂再生/稀釋水、活性碳過濾器反沖洗、RO 系統第二道出水之差壓流量傳送器 [31, 40]。

*   **廠牌：Honeywell (漢威聯合)**
    *   **型號：** FS6-1, XNX-AMSV-NNNNN [41, 42]。
    *   **產地：** 未提及。
    *   **用在哪：** HVAC系統冰水機 (Chiller) 出口低流量開關 [42]；發電機集電環艙/終端設備艙氣體流量傳送器 [41]。

*   **廠牌：FCI (Fluid Components International)**
    *   **型號：** 02592110B0A, FS10-A [41, 43]。
    *   **產地：** 未提及。
    *   **用在哪：** 發電機艙與終端設備艙之通風管路流量傳送器 [41, 43]。

*   **廠牌：Swagelok (世偉洛克)**
    *   **型號：** VAF-G2-2466-3-0-Y [44]。
    *   **產地：** 未提及。
    *   **用在哪：** 發電機通風管路流量指示計 [44]。

*   **廠牌：Dwyer (德威爾)**
    *   **型號：** VA25437, DS-400 (搭配Rosemount傳送器使用) [18, 45]。
    *   **產地：** 未提及。
    *   **用在哪：** 發電機通風管流量指示計 [45]；SCR 系統熱氣體再循環皮托管流量計 [18]。

*   **廠牌：SICK AG (西克)**
    *   **型號：** FLOWSIC100H (包含 S/R UNIT FLSE100-H 與 MCU 控制器) [46]。
    *   **產地：** 未提及。
    *   **用在哪：** 連續排放監測系統 (CEMS) 之煙囪廢氣流速與流量測量 [46]。

*   **廠牌：Samil**
    *   **型號：** SFN (ASME PTC 6 NOZZLE) [47]。
    *   **產地：** 未提及。
    *   **用在哪：** 高壓給水流量噴嘴 (一次側流量元件 FE) [47]。

*   **廠牌：DOOSUNG**
    *   **型號：** DSO-R2 [48, 49]。
    *   **產地：** 未提及。
    *   **用在哪：** 活性碳過濾器 (ACF) 反沖洗、RO 系統出口之孔口板流量元件 (FE) [48, 49]。

*   **廠牌：Hedland**
    *   **型號：** H883S-030 [50]。
    *   **產地：** 未提及。
    *   **用在哪：** 燃氣輪機水洗設備之清潔劑儲槽出口流量指示器 [50]。

*   **廠牌：John Crane**
    *   **型號：** Safeunit [30, 51]。
    *   **產地：** 未提及。
    *   **用在哪：** 公用蒸發器、結晶器、過濾泵、脫水泵及循環泵之軸封水流量指示器 (附開關) [30, 51]。

*   **廠牌：豐杰股份有限公司**
    *   **型號：** PE-Type [52]。
    *   **產地：** 未提及。
    *   **用在哪：** 高分子聚合物 (Polymer) A/B 製備套裝設備之流量指示器 [52]。

*   **廠牌：HJ**
    *   **型號：** H-700DPFC-25A [53]。
    *   **產地：** 未提及。
    *   **用在哪：** 海水電解系統次氯酸鈉加藥泵出口流量指示器 [53]。

*   **廠牌：未提及**
    *   **型號：** SFS-020-2 [54]
    *   **產地：** 未提及
    *   **用在哪：** 水汽循環取樣盤一次冷卻水出口流量指示 [54]。

## HRSG系統說明書

根據所有來源文件的內容，系統中確實有使用多種流量計（Flow meters）、流量指示器（Flow indicators）以及流量開關（Flow switches）。以下為您詳細整理這些設備的資訊：

*   **樣品流量計（Sample flow meters）**
    1. **廠牌**：未提及（註：取樣系統整體供應商為 ABB，但文件未明列此零件廠牌）
    2. **型號**：未提及（僅提供設備標籤，如 G11QUL01BF671 等）[1]
    3. **產地**：未提及
    4. **用在哪？**：水/蒸汽循環與熱回收鍋爐的**取樣系統（Sampling System）**，用於調節與監控進入各水質分析儀的樣品水流量 [1, 2]。

*   **冷卻水流量指示器（Coolant flow indicators）**
    1. **廠牌**：未提及
    2. **型號**：未提及（僅提供設備標籤，如 G11QUL01BF641 等）[3]
    3. **產地**：未提及
    4. **用在哪？**：**取樣系統（Sampling System）**的各冷卻水調節閥下方，透過內部擋板（flap）的移動來顯示冷卻水是否正常流動 [3]。

*   **冷卻水流量開關（Coolant flow switch）**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪？**：**取樣系統（Sampling System）**的冷卻水進水集管中。具有數位顯示功能，當冷卻水流量低於設定值時，會將警報發送至控制系統並關閉樣品管線的電磁閥以提供過熱保護 [4-6]。

*   **加氨系統泵浦切換流量開關（Ammonia Feed Pump Flow Switch）**
    1. **廠牌**：未提及（註：化學加藥系統整體供應商為 NIKKISO，但文件未明列此零件廠牌）
    2. **型號**：未提及（僅提供設備標籤，如 C10QCB25BF601）[7]
    3. **產地**：未提及
    4. **用在哪？**：**化學加藥系統（Chemical Feed System）**的加氨設備中。用於自動模式下偵測流量，若運轉中的加氨泵浦無法達到預設流量，將觸發跳脫並自動啟動備用泵浦 [7, 8]。

*   **加聯氨系統泵浦切換流量開關（Hydrazine Feed Pump Flow Switch）**
    1. **廠牌**：未提及
    2. **型號**：未提及（僅提供設備標籤，如 C10QCB45BF601）[9]
    3. **產地**：未提及
    4. **用在哪？**：**化學加藥系統（Chemical Feed System）**的加聯氨設備中。用途同上，負責聯氨泵浦的自動切換與備援 [9, 10]。

*   **加磷酸鹽系統泵浦切換流量開關（Phosphate Feed Pump Flow Switch）**
    1. **廠牌**：未提及
    2. **型號**：未提及（僅提供設備標籤，如 G11QCC65BF601、G11QCC75BF601 等）[11]
    3. **產地**：未提及
    4. **用在哪？**：**化學加藥系統（Chemical Feed System）**的加磷酸鹽設備中。負責低壓（LP）及中壓（IP）磷酸鹽泵浦的自動切換與備援 [11, 12]。

*   **洗眼器/安全淋浴設備流量開關（Safety Shower with Eyewash Flow Switch）**
    1. **廠牌**：未提及
    2. **型號**：未提及（僅提供設備標籤，如 C10QCB20BF699、C10QCB40BF699、G11QCC60BF699 等）[13-15]
    3. **產地**：未提及
    4. **用在哪？**：**化學加藥系統（Chemical Feed System）**區域的洗眼器與安全淋浴設備上。當有人員啟動該安全設備時，流量開關會感測水流並發送警報至控制室（DCDAS）與現場控制面板（LCP）[16-18]。

如果您需要取得這些設備確切的廠牌與型號，建議您查閱文件目錄中提到的《零件與儀表清單 (Parts & Instrument List, PAIL)》，或直接聯繫供應商 ABB 與 NIKKISO 以獲得更詳細的儀表規格表。需要我為您查詢文件中關於其他分析儀器（如 pH計、導電度計等）的廠牌與型號嗎？

## ST冷凝器與飼水系統說明書

根據您提供的所有來源文件，系統中確實有提到裝設或建議裝設「流量計 / 流量傳送器（Flow meter / Flow transmitter）」，但**所有文件中均「未提及」任何流量計的具體廠牌、型號與產地**（文件中包含的設備型錄與清單僅涵蓋壓力、溫度、液位等儀錶，或明確註明流量計不在該設備商的供貨範圍內）。

以下為文件中明確提及有使用流量計的位置，並依您的格式要求條列如下：

*   **熱井取樣系統 (Sampling System of Hotwell)** [1]
    1. **廠牌**：未提及（電路圖中明確備註：流量傳送器不包含在 ABB 的供貨範圍內）
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪？**：安裝於熱井取樣系統的潔淨洩水底座 (Clean Drain Skid)，作為流量傳送器使用（圖面代號為：C10QUL55BF002、C10QUL55BF004、C10QUL56BF002、C10QUL56BF004 等）。

*   **冷凝器抽真空系統 / 真空泵 (Condenser Vacuum Pump)** [2], [3], [4]
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪？**：NASH 真空泵系統中，原廠建議安裝體積流量計 (Volume flow meter)，用於監測進入真空泵的「操作液體 (Operating liquid，代號 D14)」與「軸封液體 (Sealing liquid，代號 E14)」。

*   **冷凝水泵 (Condensate Pumps)** [5]
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪？**：安裝於冷凝水泵的供應管路回流端，或機械軸封 (Mechanical seal) 的循環管路中。用於指示流量或監控低流量保護，當流量過低時會觸發警報並使泵浦停機。

*備註*：在冷卻水塔 (Cooling Tower) 的儀表清單中，有出現一家名為「NEW-FLOW」的儀表廠牌 [6]，但該廠牌於此系統中提供的設備為「壓力錶 (Pressure Gauge)」與「壓力開關 (Pressure Switch)」，並非流量計。

如果您手邊有其他的「儀錶資料表 (Instrument Data Sheet)」或採購清單，歡迎您提供，我可以再為您精確尋找廠牌與型號資訊。

## GT系統說明書與技術規範

根據提供的來源文件，系統中主要使用到兩款流量計，詳細資訊如下：

*   **第一款：科氏力流量與密度計 (Coriolis Flow and Density Meters)**
    *   **1. 廠牌：** Emerson / Micro Motion [1, 2]。
    *   **2. 型號：** 
        *   **感測器 (Sensors) 為 ELITE 系列：** 包含 CMFS007 至 CMFS150 系列、CMF010 至 CMF400 系列，以及大流量的 CMFHC2、CMFHC3、CMFHC4 系列 [3]。
        *   **傳送器 (Transmitters)：** 1000 與 2000 系列 (包含 1500, 1700, 2500, 2700 型號) [4, 5]，以及相容的 4200, 3500/3700, 5700, FMT 等型號 [6]。
    *   **3. 產地：** 未提及。
    *   **4. 用在哪？：** 設備清單代碼為 MLI: 0639 [1]。作為高精度的測量設備，用於測量氣體、液體和漿料的質量流量、體積流量與密度，並具備處理雙相流 (Two-phase flow) 的測量能力 [7]。

*   **第二款：面板流量指示計 (Flow Meter / Indicator)**
    *   **1. 廠牌：** 未提及 （此為 Columbia Fluid System Technologies, LLC 所供應系統中的組件）[8, 9]。
    *   **2. 型號：** 原廠零件料號 (OEM Part Number) 為 VAF-G2-2466-3-0 [9]。
    *   **3. 產地：** 未提及。
    *   **4. 用在哪？：** 設備清單代碼為 MLI: 0585 [10]。安裝於紅外線抽氣式氣體偵測系統 (Infra-Red Aspirated Gas Detection System) 的控制面板上，用於指示與監控抽吸樣品氣體的流量，確保氣體感測器隨時有正確的氣流進入（正常流量範圍為 4 至 8 SCFH）[11, 12]

## Water Mix

**Defining the Parameters**

I've established the output format using bullet points for clarity. Missing information will be marked as "未提及," and "無" will indicate no flow meters. The analysis will be conducted in Traditional Chinese. I'm focusing on "流量計" and other key terms in multiple documents. I've encountered an interesting challenge; I mistakenly identified the first document. I now realize "45FT" tags signify fire detectors and not flow transmitters. I will continue searching the document for any mentions of flow meters.




## RDS-PP 命名規則

提供的來源文件為「RDS-PP 電廠參考標示系統指南」（Project Document Code: HT0-1-AZG01-M0001-C），此文件主要在規範各類系統與設備的命名和編碼規則，僅在定義設備分類代碼時提及流量計（分類代碼為 BF），**並未記載專案中實際採購或安裝的實體流量計資訊** [1, 2]。

依照您的格式要求，詳細資訊如下：

*   **1. 廠牌**：未提及
*   **2. 型號**：未提及
*   **3. 產地**：未提及
*   **4. 用在哪？（系統、設備或位置）**：未提及具體安裝位置。文件中僅作概念性分類說明，指出流量計（如氣體/液體流量感測器、流量開關、流量傳送器等）屬於「流量感測物件」，代碼為 **BF** [2]；若作為特定測量（包含流量測量）的「間接測量迴路」，其代碼編號規則會分配為 **B_* 901-999** [3]。

目前的來源文件缺乏您需要的特定實體設備規格資訊。需要我幫您進一步搜尋興達電廠更新計畫 (Hsinta Power Plant Renewal Project) 中，實際使用的流量計廠牌與型號等詳細資訊嗎？

## open claw

**Refining the Criteria**

I'm now refining the extraction criteria. I'm prioritizing the origin (產地), application/location, and formatting everything as a bulleted list. Any missing information will be flagged as "未提及." If no flow meters are found, I'll output "無." My output will be in Chinese (Traditional).




## Earnings Reports For Top 50 Corporations

**Categorizing Earnings Calls**

I'm now diving into specific earnings calls, systematically categorizing mentions. I'm noting key areas like iPhone margins, and scanning for relevant financial data and company-specific details, such as NVIDIA's Blackwell and Hopper. I'm logging relevant information for Bank of America, Chevron, Cisco, Coca-Cola, GE Aerospace, Alphabet/Google, JPMorgan, Johnson & Johnson, Mastercard, McDonald's, Meta, Microsoft, Nestle, Netflix, Novo Nordisk, PPG (or P&G!), Agricultural Bank of China, Bank of China, ICBC, and ExxonMobil.




## 衛星通訊演進與頻譜政策變革

**Expanding the Scope**

I've broadened the search to include a wider range of sources, specifically focusing on satellite communications and related technologies. I'm now reviewing SatNews, documents on the evolution of satellite systems, financial reports from Factset regarding 昇達科, information on the IRIS2 European constellation, and the 3GPP Release 19 and 6G planning documents. I'm also examining market reports and technical papers on LEO satellites, launch costs, antennas, and energy harvesting, as well as several documents focused on 昇達科技. This expanded scope should offer a more comprehensive view.




## NVIDIA Rubin 時代：AI 晶片革命與財報概覽

**Pinpointing the Location**

I'm now zeroing in on the request. My focus is identifying information on "flow meters" (流量計). I need to determine the brand, model, origin/country of manufacture, and application for each. I'm prioritizing these specifics. I am now prepared to locate and evaluate the data that fits this framework.

I am shifting my focus to the location of the flow meters, formatted as a bulleted list. I'll translate "not mentioned" to 未提及 and if there's no mention, output "無". I'm now actively scanning sources 1-111, but so far, I'm finding no flow meter mentions whatsoever.




## AI 時代的矽光子：AXT 與波若威的戰略鏈接

**Evaluating Source Material**

I've continued evaluating the provided source material. So far, the sources I've reviewed – including news articles on diverse topics and detailed analyses of specific companies like Browave – haven't yielded any mention of flow meters. I've methodically checked each article, confirming that the initial assessment of "None" for flow meter mentions appears accurate. I'm focusing on the formatting, should the flow meters be found.




## TLVR 技術與 AI 運算架構策略分析

**Continuing the Search**

I've expanded my search, revisiting sources. I reviewed TI, Cyntec, Power Inductors Research, Delta, Yageo, and King Core, all with no flowmeters. While Source [46] alluded to a flowmeter industry report, it did not provide specific data. I'm now focused on the Tai-Tech annual report, scanning for "flowmeter", "flow meter", or "流量計" within its context of wastewater and exhaust gas facilities. So far, the scanning has yielded mentions of equipment used in those facilities, not the flowmeters themselves.




## 高頻寬快閃記憶體 (HBF)

**Expanding Data Set Acquisition**

I'm now integrating information from various new sources: Panmnesia, Phison, StorageNewsletter, TechRadar, Sammy Fans, and The Investor. I am collecting details related to accelerator, press releases, FMS 2025, HBF, and HBM4E. I'm focusing on the paths of Samsung and SK Hynix. I'll also add details from Varindia and TechNews. My next step involves Winbond, Macnica, and Wiwynn information. I'll also collect details on TrendForce. I've also incorporated ASMedia, Cnyes, 3DICAMA and other general research. I'm making sure to review mentions of cooling.




## 波波

**Pinpointing Application Context**

I am now focusing on determining where flow meters are used within the provided context. I have started by searching for "流量計" and related terms in Chinese across the given sources, noting any specific mentions. So far, the initial sources do not seem to reference any flow meters, and I am marking the corresponding fields as "無" or "未提及". I am proceeding systematically through the sources, documenting findings in the specified bullet-point format.




## NVIDIA Rubin 與台系半導體：AI 記憶體架構革新

**Excluding Unrelated Topics**

I've continued my search, methodically excluding sources. My investigation now includes a wide range of materials. While exploring the liquid cooling plate, coolant, flow resistance, hydraulic diameter, and pump, it's clear the specific information regarding "流量計" (flow meters) I need is not directly present. I've expanded the search across diverse topics, but I am still not finding any relevant material. I'm focusing on the absence of information, which is valuable in itself.




## Sidewinder DNA 建構技術

**Refining Search Parameters**

I've specified the required fields: brand, model, origin, and application, with "未提及" for missing data and "無" if no flow meters are mentioned. I'm focusing on Traditional Chinese. My next step is to analyze the sources: Genyro, Sidewinder, Evo AI, Adrian Woolfson's bios, company registries, and book reviews. I'll be searching for "flow meter," "流量計," and "flowmeter."




## 康康

**Initiating the Analysis**

I'm now diving into the request. My primary objective is to pinpoint and identify all the flow meters detailed within the supplied documents. Currently, I'm focusing on extracting key attributes for each meter, specifically brand and model. I am preparing for further extraction of data points following the defined structure.




## 智智

**Tracking Missing Instances**

I've just finished a series of new document sets, spanning sources 546 to 644, and unfortunately, none mention flow meters. The focus seems to be on financial and market analysis, specifically concerning companies like Wiselink and reports on the IC design sector, as well as IDC expansion in Taiwan. This absence reinforces the need to adjust my search strategy or potentially re-evaluate my source selection for the presence of flow meters. I am recording these document sets as "無" (None).




## HT0-1-IOE01 Logic Diagram

根據提供的系統邏輯圖與控制文件，資料中涵蓋了全廠各個系統的流量測量（Analog Input, AI）與流量開關（Flow Switch）的控制訊號。然而，由於這些文件屬於**控制邏輯圖（Logic Diagrams）**，其主要目的是定義系統的控制邏輯、跳脫保護與警報設定，**並無包含設備的硬體採購規格或廠商型錄資料**。

因此，針對您要求的四項資訊，詳細列出如下：

*   **1. 廠牌：** 未提及
*   **2. 型號：** 未提及
*   **3. 產地：** 未提及
*   **4. 用在哪？（系統、設備或位置）：**

以下為文件中有設置流量計（或流量測量設備）的系統與具體位置：

**燃料氣供應系統 (Fuel Gas Supply System)**
*   **燃料氣計量系統 (Fuel Gas Metering System)：** 用於測量進入機組的燃料氣，包含流量計量管線 10, 20, 30 (Fugas Flow Meter Run 10/20/30) [1, 2]。
*   **燃氣輪機燃料流量：** 測量送至燃氣輪機的燃料氣流量 (GT Fuel Gas Flow) [3]。

**高壓/中壓/低壓汽機旁路系統 (HP/IP/LP Turbine Bypass System)**
*   **旁路減溫注水：** 用於測量高壓、中壓及低壓汽機旁路的減溫噴水流量 (Bypass Attemperator Spray Water Flow / Water Injection Flow) [4-6]。

**熱回收鍋爐系統 (HRSG HP/IP/LP System) 與減溫器**
*   **主蒸汽流量：** 測量高壓、中壓、低壓的蒸汽輸出流量 (HP/IP/LP Steam Flow) [7-9]。
*   **飼水流量：** 測量進入高壓、低壓汽鼓的飼水流量 (HP/LP Feedwater Flow) [7, 10]。
*   **汽鼓連續排放流量：** 測量低壓汽鼓的連續排放流量 (LP Drum Continuous Blowdown Flow) [8]。
*   **減溫水流量：** 再熱器減溫噴水流量 (RH Desuperheater Spray Water Flow) [11] 及高壓終端減溫器噴水流量 (HP Terminal Attemperator Spray Water Flow) [12]。

**主凝結水系統 (Main Condensate System) & 除礦水系統**
*   **凝結水泵後方流量：** 測量凝結水抽取泵出口的主凝結水流量 (Flow After CEP) [13]。
*   **軸封蒸汽冷凝器後方：** 測量經過軸封蒸汽冷凝器後的水流量 (Flow After GSC) [14]。
*   **低壓省煤器供水：** 測量送至熱回收鍋爐低壓省煤器的水流量 (Flow line to HRSG LP ECON) [14]。
*   **補充水管路：** 測量廠用補充水管路 (Service Make-up Water Line) 及緊急補充水管路 (Emergency Make-up Water Line) 流量 [15, 16]。

**高/中壓飼水泵系統 (HP-IP Feedwater Pump System)**
*   **飼水泵出口流量：** 分別測量高壓及中壓飼水泵的出口管路流量 (Discharge Line HP/IP FW Pump Flow) [17]。
*   **熱交換器供水流量：** 測量進入 CCA 熱交換器前的高壓飼水流量 (HP FW before CCA HEX Flow) [18]。

**輔助蒸汽系統 (Auxiliary Steam System)**
*   **輔助蒸汽集管供汽：** 送至單一集管的輔助蒸汽流量 (Aux Steam to Single Header Flow) [19]。
*   **汽機軸封供汽：** 送至汽機軸封的輔助蒸汽流量 (Aux Steam to ST Gland Flow) [20]。

**冷凝器水箱真空泵系統 (Condenser Waterbox Vacuum Pump System)**
*   **軸封水流量：** 測量真空泵的軸封水流量 (Condenser Waterbox Vacuum Pump Seal Water Flow) [21]。

**排放水回收系統 (Blowdown Recovery System)**
*   **排放水回收流量：** 測量排放水共同集管與進入熱交換器的流量 (Blowdown Drain Common Header / HEX Inlet Flow) [22, 23]。

**選擇性催化還原系統 (HRSG SCR System)**
*   **稀釋空氣流量：** 測量稀釋送風機的空氣流量 (Dilution Air Blower Flow) [24, 25]。
*   **安全沖洗用水：** 測量緊急安全沖洗用的飲用水流量 (Potable Water Safety Shower Flow) [26]。

**取樣系統 (Sampling System)**
*   **各取樣分析管路：** 包含輔助蒸汽、高壓分離器排水、中壓及高壓蒸汽等取樣管路的流量監測點 [27-30]。

**氨水與聯氨添加系統 (Ammonia & Hydrazine Feed System)**
*   **加藥模組流量開關：** 作為泵浦運轉邏輯保護的流量開關 (Skid Flow Switch <L) [31, 32]。

需要我進一步為您尋找上述某個特定系統中，關於流量測量的跳脫保護（Trip）或控制邏輯（如閥門開度）設定值嗎？

## HST Daily Commissioning Plan

根據來源文件，僅有一項與流量計相關的紀錄，詳細資訊如下：

*   **燃料氣流量計 (Fuel Gas Flow Meter)**
    1. **廠牌**：未提及 [1]
    2. **型號**：未提及 [1]
    3. **產地**：未提及 [1]
    4. **用在哪？**：燃料氣系統，文件指出正用於燃料氣流量計儀表與電動閥（MOV）的重新調試（recommissioning）工作 [1]。

請問您是否需要進一步列出該燃料氣系統（Fuel Gas System）或相關設備的其他調試測試項目？

## 婚禮記事

**Confirming Lack of Details**

It seems the search for "流量計" yielded no results across all the provided sources. I've exhaustively scanned each one, but there's no mention of flow meters whatsoever. Therefore, the output will be "無" (None) and any subsequent analysis is unnecessary, given the complete absence of relevant information.




## 2A OI

根據來源文件，對話紀錄中提及了幾處流量計，但皆未詳細說明其廠牌、具體型號與產地。以下為整理出的流量計資訊：

*   **氨流量計 (Ammonia Flow Meter)**
    *   1. **廠牌：** 未提及
    *   2. **型號：** 未提及
    *   3. **產地：** 未提及
    *   4. **用在哪：** 用於 SCR 系統（如 SCR11 / GT11 SCR）的注氨量控制與量測 [1, 2]。

*   **天然氣計量站流量計 / 台電與中油端天然氣流量計**
    *   1. **廠牌：** 未提及
    *   2. **型號：** 科氏力流量計 (Coriolis flow meter) 或超音波流量計 [3, 4]。
    *   3. **產地：** 未提及
    *   4. **用在哪：** 用於天然氣計量站天然氣管線，包含中油端與台電端管路交界處，以及 PCHE (天然氣加熱器) 前方 [3-5]。

*   **GT 流量計**
    *   1. **廠牌：** 未提及
    *   2. **型號：** 未提及
    *   3. **產地：** 未提及
    *   4. **用在哪：** 氣渦輪機 (GT) 系統，量測進入 GT 的天然氣流量 [3]。

*   **噴水減溫流量計**
    *   1. **廠牌：** 未提及
    *   2. **型號：** 未提及
    *   3. **產地：** 未提及
    *   4. **用在哪：** 用於高壓級間噴水減溫系統 (HP Interstage Attemperator)，設備儀表代號為 G12LAE50BF001 [6]。

## 新複循環機組熱回收鍋爐傳送器採購規範

**無。**

（補充說明：在所有來源文件中，完全沒有直接出現「流量計」一詞，本次採購的所有設備皆標示為「傳送器」[1]。）

不過，若您實際尋找的是「**用來測量流量的設備**」，在本次採購的差壓傳送器中，有部分設備在原廠的配置（Configuration summary）中被設定為測量「流量」，透過差壓原理來推算流量數值。為提供您最完整的參考，將這些設定為流量用途的差壓傳送器資訊整理如下：

*   **1. 廠牌**：Endress+Hauser [1, 2]
*   **2. 型號**：（皆為 Deltabar S PMD75 差壓傳送器，其校正單位設定為客製化流量 `Customised flow`）
    *   PMD75-ABC7FJ1DAAA+N5（採購項次 2）[1, 3]
    *   PMD75-ABC7HJ1DAAA+N5（採購項次 3）[4, 5]
    *   PMD75-ABC8HJ1DAAA+JAN5（採購項次 6）[6, 7]
    *   PMD75-ABC8HJ1DAEA+N5（採購項次 7）[6, 8]
    *   PMD75-ABC8LJ1DAAA+N5（採購項次 9）[9, 10]
*   **3. 產地**：**未提及**。（註：型錄文件底端僅標示原廠公司資訊為 Endress+Hauser AG Switzerland [11]，但並未明文標註這批傳送器的實際製造產地。）
*   **4. 用在哪？**：新複循環機組熱回收鍋爐蒸汽側 [1]。（文件中未提及更詳細的管線或設備安裝點）

請問您需要針對上述的差壓傳送器，或是其他的壓力、溫度傳送器，進一步整理詳細的規格或測量範圍嗎？

## 興達電廠燃氣機組增設氣體偵測器變更指令提案

無。

請問您需要我為您整理文件中提到的「氣體偵測器（Gas Detectors）」的相關型號與安裝位置等資訊嗎？

## OpenClaw 專案解析與 GitHub 技術趨勢

**Scanning for Keywords**

I've shifted my focus to scanning the provided text, which consists of GitHub repository descriptions. I'm actively looking for instances of "流量計," "flow meter," and "flowmeter." I've also expanded the search to include "流量" (traffic) and "計" (meter), but initial scans show these are less relevant. The majority of repositories concern AI, LLMs, and related fields. No direct mention of flow meters has surfaced yet.




## 天然氣洩漏偵測系統會議資料

根據來源文件，系統中使用的流量測量與指示相關設備（流量計及流量開關）詳細資訊如下：

*   **設備一：Dwyer 玻璃管流量計 (Glass-tube flowmeter)**
    1.  **廠牌：** Dwyer [1], [2]
    2.  **型號：** 未提及
    3.  **產地：** 未提及
    4.  **用在哪：** 吸氣式氣體偵測系統（Aspirated Gas Detection System），用於測量及指示系統內的取樣氣體流量（正常範圍介於 4 到 8 SCFH，對應 Dwyer 流量計刻度為 33 至 65 mm）[1], [2]。

*   **設備二：Swagelok 流量指示器 / 流量計 (Flow indicator)**
    1.  **廠牌：** Swagelok [2], [3]
    2.  **型號：** VAF-G2-2466-3-0-Y [3]
    3.  **產地：** 未提及
    4.  **用在哪：** 觸媒式吸氣氣體偵測系統（Catalytic Bead Aspirated Gas Detection System），用於控制與顯示系統內的氣體流量 [3]。

*   **設備三：Fluid Components International 流量開關 / 感測器 (Flow Switch)**
    1.  **廠牌：** Fluid Components International [4]
    2.  **型號：** FS10-A [4]
    3.  **產地：** 未提及
    4.  **用在哪：** 觸媒式吸氣氣體偵測系統（Catalytic Bead Aspirated Gas Detection System），用於感測流經感測器的流量狀態（在有流量的狀態下，開關會產生電導通）[4]。

需要為您進一步說明這些流量計在日常維護（如衝擊測試或校正）時的操作程序嗎？

## DCDAS Block Library

無。

（註：提供的來源文件為 GE Mark VIe 控制系統的軟體功能圖塊庫（Block Library）手冊。內容僅在介紹流量計算相關的軟體圖塊（如 `FLOW_CALC`、`MASSFLOW_GAS`、`MASSFLOW_STM` 等）時，泛指這些圖塊會接收來自「差壓流量計（differential pressure flow meter）」或一般「流量計」的輸入訊號，但完全沒有提及專案中實際硬體流量計的廠牌、型號、產地或具體安裝位置。）

## CWP移交OpenItem議題

**Identifying Flow Meter Mentions**

I've just finished scanning the documents for flow meter-related keywords. Unfortunately, the scan returned very few flow-specific mentions. Many documents focus on temperature, pressure, or alarms related to the CWP system. The scan suggests that flow meters aren't directly addressed in most of these sources, with none being explicitly identified.




## 環境化學注氨

根據提供的來源文件，文件中有提及用於監控製程與防制設備操作條件的「流量計」與「流量錶」，但由於這些文件屬於環境保護局的「固定污染源操作許可證」申請相關資料，內容主要著重於操作參數與法規規範，因此**並未記載任何儀表的硬體採購規格**。

以下為文件中提及的流量計（或流量錶）及其相關資訊：

**第一項**
*   **1. 廠牌**：未提及
*   **2. 型號**：未提及
*   **3. 產地**：未提及
*   **4. 用在哪？**：用於**汽輪發電機（設備編號：E103）**，作為監督與確認「蒸氣量」操作條件（不大於 1,025 公噸/小時）的查核儀表 [1]。

**第二項**
*   **1. 廠牌**：未提及
*   **2. 型號**：未提及
*   **3. 產地**：未提及
*   **4. 用在哪？**：用於**選擇觸媒還原 (SCR) 設備（設備編號：A111、A112）**，作為監督與確認「廢氣處理量」（操作範圍 34,000~39,463 Nm3/min）的查核儀表 [2]。

*(註：上一回答中提及的「無水氨流量計」在本文中標示為透過「操作報表或控制室」進行確認 [2]，未直接標明其硬體儀器為流量計，且同樣沒有廠牌、型號與產地資訊。)*

請問您是否需要我為您呼叫 `discover_sources` 工具，在網路上進一步搜尋這座電廠（興達發電廠新燃氣機組）可能採購或使用的流量計廠牌與型號等招標/硬體資訊呢？

## HPOT報告

根據來源文件，系統中確實有使用到流量計（或流量測量設備）來進行控制，但**所有來源文件中皆未提供具體的廠牌、型號與產地資訊**。

以下為文件中所提及的流量計及其應用詳情：

*   **給水流量計（包含流量計 F、流量測量代號 G11/G12EKT50BF001/002/003 等）**
    1. **廠牌：** 未提及
    2. **型號：** 未提及
    3. **產地：** 未提及
    4. **用在哪？（系統、設備或位置）：**
        * **直流鍋爐給水流量控制系統 (OT Flow Ctrl)：** 作為最內層控制環路的測量設備（文件中稱為「流量計 F」），負責測量實際給水流量（訊號名稱 HHP_HpOTFdWtrFlow）並將其作為製程變數輸入 (PV)。系統會以此數值與設定點進行比對，進而直接驅動給水控制閥 (FCV) [1, 2]。
        * **高壓給水與 GT 燃料氣性能加熱器解耦管線 (HP Feedwater GT FGPH Decoupling System)：** 做為系統的流量測量點（設備代號 G11/G12EKT50BF001/002/003），提供數值與解耦管線控制閥 (G11/G12EKT60QN001) 共同構成流量控制迴路 [3]。
        * **動態前饋 (DFFWD) 控制的輸入端：** 文件中提及，給水管路上的流量計測量時若產生高頻噪聲（訊號波動），一旦系統的超前時間常數 ($T_{lead}$) 設置過大，其微分作用會將流量計的波動放大，導致給水閥或給水泵等執行機構頻繁抖動與磨損 [4]。

需要我進一步為您說明這些流量測量訊號是如何在 DCS 控制系統中與控制閥進行無擾切換或連動的嗎？

## HT0-1-IAI01 MarkVIe軟體 說明書

在您提供的來源文件中，提到了多個應用於不同系統的流量計（或具備流量測量功能的設備）。不過，這些文件主要是控制系統的邏輯圖與說明書，因此大多數並未詳細記載設備的實體廠牌、型號與產地。

以下為為您整理的文件中出現的流量計清單：

*   **Woodward Liquid DLE Fuel Metering System (LFMS)（液體燃料計量系統）** [1, 2]
    1. **廠牌**：Woodward [1, 2]
    2. **型號**：Liquid DLE Fuel Metering System (LFMS) [1, 2]
    3. **產地**：未提及
    4. **用在哪**：連接至控制系統 PCNO CANopen 網路的液體燃料控制與計量設備 [1, 2]。

*   **Corriolus Flow Meter 96FM-4（科里奧利流量計）** [3]
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：燃氣燃料系統（Gas Fuel / Purge System） [3]。

*   **Liquid Fuel flow meter with magnetic pickup outputs（具磁性拾取輸出的液體燃料流量計）** [4, 5]
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：燃氣輪機的液體燃料閥伺服系統（Liquid Fuel Valve Servo System），作為流量回饋使用 [4, 5]。

*   **Generator H2 flow totalizer / FQIC-2950（發電機氫氣流量計）** [6-8]
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：發電機氫氣淨化（Hydrogen Scavenging）與密封油系統，用於監測氫氣流量 [6-8]。

*   **CEMS FLOW（煙氣連續監測系統流量計）** [9]
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：一號機組的煙氣連續監測系統（U1 CEMS） [9]。

*   **Performance Heater Water Flow（性能加熱器水流量計）** [10]
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：燃氣性能加熱器系統（Gas Fuel Performance Heater） [10]。

*   **水處理系統相關流量計（AWWT Flow FITs）** [11-16]
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：先進水處理系統（AWWT）的多個節點，包含：
        *   第一道及第二道逆滲透單元（1ST/2ND RO Unit）的產水流量量測 [11, 12, 14, 15]。
        *   第二道逆滲透進水泵出口流量量測 [13]。
        *   第二道逆滲透不合格水（OFF SPEC）流量量測 [17]。
        *   活性碳過濾器（Active Carbon Filter）反洗進水流量量測 [16]。

*   **Electromagnetic Flow meter（電磁流量計）** [18]
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：僅提及於 ToolboxST / HMI 系統格式設定（Format Specifications）的通用終端控制元件清單中，未指明具體安裝的實體位置 [18]。

## 教育訓練資料導讀

根據提供的來源文件，系統設計與操作手冊中有提及數種「流量計」（Flow meter）或流量測量元件，但**完全沒有記載任何具體的廠牌、型號或產地**。

以下為文件中所提及之流量計的詳細資訊：

**1. 科里奧利流量計 (Coriolis Flow Meter) 或 孔板流量計 (Orifice Flow Meter)**
*   **1. 廠牌：** 未提及
*   **2. 型號：** 未提及（文件中僅列出設備標籤/代號，如 96FM-4、MG2-4、96FM-1、MG2-1）
*   **3. 產地：** 未提及
*   **4. 用在哪：** 燃氣燃料系統（Fuel Gas System）。安裝於氣體控制閥的上游，用於測量進入燃氣輪機的天然氣流量 [1], [2]。

**2. 流量測量孔板 (Flow Measuring Orifice)**
*   **1. 廠牌：** 未提及（文件中標註此設備由客戶或安裝方提供）
*   **2. 型號：** 未提及
*   **3. 產地：** 未提及
*   **4. 用在哪：** 封閉式冷卻水系統（Closed Cooling Water System）。安裝於各個熱交換器或冷卻器（如潤滑油冷卻器、發電機密封油冷卻器等）的下游管道中，搭配節流閥使用，以測量並確保符合系統要求的冷卻水流量 [3], [4]。

**3. 流量指示器 (Flow Indicator / FI-WW-1)**
*   **1. 廠牌：** 未提及
*   **2. 型號：** 未提及（僅標示設備標籤 FI-WW-1 / XDT01BF502）
*   **3. 產地：** 未提及
*   **4. 用在哪：** 壓縮機水洗系統（Compressor Water Wash System）。安裝於水洗撬裝設備（Water Wash Skid）的管線上，用於指示水洗過程中的供水流量 [5]。

## 工業設備安裝、操作與維護綜合技術指南

根據來源文件，在興達電廠「65 LPM 潤滑油系統」的實際物料清單（BOM）與儀器清單中，**完全沒有配備或使用任何流量計**（系統中僅有壓力、溫度、液位的相關儀表，以及針對潤滑油流量的參數監測，但未見流量計實體）[1-3]。

然而，在作為附件提供的「Rosemount 3051 壓力變送器」**通用參考手冊（Reference Manual）**中，有介紹到該品牌旗下的流量計產品。其詳細資訊如下：

*   **1. 廠牌：** Rosemount（隸屬於 Emerson 集團）[4-9]。
*   **2. 型號：**
    *   3051CF 系列流量計（包含 3051CFA, 3051CFC, 3051CFP 緊湊型/一體式孔板流量計）[10-21]。
    *   2051CFA (Annubar Flowmeter) [22-25]。
    *   2051CFC (Compact Orifice Flowmeter) [22-25]。
    *   2051CFP (Integral Orifice Flowmeter) [26-29]。
*   **3. 產地：** 未提及。（註：僅手冊封面的壓力變送器範例圖片上有標示美國 "MINNESOTA, U.S.A." 及金屬底座上的 "MADE IN CHINA" 字樣，但未具體敘述流量計產地）[4, 6, 8, 30]。
*   **4. 用在哪？（系統、設備或位置）：** 未提及具體使用位置。這些流量計僅作為製造商通用手冊中的產品系列被提及，說明其可用於測量管線尺寸從 1/2 英吋 (15mm) 到 96 英吋 (2400 mm) 的流量 [11, 14, 17, 20]。但並**未實際應用**於本案的潤滑油系統中。

## 所有閥清單

根據提供的來源文件，以下為文件中所提及的各類流量計（包含流量傳送器及流量量測元件）的詳細資訊：

*   **Variable Area Flow-meter（面積式 / 轉子流量計）** [1]
    1.  **廠牌**：Swagelok
    2.  **型號**：VAF-G2-2466-3-0-Y
    3.  **產地**：未提及
    4.  **用在哪**：氣渦輪機（GT）儀表系統（標籤號：CKB01BF003, CKB01BF004）

*   **Flow Transmitter（流量傳送器）** [2]
    1.  **廠牌**：Honeywell
    2.  **型號**：XNX/Optima
    3.  **產地**：未提及
    4.  **用在哪**：氣渦輪機（GT）儀表系統（標籤號：CKB01BF001, CKB01BF002）

*   **Coriolis Meter（科氏力質量流量計 - 感測器）** [3], [4]
    1.  **廠牌**：Micro Motion
    2.  **型號**：CMFHC2M818N2BIEZZX_34270MCRTHTD1CV01PHSP
    3.  **產地**：未提及
    4.  **用在哪**：燃氣流量測量系統（Fuel Gas Flow Measurement Sys，標籤號：MBP01BF001） [5], [3]

*   **Coriolis Multi-Variable Digital Field-Mount（科氏力質量流量計 - 傳送器）** [3], [4]
    1.  **廠牌**：Micro Motion
    2.  **型號**：2700R12BBIEZSX_07244PH
    3.  **產地**：未提及
    4.  **用在哪**：燃氣流量測量系統（Fuel Gas Flow Measurement Sys，標籤號：MBP01BF002） [5], [3]

*   **Wafer Cone Flowmeter（晶圓錐形流量計）** [6]
    1.  **廠牌**：McCrometer
    2.  **型號**：VH02-A1SN3-M
    3.  **產地**：未提及
    4.  **用在哪**：氣渦輪機（GT）儀表系統（標籤號：WW-FM-1） [6]

*   **Visual Flow Meter（現場指示流量計 / 視覺流量計）** [7]
    1.  **廠牌**：Hedland
    2.  **型號**：H883S-030
    3.  **產地**：未提及
    4.  **用在哪**：氣渦輪機（GT）儀表系統（標籤號：FI-WW-1） [7]

---
**補充：其他相關之流量量測元件**

*   **Orifice Plate（孔板流量元件）** [8]
    1.  **廠牌**：Swagelok
    2.  **型號**：Male Connector / Tee
    3.  **產地**：未提及
    4.  **用在哪**：氣渦輪機（GT）儀表系統（標籤號：CKB01RN005 / CKB01RN003）

*   **Venturi Tube（文氏管流量元件）** [8]
    1.  **廠牌**：Fox Valve
    2.  **型號**：未提及
    3.  **產地**：未提及
    4.  **用在哪**：氣渦輪機（GT）儀表系統（標籤號：CKB01GQ001/2）

## Block1控制邏輯

根據您提供的所有來源文件，這些文件主要為各系統的**控制邏輯圖（Logic Diagrams）**。文件中詳細列出了控制邏輯、標籤代號（如包含 `BF` 的流量測量點）、測量範圍與警報設定值，但**完全沒有涵蓋硬體設備的採購規格**。

因此，關於您要求的流量計資訊，廠牌、型號與產地在文件中皆無法找到。詳細清單如下：

*   **1. 廠牌：** 未提及
*   **2. 型號：** 未提及
*   **3. 產地：** 未提及
*   **4. 用在哪？（系統、設備或位置）：**

文件中所使用的流量計（包含流量傳送器與流量開關）應用於以下各大系統與位置（附上文件中的設備標籤與測量用途）：

**一、 高/中壓給水系統 (HP/IP Feedwater System) [1-6]**
*   **IP 給水泵排放管路：** 測量中壓給水泵排出的流量 (標籤如 `C10LAB22BF001`, `C10LAB32BF001`, `C10LAB42BF001`)。
*   **HP 給水泵排放管路：** 測量高壓給水泵排出的流量 (標籤如 `C10LAB52BF001`, `C10LAB62BF001`, `C10LAB72BF001`)。
*   **CCA 熱交換器前 HP 給水管路：** 測量進入冷卻空氣冷卻器 (CCA) 前的高壓給水流量 (標籤如 `G11EKT50BF001`~`003`)。

**二、 主凝結水與熱井系統 (Main Condensate & Hotwell System) [7-9]**
*   **凝結水泵 (CEP) 後段：** 測量凝結水泵打出的主流量 (標籤如 `C10LCB20BF001`~`002`)。
*   **汽封冷卻器 (GSC) 後段：** 測量流經汽封冷卻器後的凝結水流量 (標籤如 `C10LCB40BF001`~`002`)。
*   **至 HRSG 低壓省煤器 (LP ECON) 管路：** 測量送往低壓省煤器的凝結水流量 (標籤如 `G11LCB60BF001`~`002`)。
*   **廠用水補充管線 (SVCE MUW LN)：** 測量正常補充至熱井的水流量 (標籤 `C10LCP30BF001`)。
*   **緊急補充水管線 (EMER MUW LN)：** 測量緊急情況下補充至熱井的水流量 (標籤 `C10LCP31BF001`)。

**三、 熱回收水管鍋爐 (HRSG) 相關系統 [10-14]**
*   **給水加熱器出口 (FWHTR OUTLET)：** 測量流出低壓給水加熱器的水流量 (標籤 `G11LBA65BF001`~`002`)。
*   **LP 汽鼓連續沖放管線：** 測量低壓汽鼓的連續沖放水量 (標籤 `G11HAD61BF001`)。
*   **IP 蒸汽主管線：** 測量中壓蒸汽流量 (標籤 `G11LBA30BF001`~`002`)。
*   **再熱器減溫噴水管線 (RH DESH SPRAY WATER)：** 測量用於再熱器減溫的噴水流量 (標籤 `G11LAF31BF001`)。
*   **給水加熱器再循環管線：** 測量低壓省煤器再循環泵的排放流量 (標籤 `G11HAC67BF901`)。

**四、 汽機旁路系統 (Turbine Bypass Systems) [15, 16]**
*   **IP 蒸汽旁路注水 (IP STM BYP WI)：** 測量中壓汽機旁路系統的減溫注水流量 (標籤 `G11MAN31BF001`)。
*   **HP 蒸汽旁路注水 (HP BYPASS WI)：** 測量高壓汽機旁路系統的減溫注水流量 (標籤 `G11MAN11BF001`~`002`)。

**五、 沖放回收與閃槽系統 (Blowdown Recovery & Flash Tank System) [17, 18]**
*   **沖放排水共用集管 (BD DRN COM HDR)：** 測量沖放水的總回收流量 (標籤 `C00HAP74BF001`~`002`)。
*   **沖放排水熱交換器入口 (BD DRN HEX INL)：** 測量進入熱交換器的沖放水流量 (標籤 `G11HAP70BF001`~`002`)。

**六、 輔助蒸汽系統 (Auxiliary Steam System) [19]**
*   **至汽封之輔助蒸汽 (AUX STEAM TO ST GLAND)：** 測量供應給汽機汽封的輔助蒸汽流量 (標籤 `C10LBG21BF001`~`002`)。

**七、 其他輔助系統 [20-25]**
*   **連續排氣監測系統 (CEMS)：** 測量煙氣排放流量 (標籤 `C10CKH01BF001`)。
*   **磷酸鹽加藥系統 (Phosphate Feed System)：** LP/IP 磷酸鹽給水管線上的流量開關，用於低流量保護 (標籤 `G11QCC65BF601`, `G11QCC75BF601`)。
*   **選擇性催化還原系統 (SCR System)：**
    *   測量稀釋送風機 (Dilution Air Blower) 的空氣流量 (標籤 `G11HSD11BF101`~`102`)。
    *   測量氨槽區安全淋浴設備 (Safety Shower) 的飲用水流量 (標籤 `G11QLQ10BF101`)。
*   **凝汽器水箱真空泵系統：** 測量真空泵的密封水 (Seal Water) 流量，用於低流量保護 (標籤 `C10MAJ61BF011`, `C10MAJ62BF011`)。
*   **取樣系統 (Sampling System)：** 輔助蒸汽取樣管線的高/低流量警報 (標籤 `C00QUL19BF601`)。

## MarkVIe說明書

根據提供的來源文件，系統中主要提到了以下幾種流量計（或包含流量計量功能的設備），詳細資訊如下：

### 1. Panametrics 超音波流量計 (Ultrasonic Flow Meter / FTI)
*   **廠牌：** Panametrics [1, 2]
*   **型號：** 未提及（文件中僅統稱為超音波流量計 Ultrasonic Flow Meter，或作為流量累計輸入設備 FTI - Flow Totalizer Input） [3-5]
*   **產地：** 未提及
*   **用在哪（系統、設備或位置）：** 連接至 PSCH（特殊序列通訊 I/O 模組）的 Modbus 序列通訊埠，負責提供系統流量累加輸入資料 [1-4]。

### 2. Woodward 液體燃料計量系統 (Liquid DLE Fuel Metering System, LFMS)
*   **廠牌：** Woodward [6, 7]
*   **型號：** Liquid DLE Fuel Metering System (LFMS) [6-8]
*   **產地：** 未提及
*   **用在哪（系統、設備或位置）：** 連接至 PCNO（CANopen 閘道器 I/O 模組）的 CANopen 網路，用於燃氣輪機 (Gas Turbine) 的液體燃料計量與控制 [7-9]。

### 3. 液體燃料流量計 (Liquid Fuel flow meter / Servo flow meter)
*   **廠牌：** 未提及
*   **型號：** 未提及（文件中泛指帶有磁力拾取輸出 Magnetic pickup outputs 或 TTL 輸出的液體燃料流量計） [10-13]
*   **產地：** 未提及
*   **用在哪（系統、設備或位置）：** 用於燃氣輪機的液體燃料閥伺服控制系統 (Liquid Fuel Valve Servo System)。作為流量率回饋元件，將訊號連接至 PCAA、PSVO 伺服控制 I/O 模組或 TCAT 端子板的脈衝輸入端 [10-16]。

### 4. 電磁流量計 (Electromagnetic Flow meter)
*   **廠牌：** 未提及
*   **型號：** 未提及
*   **產地：** 未提及
*   **用在哪（系統、設備或位置）：** 未提及特定位置。文件中僅在列舉 FOUNDATION Fieldbus (FF) 的支援設備類別時，將其作為流量類 (Flow) 的通用現場設備範例提及 [17, 18]。

## GE網頁Safty

以下是來源文件中提及的所有流量計及其詳細資訊：

*   **玻璃管流量計 (Glass-tube flowmeter) - Swagelok**
    1. **廠牌：** Swagelok [1]。
    2. **型號：** 未提及。
    3. **產地：** 未提及。
    4. **用在哪？：** 用於吸氣式氣體偵測系統 (Gas Detection with Aspirated System) 中，作為流量指示與量測 [1, 2]。

*   **玻璃管流量計 (Glass-tube flowmeter) - Dwyer**
    1. **廠牌：** Dwyer [1]。
    2. **型號：** 未提及。
    3. **產地：** 未提及。
    4. **用在哪？：** 用於吸氣式氣體偵測系統 (Gas Detection with Aspirated System) 中，作為流量指示與量測 [1, 2]。

*   **氫氣供應管線流量計開關 (H2 Supply Line Flow Meter Switch)**
    1. **廠牌：** 未提及。
    2. **型號：** 未提及（僅記錄其系統標籤/KKS 代號為 MKG32CF311）[3]。
    3. **產地：** 未提及。
    4. **用在哪？：** 蒸汽渦輪發電機 (ST Generator) 的氫氣供應管線上 [3]。

*   **危險氣體流量感測器 (Haz Gas Flow Sensors)**
    1. **廠牌：** 未提及。
    2. **型號：** 未提及（僅記錄其設備標籤代號為 96HTF）[4]。
    3. **產地：** 未提及。
    4. **用在哪？：** 氣渦輪機 (GT) 的危險氣體監測系統中 [4]。

*   **液體燃料流量計 (Liquid fuel flow meter)**
    1. **廠牌：** 未提及。
    2. **型號：** 未提及。
    3. **產地：** 未提及。
    4. **用在哪？：** 氣渦輪機 (GT) 的安全控制系統中（具體提及於 `HardwireInputs.xml` 程式的硬體輸入配置說明內）[5]。

需要我為您進一步說明這些流量計（例如 Swagelok 或 Dwyer）在氣體偵測系統中的讀取方式與測試程序嗎？

## GE網頁General

無。

（註：在您提供的來源文件中，僅有在管線與儀表流程圖（P&ID）的圖例符號表裡列出「電磁流量計（Magnetic Flow Meter）」與「渦流流量計（Vortex Flow Meter）」等儀表的圖形符號 [1]，但所有文件中皆未提及任何實際使用的流量計廠牌、型號、產地以及具體應用位置。）

## 一號機組停機檢修與改進工程

根據來源文件，文件中僅提及一處與流量計相關的設備資訊，詳細內容如下：

*   **1. 廠牌**：未提及
*   **2. 型號**：未提及（文件中僅給出設備的系統標籤編號為 C00EKU10BF001 與 C00EKU30BF001，以及其搭配的流量指示記錄器編號為 C00EKU10KE001 與 C00EKU30KE001）[1, 2]。
*   **3. 產地**：未提及
*   **4. 用在哪？（系統、設備或位置）**：燃料氣減壓設備（Fuel Gas Reducing Pressure Skid）[1]。

請問您需要我進一步說明這組安裝在燃料氣減壓設備的流量計目前紀錄了什麼樣的問題（例如流量控制不佳的狀況）嗎？

## Parenting Advice for the Digital Age

**Defining the Parameters**

I'm now focused on clarifying the objective: extracting details about flow meters ("流量計"). My primary targets are the brand (廠牌), model (型號), and country of origin (產地). I'm concentrating on these key attributes as the core of this retrieval process.




## GT 相關資料

根據提供的來源文件，以下是系統及設備中提及的流量計（Flow Meter / Flow Transmitter）詳細列表。所有來源皆未具體標示儀器的製造國家或產地，因此產地皆標註為「未提及」。

*   **1. Swagelok (世偉洛克)**
    *   **廠牌：** Swagelok [1-3]
    *   **型號：** VAF-G2-2466-3-0-Y (另有 G 系列與 M 系列變面積流量計通用說明) [1, 2, 4]
    *   **產地：** 未提及
    *   **用在哪：** 現場儀表，作為變面積流量計/流量指示器使用（設備標籤 CKB01BF003, CKB01BF004）[1, 2]。

*   **2. Honeywell (漢威聯合)**
    *   **廠牌：** Honeywell [5, 6]
    *   **型號：** XNX/Optima [5, 6]
    *   **產地：** 未提及
    *   **用在哪：** 燃氣渦輪機隔間通風管道 (Turbine Compartment Ventilation Duct) 的危險氣體檢測流量變送器。設備標籤：96HTF-1A, 96HTF-1B [5-8]。

*   **3. Micro Motion (Emerson 旗下)**
    *   **廠牌：** Micro Motion [9, 10]
    *   **型號：** 感測器型號為 CMFHC2M818N2BIEZZX_34270MCRTHTD1CV01PHSP；變送器型號為 2700R12BBIEZSX_07244PH [9-11]。 (文件中亦提供 Micro Motion 1000 與 2000 系列變送器的綜合選型規格 [12])。
    *   **產地：** 未提及
    *   **用在哪：** 燃料氣流量測量系統 (Fuel Gas Flow Measurement System)，作為科里奧利 (Coriolis) 質量流量計使用。設備標籤：96FM-4, MBP01BF001, MBP01BF002 [9-11, 13]。

*   **4. McCrometer**
    *   **廠牌：** McCrometer [14]
    *   **型號：** VH02-A1SN3-M [14]
    *   **產地：** 未提及
    *   **用在哪：** 水洗系統 (Water Wash System)，作為 V錐流量計 (Wafer Cone Flowmeter) 使用。設備標籤：WW-FM-1 [14]。

*   **5. Rosemount (Emerson 旗下) - 水洗泵排放流量計**
    *   **廠牌：** Rosemount [15, 16]
    *   **型號：** 3051CD2A02A1JH2K8M4Z1 [15, 16]
    *   **產地：** 未提及
    *   **用在哪：** 水洗泵排放 (Water Wash Pump Discharge) 的差壓式流量變送器。設備標籤：96WW-5, xDT01BF002 [15, 16]。

*   **6. Rosemount (Emerson 旗下) - 水出口與給水流量計**
    *   **廠牌：** Rosemount [17, 18]
    *   **型號：** 3051CD2F02A1JS5E7M5Q4Q8 [17, 18]
    *   **產地：** 未提及
    *   **用在哪：** 用於燃氣加熱器系統 (G010) 的水出口流量差壓變送器 (Water Outlet Flow DP Transmitter) 及中壓給水流量孔板差壓變送器 (IP Feed Water Flow Orifice DP Transmitter)。設備標籤：96PH-F1, 96PH-W7A, 96PH-W7B [17, 18]。

*   **7. Hedland**
    *   **廠牌：** Hedland [19]
    *   **型號：** H883S-030 [19]
    *   **產地：** 未提及
    *   **用在哪：** 清潔劑槽排放 (Detergent Tank Discharge) 的視覺流量指示器 / 水基流體流量計。設備標籤：FI-WW-1 [19, 20]。

*   **8. Endress+Hauser (E+H)**
    *   **廠牌：** Endress+Hauser [21]
    *   **型號：** t-mass 65F [21, 22]
    *   **產地：** 未提及
    *   **用在哪：** 用於工業氣體與壓縮空氣的直接質量流量在線測量 (Direct mass flow measurement of industrial gases and compressed air) [21, 22]。

*   **9. Rosemount 差壓流量計系列 (綜合型錄規格)**
    *   **廠牌：** Rosemount [23, 24]
    *   **型號：** 2051CF 及 3051CF 系列流量計（包含 CFA 阿牛巴平均皮托管、CFC 緊湊型調節孔板、CFP 整體孔板流量計）[23, 24]。
    *   **產地：** 未提及
    *   **用在哪：** 文件中作為氣體、液體與蒸汽流量測量的通用設備選型指南，並未標註於特定系統的設備標籤中 [23, 24]。

## 燃氣隔離閥安全閥清單

**Refining Keyword Searches**

I'm now refining my search terms to zero in on flow meters more precisely. I've expanded my search to include terms such as "FLOWRATE TRANSMITTER," but the initial results still appear to be related to valves, specifically block valves associated with the transmitters. It seems the provided documents are almost entirely lists of valves, including manual, control, and safety valves. I haven't found a direct mention of a flow meter yet. I am going to expand my search to include the term "FIT," as it has been helpful in the past.




## Hsinta Power Plant Cracken Thermocouple Assembly EOMR

**Pinpointing Key Data**

I've moved on to examining the documents, now. I am searching for specific data points and trying to classify them. I'm focusing on "flow meter," "流量計," and related terms. If found, I am pulling the brand, model, country of origin, and usage location. If something is missing, it will be labeled accordingly. No mentions result in a response of "無".




## 燃氣渦輪機跳脫邏輯圖

根據您提供的所有來源文件（包含燃氣輪機跳機邏輯圖、熱回收水蒸汽產生器及汽輪機保護清單等），文件內容主要著重於控制邏輯、設備標籤（Tag Number）與跳機保護設定值，**並未記載任何儀器的廠牌、製造商型號或產地**。

以下為來源文件中提及的所有流量計（流量傳送器）及其相關資訊：

*   **燃氣輪機機箱排氣道危險氣體偵測器流量傳送器 (標籤：96HTF-1A, 1B)**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：燃氣輪機機箱排氣道（GT Compartment Extract Duct），用於監控危險氣體偵測系統的氣流，若流量過低將觸發警報或跳機 [1, 2]。

*   **高壓一次貫通飼水流量計 (標籤：G11LAB16BF001, G11LAB16BF002, G11LAB16BF003)**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：熱回收水蒸汽產生器（HRSG）的高壓一次貫通（HP OT）飼水系統中，用於監控高壓飼水流量 [3]。

*   **高壓蒸汽流量計 (標籤：G11LBA11BF911)**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：水蒸汽循環系統（WSC）的高壓主蒸汽管路中，用於高壓終端減溫器過度噴水跳機保護邏輯之流量監控 [4]。

*   **高壓終端減溫器噴霧水流量計 (標籤：G11LAE12BF901)**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：高壓終端減溫器（HP terminal attemperator）的噴霧水系統，用於監控噴霧水流量以防止過度注水 [4, 5]。

*   **高溫再熱蒸汽流量計 (標籤：G11LBB31BF911)**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：水蒸汽循環系統（WSC）的高溫再熱（HRH）蒸汽管路中，用於高溫再熱終端減溫器過度噴水跳機保護邏輯之流量監控 [6]。

*   **高溫再熱終端減溫器噴霧水流量計 (標籤：G11LAF32BF901)**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：高溫再熱終端減溫器（HRH terminal attemperator）的噴霧水系統，用於監控噴霧水流量以防止過度注水 [6]。

*(備註：上述提及的編號如 96HTF-1A 或 G11LBA11BF911 皆為電廠系統編碼/設備標籤 (Tag Number)，而非製造廠商的產品型號。)*

## 採購合約與公開徵求注意事項

**Assessing for Omissions**

I've determined I need to report "未提及" if flow meters aren't mentioned, and "無" if they're completely absent. Now, I'm analyzing the provided transcript to identify instances where the term appears. Scanning the transcript, I've confirmed that the term "流量計" has not been found in the initial four scans. I will continue to work on assessing the remaining source data.




## ST保安蒸汽輪機閥門測試要求

根據來源文件，系統中確實有使用到多款流量計與流量傳送器。由於來源文件多為輸入/輸出（I/O）清單、連接點清單與系統安全保護清單，因此僅列出設備標籤（Tag）與應用位置，**所有流量計的廠牌、型號及產地在文件中皆「未提及」**。

以下為文件中所列出的流量計及其詳細資訊：

*   **氫氣流量累加器 / 傳送器 (H2 Flow Totalizer / Transmitter)**
    1. **廠牌**：未提及
    2. **型號**：未提及（儀表/系統標籤為 FQIC-2950 / MKG32BF001）
    3. **產地**：未提及
    4. **用在哪**：發電機氫氣系統中，用於測量從氫氣高壓減壓站送至氣體控制閥組（Gas Control Valves Assembly）的氫氣進氣流量 [1-3]。

*   **發電機端子箱流量傳送器 (Flow Transmitter - Gen Terminal Enclosure)**
    1. **廠牌**：未提及
    2. **型號**：未提及（儀表/系統標籤為 96HGT-1, 96HGT-2, 96HGT-3, 96HGT-4 等）
    3. **產地**：未提及
    4. **用在哪**：發電機端子箱 (Gen Terminal Enclosure) [4-7]。

*   **發電機集電環室流量傳送器 (Flow Transmitter - Gen Collector Compartment)**
    1. **廠牌**：未提及
    2. **型號**：未提及（儀表/系統標籤為 96HGF-7A, 96HGF-7B）
    3. **產地**：未提及
    4. **用在哪**：發電機集電環室 (Gen Collector Compartment) [8, 9]。

*   **氫氣供應管線流量計開關 (H2 supply line flow meter switch)**
    1. **廠牌**：未提及
    2. **型號**：未提及（儀表/系統標籤為 PSL-2930 / MKG40BP301 / MKG32CF311）
    3. **產地**：未提及
    4. **用在哪**：發電機氫氣供應管線（H2 supply line）上。作為安全儀表系統（SIS）的一部分，用於偵測管線是否有高流量狀況，以判斷是否發生氫氣洩漏（H2 Leakage）[10-12]。

*   **科氏流量計 (Coriolis Flowmeter)**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪**：燃料氣體系統（Fuel Gas System），安裝於燃料氣體進出口的管線上 [13, 14]。

## 設備元件與備品價格清單

根據來源文件，文件中提到了兩項流量計相關設備（流量感測器與流量傳送器），詳細資訊如下：

**1. 流量感測器 (Flow sensor)**
*   **廠牌**：JUMO [1]
*   **型號**：FM010（文件中描述另包含 JUMO Flow TRANS PWI01 406020） [1]
*   **產地**：未提及 
*   **用在哪？**：未提及（文件中僅列於備品清單第11項，未標示具體所屬系統或設備） [1]

**2. 流量傳送器 (Flow Transmitter)**
*   **廠牌**：Burkert [1]
*   **型號**：8022 [1]
*   **產地**：未提及 
*   **用在哪？**：未提及（文件中僅列於備品清單第12項，未標示具體所屬系統或設備） [1]

請問您需要我進一步為您整理這兩項流量設備的其他規格（例如電壓、輸出訊號、數量或價格）嗎？

## Rosemount DP 液位變送器規格表

在提供的來源文件中，主要介紹的產品為 Rosemount 差壓液位傳送器與隔膜密封系統，對於「流量計 (flow meters)」僅有通泛的提及，並無特定流量計的詳細規格。以下為文件中所能找到的相關資訊：

*   **1. 廠牌：** Rosemount [1]。
*   **2. 型號：** 未提及（文件中僅泛指「所有的 Rosemount 流量計 (All Rosemount flow meters)」，並未列出具體的流量計型號）[1, 2]。
*   **3. 產地：** 未提及 [1]。
*   **4. 用在哪：** 未提及（文件中並未指出裝設於特定的系統、設備或位置，僅通用性地說明可透過「DP 流量尺寸與選型工具」來評估尺寸，以符合特定的應用需求）[1, 3]。

## 興達二號機組影響區域與系統列表

根據來源文件，為您整理出文件中所提及的流量計（包含流量傳送器）及其相關資訊：

*   **Fuel Flow-meter (Coriolis)（科氏力燃料流量計）**
    1. **廠牌**：未提及
    2. **型號**：未提及（僅提及原理為 Coriolis 科氏力）
    3. **產地**：未提及
    4. **用在哪？**：用於 **GT21 機組廠區外燃氣系統**（GT Fuel Gas System Off Base Unit 21）[1, 2]。

*   **H2 flow totalizer（氫氣流量累計儀）**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪？**：用於 **GT21 發電機氫氣控制盤**（GT21 Generator H2 Panel）[3]。

*   **Flow Transmitter（流量傳送器，KKS碼：G22EKT50BF001、G22EKT50BF002、G22EKT50BF003）**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪？**：列於 **BOP & HRSG 的受損散裝材料清單**中，但未明確指出具體安裝設備或系統[4]。

*   **HPOT Flow transmitter（HPOT 流量傳送器，KKS碼：G22LAB16BP004）**
    1. **廠牌**：未提及
    2. **型號**：未提及
    3. **產地**：未提及
    4. **用在哪？**：列於 **BOP & HRSG 的受損散裝材料清單**中，依名稱顯示是應用於 **HPOT（High Pressure Once Through，高壓系統）**[4]。

目前文件中皆未提供這些流量計的廠牌、型號與產地。請問您需要我協助透過搜尋工具（discover_sources）進一步查找這些特定設備（或 KKS 碼）的詳細規格或廠牌資訊嗎？

## 爆炸性環境可燃氣體檢測儀性能要求

來源文件中僅一般性地提及「流量計」（flowmeter）與「流量測量裝置」（flow measuring device），並未提及特定的商業產品資訊。其詳細資訊如下：

* **廠牌**：未提及
* **型號**：未提及
* **產地**：未提及
* **用在哪？**：
  * 用於氣體偵測器的**校正設備**中，配備於流量調節器上，以指示及調整進入儀器的校正氣體或測試氣體流量 [1]。
  * 作為**測試設備**的一部分，在評估感測器反應時間等性能時，用於測量供應給儀器或感測器的乾淨空氣與測試氣體流量 [2, 3]。

## 複二機大修及儀控元件更新詳細價目表-田課長資料

根據來源文件，以下為相關系統與設備中所使用到的流量計（含流量運算電腦與相關模組）詳細資訊。所有文件中皆 **「未提及」** 任何流量計的製造國家或產地：

**1. 氣體超音波流量計 (天然氣超音波流量計)** [1, 2]
*   **1. 廠牌**：KROHNE
*   **2. 型號**：ALTOSONIC V12（或同等品）
*   **3. 產地**：未提及
*   **4. 用在哪**：複循環氣渦輪機組之天然氣系統現場配置。

**2. 超音波氣體流量計** [3-6]
*   **1. 廠牌**：SIEMENS
*   **2. 型號**：FUG1010 Gas check meter（Sensor型號: Dual Path by D1H）
*   **3. 產地**：未提及
*   **4. 用在哪**：複循環機組。

**3. 超音波流量計 (多款型號)** [7-11]
*   **1. 廠牌**：KRONHE
*   **2. 型號**：UFC500K、UFC 400-IC（或同等品）、OPTISONIC 3400（或同等品）
*   **3. 產地**：未提及
*   **4. 用在哪**：複循環儀資電子設備檢修系統中。

**4. 電磁式流量計** [7, 9-11]
*   **1. 廠牌**：E+H
*   **2. 型號**：330
*   **3. 產地**：未提及
*   **4. 用在哪**：複循環儀資電子設備檢修系統中。

**5. 電磁式流量計 / 冷卻水流量計** [8, 12, 13]
*   **1. 廠牌**：SITRANS (Siemens) / 部分標示為未提及 
*   **2. 型號**：F M MAG 5000（或同等品）、F M MAG 6000（或同等品）、MAG5100+MAG6000
*   **3. 產地**：未提及
*   **4. 用在哪**：複循環儀資電子設備，以及複循環一號機、二號機之冷卻水系統。

**6. 玻璃管流量計模組 (用於液位計檢修)** [14, 15]
*   **1. 廠牌**：Brooks
*   **2. 型號**：Sho-Rate Glass Tube Flow Meter Module: 1355GAF2ABFV1AAA（或同等品）
*   **3. 產地**：未提及
*   **4. 用在哪**：複循環機組水質監視儀器（作為玻璃管液位計檢修用料）。

**7. 天然氣流量運算電腦 / 流量電腦** [1, 2, 7-11]
*(註：此為接收流量計訊號進行補償計算之核心電腦設備)*
*   **1. 廠牌**：KROHNE / SOLARTRON
*   **2. 型號**：SUMMIT 8800（或同等品） / 7925
*   **3. 產地**：未提及
*   **4. 用在哪**：氣渦輪機現場控制室(PCC)機櫃內，以及複循環儀資電子設備天然氣系統之流量計算。

---

**8. 其他於各系統中提及，但「未標示廠牌與型號」的流量計** [16-21]
*   **1. 廠牌**：未提及
*   **2. 型號**：未提及 (僅標示尺寸如4吋、6吋、8吋、10吋或種類如縮孔式)
*   **3. 產地**：未提及
*   **4. 用在哪**：
    *   **水廠及廢水場**：水廠流量計、廢水場流量計 [16, 17]。
    *   **汽輪機與鍋爐系統**：飼水及蒸汽系統 (縮孔式流量計) [18]。
    *   **冷凝水系統**：冷凝水泵出口 (10吋流量計)、冷凝水預熱器進口 (4吋流量計) [18, 19]。
    *   **飼水系統**：高壓汽鼓進口飼水 (8吋流量計)、高壓飼水泵冷卻水流量計 [19, 20]。
    *   **其他複循環機組**：複循環電磁式流量計 (6吋流量計) [21]。

## 興達發電廠辦事細則

**Analyzing Device Mentions**

I'm now focusing on the devices mentioned, specifically those related to flow. While "流量計" isn't explicitly used, "流量傳送器" and "流量" appear. I'm noting the context of each, like "機組" for transmitters and "汽輪機" or "輸煤皮帶機" for flow devices. I'm keeping track of the desired details (brand, model, origin), and marking them as "Not mentioned" as needed. My current focus is to refine this and prepare the presentation of flow-related device details, even if the term isn't identical.




## 水火力發電廠採購權責金額彙總表

**Narrowing the Focus**

I'm now zeroing in on defining the application and format for extracting flow meter information. I've decided to use bullet points, specifying application/location (system, equipment, or location) and marking unmentioned info as "未提及" or "None" if no flow meters are present. I'm focusing on the procurement document, aiming to extract the relevant details.




## 閥類相關勞務包工項

文件中提及的各項流量計詳細資訊如下。**請注意，所有來源文件中皆未提及任何流量計的實際廠牌、型號與製造產地**（文件中僅要求廢水場流量計的年度校正報告中需記載廠牌與型號，但並未明列具體廠牌資訊）[1, 2]：

1. **水廠流量計**
   * 1. 廠牌：未提及
   * 2. 型號：未提及
   * 3. 產地：未提及
   * 4. 用在哪？：水廠（造水功能系統及氣動閥相關位置）[3-5]。

2. **廢水場流量計**
   * 1. 廠牌：未提及
   * 2. 型號：未提及
   * 3. 產地：未提及
   * 4. 用在哪？：廢水處理場 [1, 2]。

3. **飼水及蒸汽流量計**
   * 1. 廠牌：未提及
   * 2. 型號：未提及
   * 3. 產地：未提及
   * 4. 用在哪？：飼水及蒸汽系統（包含流量計的縮孔檢修與管路回裝）[6-10]。

4. **冷凝水泵出口流量計**
   * 1. 廠牌：未提及
   * 2. 型號：未提及
   * 3. 產地：未提及
   * 4. 用在哪？：冷凝水泵出口管路 [7, 11]。

5. **高壓汽鼓進口飼水流量計**
   * 1. 廠牌：未提及
   * 2. 型號：未提及
   * 3. 產地：未提及
   * 4. 用在哪？：高壓汽鼓進口飼水管路 [11, 12]。

6. **冷凝水預熱器進口流量計**
   * 1. 廠牌：未提及
   * 2. 型號：未提及
   * 3. 產地：未提及
   * 4. 用在哪？：冷凝水預熱器進口管路 [12, 13]。

7. **高壓飼水泵冷卻水流量計**
   * 1. 廠牌：未提及
   * 2. 型號：未提及
   * 3. 產地：未提及
   * 4. 用在哪？：高壓飼水泵冷卻水管路 [14, 15]。

8. **天然氣流量計**
   * 1. 廠牌：未提及
   * 2. 型號：未提及
   * 3. 產地：未提及
   * 4. 用在哪？：天然氣系統（安裝於原有位置，並配接訊號線至氣渦輪機DCDAS系統）[14, 16]。

**補充說明**：
若您同時在尋找與流量偵測相關的儀表，文件中另有提及一款「**流量開關**」（Flow Switch），其詳細資訊如下：
* 1. 廠牌：**SOR** [17]
* 2. 型號：**1520** [17]
* 3. 產地：未提及
* 4. 用在哪？：**循環水泵潤滑水**系統 [13, 17, 18]。

請問您是否還需要針對這份文件中的其他儀控設備（如傳送器、壓力開關、溫度錶等）進行類似的盤點與整理？

## SCR

根據來源文件，文件中用於量測流率/流速的流量計（流速/流率分析儀）資訊如下：

*   **1. 廠牌**：未提及
*   **2. 型號**：**Flowsic100H**（文件中亦標示為 FLOWSIC100 或 FLOWSIC 100H）[1-3]
*   **3. 產地**：未提及
*   **4. 用在哪？（系統、設備或位置）**：用於**連續自動監測設施（CEMS, Continuous Emission Monitoring System）**。具體位置為興達發電廠一號機（Unit 1 CEMS）的煙道排放口，作為流速/流率分析儀（Velocity/ Flow analyzer），以監測排放流率與流速 [1, 4-7]。

文件中亦詳細列出了針對此流量計（Flowsic100H）所需進行的零點/全幅偏移測試、168小時運轉測試及相對準確度測試查核（RATA）等規範 [1-3, 8]。請問您會需要進一步了解此型號流量計在這些現場測試中的「合格標準（Criteria）」或「測試程序」嗎？

## 興達電廠複循環儀資設備維護工作特訂條款

在來源文件中，共有提及以下幾種**流量計**的相關維護與拆裝工作，但文件中均未具體說明其廠牌、型號與產地。詳細彙整如下：

**1. 各式流量計** [1]
*   **廠牌**：未提及
*   **型號**：未提及
*   **產地**：未提及
*   **用在哪**：未提及具體設備位置（僅說明須配合委外校正進行拆卸、測試洩漏及回裝）。

**2. HRSG 高、中、低壓飼水與蒸氣流量計** [2]
*   **廠牌**：未提及
*   **型號**：未提及
*   **產地**：未提及
*   **用在哪**：使用於 HRSG（熱回收鍋爐）的高壓、中壓、低壓飼水系統以及蒸氣系統中，包含流量計縮孔的檢修工作。

**3. 天然氣流量計** [3]
*   **廠牌**：未提及
*   **型號**：未提及
*   **產地**：未提及
*   **用在哪**：天然氣系統管線中。文件提到安裝於原有位置後，需依說明書配置訊號線至氣渦輪機的 DCDAS 系統。

（註：文件中另有提及「流量錶」與「流量開關」的檢查、更新與校調工作 [4, 5]，但也同樣未註明廠牌、型號、產地及具體使用位置。）

請問您是否需要我進一步為您尋找文件中關於其他儀控設備（如控制閥、傳送器等）的廠牌與規格資訊呢？

## 電廠儀控設備年度維護及檢修工程

根據來源文件，文件中所提及的流量計及其詳細資訊如下（若文件未提供該項資訊，皆已標註「未提及」）：

**1. 奧多曼式流量計（2吋用水平衡水錶）**
*   **1. 廠牌：** 未提及
*   **2. 型號：** WT50 或同等品 [1, 2]
*   **3. 產地：** 未提及
*   **4. 用在哪：** 用水平衡水錶檢修更換（2吋口徑） [1, 2]

**2. 奧多曼式流量計（4吋用水平衡水錶）**
*   **1. 廠牌：** 未提及
*   **2. 型號：** WT100 或同等品 [2]
*   **3. 產地：** 未提及
*   **4. 用在哪：** 用水平衡水錶檢修更換（4吋口徑） [2]

**3. 奧多曼式流量計（6吋用水平衡水錶）**
*   **1. 廠牌：** 未提及
*   **2. 型號：** WT150 或同等品 [2]
*   **3. 產地：** 未提及
*   **4. 用在哪：** 用水平衡水錶檢修更換（6吋口徑） [2]

**4. Riken Keiki MC Filter 流量監測裝置**
*   **1. 廠牌：** Riken Keiki [3]
*   **2. 型號：** 未提及（僅標明規格為 13.5*16.5cm 或同等品） [3]
*   **3. 產地：** 未提及
*   **4. 用在哪：** GT（氣渦輪機） [3]

**5. 電磁式流量計（廢水廠6吋）**
*   **1. 廠牌：** GS [4]
*   **2. 型號：** GSM2000 或同等品 [4]
*   **3. 產地：** 未提及
*   **4. 用在哪：** 廢水廠（管徑尺寸為6”） [4, 5]

**6. 超音波流量計（廢水廠4"～6"）**
*   **1. 廠牌：** UMI [4]
*   **2. 型號：** UF300 或同等品 [4]
*   **3. 產地：** 未提及
*   **4. 用在哪：** 廢水廠（管徑尺寸為4”～6”） [4]

**7. 電磁式流量計（熱回收鍋爐砂濾槽）**
*   **1. 廠牌：** UMI [6]
*   **2. 型號：** UC200+UF900 或同等品 [6]
*   **3. 產地：** 未提及
*   **4. 用在哪：** 熱回收鍋爐沖放水區砂濾槽 [6, 7]

**8. 電磁式流量計（熱回收鍋爐緩衝槽進口）**
*   **1. 廠牌：** YOKOGAWA [6]
*   **2. 型號：** AXG150-GA000CA1AL212B-1JA12 或同等品 [6]
*   **3. 產地：** 未提及
*   **4. 用在哪：** 熱回收鍋爐沖放水區緩衝槽進口 [6]

**9. 電磁式流量計（生活汙水區）**
*   **1. 廠牌：** GS [8]
*   **2. 型號：** GSM2000-100ACA-11C14 或同等品 [8]
*   **3. 產地：** 未提及
*   **4. 用在哪：** 生活汙水區 [8]

**10. 金屬管面積式流量計**
*   **1. 廠牌：** FLOWMETER TOKYO KEISO [8]
*   **2. 型號：** M-951 或同等品 [8]
*   **3. 產地：** 未提及
*   **4. 用在哪：** 加藥系統（管徑尺寸為3”） [8]

**11. SCR流量計**
*   **1. 廠牌：** 未提及
*   **2. 型號：** 流量計 97HAA-B013011V000000H000000 或同等品（搭配轉換器型號 IMT31A-4A0560D1100003 或同等品） [9]
*   **3. 產地：** 未提及
*   **4. 用在哪：** SCR系統 [9]

---
**其他於文件中提及，但完全未註明廠牌與型號的流量計：**
*   **廠牌：** 未提及
*   **型號：** 未提及
*   **產地：** 未提及
*   **用在哪（分布於以下系統/設備）：**
    *   取樣管路取樣水流量計 [10]
    *   燃油/燃氣質量流量計 [11, 12]
    *   鍋爐流量噴嘴元件（3吋及5吋） [13, 14]
    *   水廠流量計 [15]
    *   一般廢水放流水流量計 [16]
    *   HRSG 高、中、低壓飼水與蒸氣流量計 [17]
    *   天然氣流量電腦與流量計 [18]
    *   冷凝水泵出口流量計（10吋） [19]
    *   高壓汽鼓進口飼水流量計（8吋） [20]
    *   冷凝水預熱器進口流量計（4吋） [20]

## LV system Boards(HRSG) testing (G21)

**Analyzing Source Documents**

I've completed my initial scan of all provided sources. I found general references to "flow" in multiple documents, but no direct mentions of specific flow meters with their associated brands and models. I've noted that "parameters such as temperature, vibration, pressure, wind speed, and flow" are mentioned in several places, but they are not specific to flow meter data. I'm now proceeding with further review to see if the information is mentioned elsewhere, or if further processing or inference can be applied. I found no flow meters in Source 5 and 6, and none mentioned in Source 7 either.




## GE Gas Turbine and Generator Operation & Maintenance

**1. 孔口法蘭管接頭組件（Orifice Flange Union Assembly - 高品質流量計量組件）**
*   **1. 廠牌：** 未提及（文件中僅列出相關地址：800 Wellington Avenue Cranston, RI 02910）[1]
*   **2. 型號：** 未提及
*   **3. 產地：** 未提及（地址位於美國，但未明確標示為產地）
*   **4. 用在哪？：** 安裝於液體或氣體管線中，用於流體的流量計量（Flow metering）[2]。

**2. 給水出口與中壓給水入口流量計孔板（Feed Water Outlet / IP Feed Water Inlet Flow Meter Orifice）**
*   **1. 廠牌：** 未提及（文件標註確切規格將由模組供應商 Skid vendor 決定）[3]
*   **2. 型號：** 未提及
*   **3. 產地：** 未提及
*   **4. 用在哪？：** 系統給水出口管線與中壓（IP）給水入口管線上[3]。

**3. 排氣流量計與氣體分析儀流量計（Vent Flow Meter / Gas Analyzer Flow Meter）**
*   **1. 廠牌：** 未提及
*   **2. 型號：** 未提及
*   **3. 產地：** 未提及
*   **4. 用在哪？：** 發電機的氫氣控制系統（Hydrogen Control System）之通風與氣體分析管線中[4]。

**4. 質量流量控制器（Mass Flow Controllers）**
*   **1. 廠牌：** Environment One Corporation（此為所屬之雙氫氣控制面板製造商）[5]
*   **2. 型號：** 未提及（僅提及隸屬於 DHCP2 雙氫氣控制面板設備）[6]
*   **3. 產地：** 美國（Niskayuna, New York USA）[5]
*   **4. 用在哪？：** 氫氣冷卻發電機的雙氫氣控制面板（DHCP2）中，一組用於透平端（TE），另一組用於集電端（CE），主要用來控制兩端的氣體清除率（Scavenge rate）[7]。

**5. 蒸發冷卻器水流量計（Evaporative Cooler Flowmeter）**
*   **1. 廠牌：** 未提及
*   **2. 型號：** 未提及
*   **3. 產地：** 未提及
*   **4. 用在哪？：** 氣渦輪機進氣過濾室的蒸發冷卻器系統（Evaporative Cooler）中，與手動閥門配置在一起，用於測量並確認分配至冷卻介質的所需水量[8, 9]。

## Hsinta Power Plant Cracken Thermocouple Assembly EOMR

**Evaluating the Relevance**

I've determined that "未提及" will be used when specific data is missing for flow meters, and "無" will indicate no flow meters are present. I'm focusing on keyword scanning, identifying "flow meter" and its variations. My initial scan has yielded no results, and my evaluation reveals the sources primarily discuss thermocouples, not flow meters. The sources provided do not reference "flow meters", which means I will have to provide the user with the result of "無".




## LTA.3_Chemical Feed System

根據提供的來源文件，系統中使用的流量計（包含流量指示器與流量開關）詳細資訊如下：

### 流量計 / 流量指示器 (Flow Meter / Flow Indicator)

**1. 金屬管流量計附開關 (Metal Tube Flow Meter with Switch)**
*   **廠牌：** NEW-FLOW [1, 2]
*   **型號：** BF300-GS-M1-A1-A-A-60-4F-0-L-S-0-N-N-2 [1, 2]
*   **產地：** 未提及 [1, 2]
*   **用在哪：** 
    *   氨加藥系統 (Ammonia Feed System) 的加藥泵浦出口 (Ammonia Feed Pump Outlet) [1]。
    *   聯氨加藥系統 (Hydrazine Feed System) 的加藥泵浦出口 (Hydrazine Feed Pump Outlet) [2]。

**2. 金屬管流量計附開關 (Metal Tube Flow Meter with Switch)**
*   **廠牌：** NEW-FLOW [3, 4]
*   **型號：** MF200-T-GS-C1-A-A-60-2F-IP-L-S [3, 4]
*   **產地：** 未提及 [3, 4]
*   **用在哪：** 磷酸鹽加藥系統 (Phosphate Feed System) 中，通往低壓 (LP) 鍋爐汽鼓及中壓 (IP) 鍋爐汽鼓的加藥泵浦出口管線上 [3, 4]。

**3. 樣品流量指示調節閥 (Sample Flow Indicator - regulation valve)**
*   **廠牌：** PurgeMaster [5, 6]
*   **型號：** A6200 [5, 6]
*   **產地：** 未提及 [5, 6]
*   **用在哪：** 化學取樣系統 (Sampling System) 的樣品流量指示與調節 [5, 6]。

**4. 冷卻管線流量指示器 (Flow Indicator for cooler line)**
*   **廠牌：** Flowpoint [6]
*   **型號：** SFS-015-2 [6]
*   **產地：** 未提及 [6]
*   **用在哪：** 化學取樣系統 (Sampling System) 的冷卻器管線 (Cooler line) [6]。

---

### 補充：流量開關 (Flow Switch)
（註：文件中亦提及做為流體偵測與警報使用的流量開關，為求資訊完整一併列出）

**1. 熱傳導式流量開關 (Thermal Dispersion Flow Switch)**
*   **廠牌：** FINETEK [7-9]
*   **型號：** SPX10000-CACA507MBE-0040 [7-9]
*   **產地：** 未提及 [7-9]
*   **用在哪：** 氨水加藥系統 [7]、聯氨加藥系統 [8] 及磷酸鹽加藥系統 [9, 10] 中，附洗眼器的安全淋浴設備 (Safety-Shower with Eye-Wash) 的飲用水入口處。

**2. 流量開關 (Flow Switch)**
*   **廠牌：** IFM [6, 11]
*   **型號：** SI5002 [6, 11]
*   **產地：** 未提及 [6, 11]
*   **用在哪：** 化學取樣系統 (Sampling System) 中 [6, 11]。


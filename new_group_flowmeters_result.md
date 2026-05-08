# 流量計尋找結果報告 (新增群組)

此報告針對「流量計尋找筆記本群組」中的 6 本筆記本，查詢其流量計相關資訊。

## [06] 全廠公用與輔助系統

綜合所有來源文件與我們先前的對話紀錄，為您統整出各系統中所使用到的「流量計（或流量傳送器）」詳細資訊如下：

**1. 超音波流量計 (Ultrasonic Flow Meter)**
*   **廠牌**：RMG [1, 2]
*   **型號**：GT400 (或標示為 USM GT400) [1, 2]
*   **產地**：未提及 [1, 2]
*   **用在哪？**：燃氣計量與分析系統 (Fuel Gas Metering and Analyzing Equipment)，安裝於氣體計量管線上 (設備標籤: C00EKU10/20/30BF001, C00EKU20BF001/2) [1, 2]。

**2. 渦流流量計 (Vortex Flow Meter)**
*   **廠牌**：ABB [3, 4] (及歷史對話)
*   **型號**：FSV430 [3, 4] (及歷史對話)
*   **產地**：未提及 [3, 4]
*   **用在哪？**：空氣壓縮機組 (Air Compressor Package)，用於量測空氣壓縮機的出口流量 (Compressor outlet flow rate，設備標籤: =C00QEA11/12/13BF301) [3, 4]。

**3. 金屬管轉子流量計 (Rotameter / Metal tube variable area type)**
*   **廠牌**：TOKYO KEISO (東京計裝) (來自歷史對話)
*   **型號**：AM91LW (來自歷史對話)
*   **產地**：未提及 [5, 6]
*   **用在哪？**：空氣壓縮機組 (Air Compressor Package)，安裝於空氣乾燥機用於再生氣體流量量測 (Regeneration Flowmeter，設備標籤: =C00QFA11/12/13BF571) [5, 6]。

**4. 整合型流量計 (Coplanar Flowmeter)**
*   **廠牌**：Rosemount (來自歷史對話)
*   **型號**：2051CF (來自歷史對話)
*   **產地**：未提及 
*   **用在哪？**：燃氣取樣系統 (Fuel Gas Sampling System) 作為流量量測使用，但文件中未明確註明具體的設備安裝點或 P&ID 確切位置 (來自歷史對話)。

**5. 飲用水進水流量計 (Inlet Water Flow Meter)**
*   **廠牌**：未提及 [7]
*   **型號**：未提及 [7]
*   **產地**：未提及 [7]
*   **用在哪？**：公用廠區的過濾/飲用水系統 (Traveling Water System)，用於飲用水儲水槽進水端 (Potable Water Storage Tank Inlet Water Flow Meter，設備標籤: 0-FQI-PO028) [7]。

**6. 飲用水泵排放端流量傳送器 (Flow Transmitter / Indicator)**
*   **廠牌**：未提及 [8]
*   **型號**：未提及 [8]
*   **產地**：未提及 [8]
*   **用在哪？**：公用廠區的飲用/回收水系統 (Potable / Reuse Water System)，安裝於飲用水泵浦排放總管 (Potable Water Pumps Discharge Header，設備標籤: 0-FQIT-PO007) [8]。

**7. 原水輸送泵排放端流量傳送器 (Flow Transmitter / Indicator)**
*   **廠牌**：未提及 [9]
*   **型號**：未提及 [9]
*   **產地**：未提及 [9]
*   **用在哪？**：公用廠區的原水系統 (Raw Water System)，安裝於原水輸送泵浦排放總管 (Raw Water Transfer Pumps Discharge Header，設備標籤: 0-FIT-RW006) [9]。

**8. 凝結水流量傳送器 (Flow Transmitter)**
*   **廠牌**：未提及 [10]
*   **型號**：未提及 [10]
*   **產地**：未提及 [10]
*   **用在哪？**：低壓旁通蒸汽控制閥冷凝水入口 (LP Bypass Steam Control Valve Condensate Inlet Flow，設備標籤: C10LAF31BF001) [10]。

*(備註：除了上述具有計量功能的「流量計」與「流量傳送器」外，在 HVAC 空調系統（如海水電解室等）中亦有配備多台 **「流量開關 (Flow Switch)」** 用於冰水主機與冷凝器出水流量的高低警報，廠牌為 Honeywell，型號為 FS6-1 [11, 12]，因其僅作開關觸發用途，故作為補充資訊提供給您。)*

## [03] 熱回收鍋爐

以下是根據來源文件整理出的所有流量計（包含流量傳送器、流量元件及流量開關）的詳細資訊：

*   **Samil Ind Co., Ltd.**
    *   **型號**：SFN（長半徑流量噴嘴 / Flow Nozzle）、SVT（機加工文氏管 / Venturi）、SOP-SOF（孔口板與法蘭 / Orifice）[1, 2]。
    *   **產地**：未提及。
    *   **用在哪**：HRSG（熱回收蒸汽發生器）系統各主要管線的流量量測。
        *   **SFN**：用於高壓/中壓飼水流量 (HP/IP Feedwater Flow)、飼水加熱器出口流量 (FWHTR Outlet Flow) [1, 2]。
        *   **SVT**：用於高壓/中壓/低壓主蒸汽流量 (HP/IP/LP Steam Flow) [1, 2]。
        *   **SOP-SOF**：用於各壓段汽鼓連續排放流量 (Drum Cont. Blowdown Flow)、減溫器噴水流量 (Desuperheater Spray Water Flow)、飼水加熱器再循環流量 (FWHTR Recirculation Flow) [1, 2]。

*   **ABB**
    *   **型號**：05ABC、A6231 系列（含 A6231/CN61IN、A6231/CN71IN、A6231/CP411A）、A6131 系列（如 A6131/CP41IF）[3-6]。
    *   **產地**：未提及。
    *   **用在哪**：水汽循環 (WSC) 與 HRSG 取樣系統 (Sampling System) 的流量監測。
        *   **05ABC**：用於各壓段汽鼓、分離器、蒸汽及輔助管線的「取樣冷卻器流量 (Sample Cooler Flow)」[3, 7, 8]。
        *   **A6231 / A6131 系列 (小流量計)**：用於各取樣點進入水質分析儀（如導電度、pH、鈉、矽土分析儀）的微小進水流量 (Analyser Flow) 監測，以及冷凝器區域的取樣流量 [3-5, 7]。

*   **NEW FLOW (NEW-FLOW)**
    *   **型號**：
        *   BF300 系列（如 BF300-GS-M1-A1-A-A-60-4F-0-L-S-0-N-N-2）[9, 10]。
        *   MF200 系列（如 MF200-T-GS-C1-A-A-60-2F-IP-L-S）[11]。
    *   **產地**：未提及（對話紀錄中雖提過為台灣，但規格文件本身未註明產地）。
    *   **用在哪**：化學加藥系統中，附帶開關的金屬管流量計。
        *   **BF300**：用於氨水 (Ammonia) 與聯氨 (Hydrazine) 飼水泵出口管線的流量指示與低流量警報 [9, 10, 12]。
        *   **MF200**：用於磷酸鹽 (Phosphate) 飼水泵出口至中低壓汽鼓管線的流量指示與低流量警報 [11]。

*   **Emerson / Rosemount**
    *   **型號**：8711 夾心式流量管 (如 8711ASA30FU1Q4Q5Q8P05) 搭配 8732E 磁力流量傳送器 (8732EMT1A1M4C1) [13, 14]。
    *   **產地**：未提及。
    *   **用在哪**：WSC/HRSG 取樣系統的「乾淨洩水管線 (Clean drain line)」與「化學洩水管線 (Chemical drain line)」流量量測 [13-16]。

*   **Micro Motion (Emerson 子品牌)**
    *   **型號**：4200系列傳送器 (如 4200112ABIAZZZAATG) 搭配科氏力質量感測器 [17-19]。
    *   **產地**：未提及。
    *   **用在哪**：SCR（選擇性觸媒還原）系統的「氨水供應流量 (Ammonia Supply Flow)」量測 [17, 19]。

*   **Rosemount / Dwyer**
    *   **型號**：Rosemount 3051SMV 傳送器 (3051SMV3M12G3R2E11A1AC2K7M5Q4) 搭配 Dwyer DS-400 感測器 [17, 19, 20]。
    *   **產地**：未提及。
    *   **用在哪**：SCR 系統的「熱氣體再循環流量 (Hot Gas Re-circulation Flow)」，用於量測兩台稀釋風機 (Dilution Fan A/B) 的出風流量 [17, 19]。

*   **ifm electronic (流量開關 Flow Switch)**
    *   **型號**：S15002、SA4100、SA5000 [3, 21, 22]。
    *   **產地**：德國（文件公司地址註明為德國 Essen，ifm electronic gmbh，但單一設備製造地未特別標明）[23]。
    *   **用在哪**：
        *   **S15002**：廣泛用於 HRSG 與 WSC 取樣系統中，各汽鼓、蒸汽管線及冷凝器區域的取樣管線流量開關 (Sample Line Flow Switch) [3, 4, 7]。
        *   **SA4100**：取樣系統的 Purge water header 流量開關 [21]。
        *   **SA5000**：廠用冷卻水 (Service Water) 入口流量開關 [21]。

*   **FINETEK**
    *   **型號**：SP210 / SPX10000-CACA507MBE-0050 等 (熱傳導式流量開關 Thermal Dispersion Flow Switch) [10, 24]。
    *   **產地**：未提及。
    *   **用在哪**：化學加藥系統（包含氨水與磷酸鹽加藥區）的緊急沖洗設備 (Safety-Shower with Eye-Wash)，用於監測飲用水入口流量 (Potable Water Inlet Flow) [10, 11, 24]。

*   **Sontay (流量開關 Flow Switch)**
    *   **型號**：FS-W [21]。
    *   **產地**：未提及。
    *   **用在哪**：取樣系統中，冰水主機 (Chiller) 管線的流量開關 (Flow Switch Alarm - No Flow) [21]。

## [01] 氣渦輪發電機

根據您提供的所有來源文件，以下是系統中所使用到的各式流量計（包含流量傳送器與流量指示器）的詳細資訊：

### **1. Micro Motion (Emerson) 科氏力質量流量計**
*   **1. 廠牌**：Micro Motion (為 Emerson 旗下品牌) [1]。
*   **2. 型號**：
    *   感測器 (Sensor)：CMFHC2M818N2BIEZZX 34270MCRTHTD1CV01PHSP [1]。
    *   傳送器 (Transmitter)：2700R12BBIEZSX 07244PH [1]。
*   **3. 產地**：未提及 [1]。
*   **4. 用在哪**：燃料氣系統（Fuel Gas System），作為燃料氣的入口與出口流量測量（Tag: 96FM-4, MG2-4） [2], [1]。

### **2. Swagelok 可變面積流量計**
*   **1. 廠牌**：Swagelok [3], [4]。
*   **2. 型號**：VAF-G2-2466-3-0-Y (G2 系列可變面積流量計) [3], [4], [5]。
*   **3. 產地**：未提及 [6]。
*   **4. 用在哪**：渦輪機機房通風管道（Turbine Compartment Ventilation Duct）的流量指示器，以及部分分析儀器應用 [3], [4], [5]。

### **3. McCrometer 晶圓錐型流量計 (Wafer Cone Flowmeter)**
*   **1. 廠牌**：McCrometer [7]。
*   **2. 型號**：VH02-A1SN3-M [7]。
*   **3. 產地**：未提及 [7]。
*   **4. 用在哪**：水洗系統（Water Wash Skid），作為水洗流量計（Tag: WW-FM-1） [7]。

### **4. Hedland 視覺流量計 (Visual Flow Meter)**
*   **1. 廠牌**：Hedland [8], [9]。
*   **2. 型號**：H883S-030 [8], [9]。
*   **3. 產地**：未提及 [8]。
*   **4. 用在哪**：水洗系統的洗滌劑槽排放流量指示（Detergent Tank Discharge Flow Indicator，Tag: FI-WW-1） [8], [9]。

### **5. Matheson 流量指示器 (Flow Indicator)**
*   **1. 廠牌**：Matheson [10]。
*   **2. 型號**：FMR0789-SA 及 MFMR-1213-SA [10]。
*   **3. 產地**：未提及 [10]。
*   **4. 用在哪**：發電機氫氣純度分析儀（HPMS H2 PURITY ANALYZER CELL）流量指示，以及 TE & CE 氫氣掃氣總流量指示（Tag: FI-2971, FI-2972, FI-2973） [10]。

### **6. Endress+Hauser (E+H) 氫氣流量積算儀/傳送器**
*   **1. 廠牌**：Endress & Hauser [11], [10]。
*   **2. 型號**：65F25-AM4AG181BABA（屬於 t-mass 65F 系列） [11], [10]。
*   **3. 產地**：未提及 [11]。
*   **4. 用在哪**：氫氣流量積算儀/傳送器（H2 FLOW TOTALIZER TRANSMITTER），用於發電機氫氣每日消耗量監測與計算；該型錄亦指出適用於小管徑氣體與混合氣體測量（Tag: FQIC-2950） [11], [10]。

### **7. Rosemount (Emerson) 3051CF / 8700M 系列流量計**
*   **1. 廠牌**：Rosemount (Emerson) [12], [13]。
*   **2. 型號**：包含 3051CFA (Annubar 平均皮托管)、3051CFC (Compact 調節孔板)、3051CFP (Integral Orifice 積分孔板流量計) [14], [15]。另有 8700M 系列電磁流量計平台 [12]。
*   **3. 產地**：未提及（但在此系列的韓國防爆認證文件中，有標註其製造廠可能包含美國與新加坡「Mfg Singapore / Mfg USA」） [16]。
*   **4. 用在哪**：用於測量各種氣體、液體與蒸汽的流量 [17]。在系統實際應用中，Rosemount 3051CD 差壓傳送器也被用於「IP 飼水流量孔口差壓測量」（IP FEED WATER FLOW ORIFICE DP TRANSMITTER，Tag: 96PH-W7A 等） [18]。

### **8. Endress+Hauser (E+H) Deltabar S 差壓/流量傳送器**
*   **1. 廠牌**：Endress+Hauser [19]。
*   **2. 型號**：Deltabar S PMD75, FMD77, FMD78 [19]。
*   **3. 產地**：未提及 [19]。
*   **4. 用在哪**：搭配節流孔板或畢托管進行流量測量（可提供體積流量、質量流量等測量），亦可作為液位與差壓測量 [19]。

### **9. FCI (Fluid Components International) 流量傳送器/流量開關**
*   **1. 廠牌**：FCI (Fluid Components International) [20], [21]。
*   **2. 型號**：02502110804（傳送器型號） / FS10-A（流量開關型號） [20], [21]。
*   **3. 產地**：未提及 [21]。
*   **4. 用在哪**：發電機端子箱流量傳送器（Gen Terminal Enclosure Flow Transmitter，Tag: 96HGT-1 ~ 96HGT-4） [21]。（註：在部分文件中，Honeywell XNX 氣體偵測器被一同並列在流量傳送器欄位中 [22]，但實際負責量測 1 至 8 ft³/h 流量的硬體為 FCI [21]）。

## [02] 汽輪機

根據所有來源文件，以下為您整理系統中涵蓋的所有流量計（包含流量傳送器、流量噴嘴、轉子流量計、視流器及流量開關）的詳細資訊：

### 1. 流量傳送器 (Flow Transmitters)
**廠牌：Emerson (Rosemount)**
*   **型號**：3051C 系列（如 3051CD3A... 等），以及整合式流量計系列 (3051CFA Annubar, 3051CFC Compact Orifice, 3051CFP Integral Orifice) [1-6]。
*   **產地**：未提及（但在其防爆認證文件中，有提及製造地包含美國與新加坡 [7]）。
*   **用在哪（系統/位置）**：廣泛應用於產生差壓以測量流量的系統中。
    *   **高壓旁路注水系統**：高壓旁路注水流量傳送器 (如 G11MAN11BF001 等) [6]。
    *   **主冷凝水與低壓飼水系統**：冷凝水泵後端、軸封蒸汽冷凝器後端、補充水管線等 (如 C10LCB20BF001 等) [2]。
    *   **中壓旁路注水系統**：中壓旁路注水流量傳送器 (如 G11MAN31BF001 等) [1]。
    *   **熱再熱蒸汽系統**：測量蒸汽流量 (如 G11LAF32BF001 等) [8]。
    *   **凝汽器真空泵 (CVP) 系統**：密封水入口流量 (C10MAJ20BF001 等) [9, 10]。
    *   **水箱抽真空泵 (WBVP) 系統**：密封水入口流量 (C10MAJ61BF011 等) [11, 12]。

### 2. 流量噴嘴與孔口板 (Flow Nozzles / Flow Elements)
**廠牌：WIKA** (部分文件中型號相近但廠牌未明列，依上下文推斷為同系列)
*   **型號**：FLC-FN (Flow Nozzle) [13, 14]。
*   **產地**：未提及。
*   **用在哪（系統/位置）**：做為測量管路流量的一次元件（Primary Element）。
    *   **輔助蒸汽系統**：供應至汽機軸封的蒸汽流量 (C10LBG21BF101) [13]。
    *   **主冷凝水與低壓飼水系統**：(C10LCB20BF101 等) [14]。
    *   **中低壓旁路注水系統**：(C10MAN61BF101, G11MAN31BF101 等) [15, 16]。
    *   **高壓/中壓飼水系統**：高壓與中壓飼水泵排放管路等 (C10LAB22BF101 等) [17]。

### 3. 轉子流量計 / 變面積流量計 (Rotameters / Variable Area Flowmeters)
**廠牌：Kometer (Korea Flow Meter Ind. Co., Ltd.)**
*   **型號**：GA-10 系列 (具體型號為 GA-101) [18, 19]。
*   **產地**：韓國 [19]。
*   **用在哪（系統/位置）**：
    *   **凝汽器真空泵 (CVP) 系統**：用於直接觀察與測量空氣與蒸汽混合物的排放流量 (C10MAJ20BF002, C10MAJ30BF002, C10MAJ40BF002) [18, 20, 21]。

### 4. 流量開關 (Flow Switches)
**廠牌：Finetek (桓達科技)**
*   **型號**：SP200 系列 (具體使用型號為 SP201，另有 SP202, SP210, SP220 等) [22-24]。
*   **產地**：台灣 [25]。
*   **用在哪（系統/位置）**：
    *   **汽機潤滑油傳輸泵系統**：做為流量監控與警報開關 (=S10MVQ20BF001 等) [24, 26]。
    *   *(註：型錄說明其亦廣泛適用於石化、水力發電廠、造船、HVAC、鋼鐵及食品製藥等一般液體冷卻管路流量控制 [27, 28])*。

### 5. 視流器 / 現場流量指示器 (Sight Flow Indicators / Flow Gauges)
這些設備用於現場直接肉眼觀察流體流動狀況，未提供電子訊號。
*   **廠牌：BH DESIGN**
    *   **型號**：BH DESIGN [29]。
    *   **產地**：未提及。
    *   **用在哪**：HP/IP 飼水泵與馬達的潤滑油排放管路 (C10LAC50BF010, C10LAC50BF011 等) [29-31]。
*   **廠牌：KLINGER**
    *   **型號**：KLINGER DESIGN [32]。
    *   **產地**：未提及。
    *   **用在哪**：HP/IP 飼水泵 Plan 23 冷卻水回流管路 (C10LAC50BF012, C10LAC50BF013) [30, 32]。
*   **廠牌：V AUTOMAT**
    *   **型號**：40S-SFI-F-A-1-F1-4 [33]。
    *   **產地**：未提及。
    *   **用在哪**：HP/IP 飼水系統相關管路 (C10LAC50BF017) [33]。

請問您是否需要針對特定廠牌的流量計（例如 Emerson 差壓傳送器的參數設定，或是 Kometer 轉子流量計的量程範圍）進一步提取詳細規格表？

## [02] 汽輪機2

根據您提供的來源文件，以下為您整理出系統中所有使用到的流量計（含流量傳送器、流量指示器、流量積算儀），並依據您的要求列出詳細資訊：

*   **1. 廠牌：Emerson (Rosemount)**
    *   **型號**：3051C 系列，具體包含 3051CD4A02B1AWR5DA0S5M5Q4Q8D4P1P9、3051CD3A02B1AWR5DA0S5M5Q4Q8D4P1、3051CD5A02B1AWR5DA0S5M5Q4Q8D4P1P9 等（為差壓型流量傳送器，Differential Pressure Transmitter - Flow Type）[1-4]。
    *   **產地**：未提及
    *   **用在哪**：高壓主蒸汽系統 (HP MAIN STEAM SYSTEM)、高/中壓飼水系統 (HP/IP FEEDWATER SYSTEM) 的飼水泵排放管線，以及進入冷卻空氣熱交換器 (CCA Heat Exchanger) 前的高壓飼水管線 [1-3]。

*   **2. 廠牌：Swagelok**
    *   **型號**：VAF-G2-2466-3-0-Y（流量指示器 Flow Indicator）[5]
    *   **產地**：未提及
    *   **用在哪**：發電機設備滑橇 (Generator On Skid) [5]。

*   **3. 廠牌：Honeywell Analytics**
    *   **型號**：XNX-AMSV-NNNNN（流量傳送器 Flow Transmitter）[5, 6]
    *   **產地**：未提及
    *   **用在哪**：發電機集電環室 (Generator Collector Compartment) [5, 6]。

*   **4. 廠牌：FCI (Fluid Components International)**
    *   **型號**：0259211080A（流量傳送器 Flow Transmitter）[6]
    *   **產地**：未提及
    *   **用在哪**：發電機出線端子室 (Generator Terminal Enclosure) [6]。

*   **5. 廠牌：Matheson**
    *   **型號**：未提及
    *   **產地**：未提及
    *   **用在哪**：應用於氫氣系統中的多個位置，包含 HPMS 氫氣純度分析儀 Cell #1 與 #2 的流量指示、發電機汽機端與集電環端 (TE & CE) 氫氣掃氣總流量指示，以及攜帶型氣體分析儀 (PGA) 樣品入口流量計 [7-9]。

*   **6. 廠牌：未提及（氫氣流量積算儀/傳送器）**
    *   **型號**：未提及（儀表標籤 Tag No. FQIC-2950）[7, 10, 11]
    *   **產地**：未提及
    *   **用在哪**：氫氣進氣管線 / 氫氣系統 (H2 Feed)，主要用於監測與計算每日的氫氣消耗總量 [7, 11]。

請問您是否需要針對上述某個特定系統（如飼水系統或氫氣系統）的流量控制設計進一步探討？

## 氨氮廢水傳送泵建築立面圖

根據提供的來源文件，以下是系統中有使用到的流量計相關資訊，已為您詳細條列整理：

**1. 氨水溶液質量流量計**
*   **廠牌**：MMI [1]。
*   **型號**：科氏力流量計 (Coriolis Flow Meter)，核心處理器 (Core Processor) 為 Model 700 或 800 系列 [1]。
*   **產地**：未提及。
*   **用在哪？（系統、設備或位置）**：安裝於氨水設備滑橇 (Ammonia Skid) 區域，為性能測試中的主要量測儀器，用於測量氨水溶液的質量流量 (Aqueous Ammonia Solution Mass flow) [2]。其對應的設備標籤為 G11HSD10BF101 與 G12HSD10BF101 [2]。

**2. 氨氣儲存與供應系統流量計 (P&ID 圖面標示)**
*   **廠牌**：未提及。
*   **型號**：未提及 (圖面僅標示為流量指示傳送器 FIT/FQIT/FI) [3], [4]。
*   **產地**：未提及。
*   **用在哪？（系統、設備或位置）**：用於氨氣儲存與供應系統 (Ammonia Storage and Supply System) 的管線上，對應的一、二、三號機設備標籤包含 =C10GKB10 BF301、=C20GKB10 BF301、=C30GKB10 BF301 以及 =C10GKB10 BF501、=C10GKB10 BF601 等 [3], [4]。

**3. 氨氮廢水處理系統流量計 (P&ID 圖面標示)**
*   **廠牌**：未提及。
*   **型號**：未提及 (圖面僅標示為流量元件/流量傳送器 FE/FQIT) [5], [6]。
*   **產地**：未提及。
*   **用在哪？（系統、設備或位置）**：用於氨氮廢水處理系統 (Ammonia Wastewater Treatment System) 的管線與槽體泵浦輸送監測，設備標籤包含 =C00GND54 BF301、=C00GND60 BF301 等 [7]。


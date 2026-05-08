# 各系統流量計型號與類型總覽

此文件列出在「系統說明書與機組控制群組」的所有筆記本中，查詢到的流量計型號與類型：

## GT系統說明書與技術規範

根據來源文件，筆記本中提到的「流量計」(Flow meter / Flow Transmitter) 廠牌、型號與類型如下：

*   **廠牌：Emerson Micro Motion (艾默生)** [1], [2]
    *   **類型：** 科氏力質量流量與密度計 (Coriolis Flow and Density Meters) [3], [2]
    *   **流量計/感測器型號 (Sensor Models)：** 
        *   **CMFS 系列：** CMFS007, CMFS010, CMFS015, CMFS025, CMFS040, CMFS050, CMFS075, CMFS100, CMFS150 [4], [5]
        *   **CMF 系列：** CMF010, CMF025, CMF050, CMF100, CMF200, CMF300, CMF350, CMF400 [5]
        *   **CMFHC 系列：** CMFHC2, CMFHC3, CMFHC4 [5]
    *   **流量傳送器型號 (Transmitters)：** 搭載 MVD 技術之傳送器 [6]
        *   **1000 系列：** 1500, 1700 [7]
        *   **2000 系列：** 2500, 2700 [7]
        *   **其他相容傳送器：** 5700, 4200, 2400S, 3500/3700, FMT [8]

*   **廠牌：未標明獨立廠牌，為 Columbia Fluid System Technologies 系統之替換零件** [9]
    *   **類型：** 流量計 (METER, FLOW) / 流量傳送器與開關 (Flow Transmitter/switch) [10], [11]
    *   **型號 (OEM 零件編號)：** VAF-G2-2466-3-0 [11]
    *   **應用系統：** 紅外線吸氣式氣體偵測系統 (Infra Red Aspirated Gas Detection System) [12], [9] 

*(註：部分 P&ID 圖例說明中雖有提及 Flow Transmitter 等泛用符號，但並未標示實際之廠牌與型號 [13], [14]。)*

## ST冷凝器與飼水系統說明書

**Confirming the Scope**

I'm now shifting gears after reviewing more details. I have identified actuators (HKC HP Series), a vacuum pump (NASH 2BE1), and motors (WEG W22M, Hyosung), and also a plate-type heat exchanger (KOSMG). I found some flow mentions but still no concrete brand or model numbers for flow meters or transmitters. I've re-examined "NEW-FLOW," which pertains to pressure and level switches, not flow meters. Also, document [246] has confirmed ABB is not the supplier. I've found multiple Rosemount transmitters, but no flow meters. I am now confirming my findings.




## HRSG系統說明書

**Pinpointing Specific Details**

I'm now focusing on specific details. I've searched for keywords, and I've found mentions of "flow meters" and "flow transmitters," including tag numbers and contexts such as "Sample flow to each instrument is regulated and monitored by flow meters" [108] and "Check overall flow rates on the sample flow meters (tag number G11QUL01BF671...)" [142]. Despite these mentions, no specific brands, models, or types have been explicitly detailed, so I am refining my output logic. I'm focusing on the prompt "If there is absolutely no flow meter information mentioned, just answer "無"."




## 興達電廠燃氣更新計畫：系統操作與安裝手冊

根據來源文件，筆記本中在多份試運轉計畫書與儀表清單中提到了大量的「流量傳送器 (Flow Transmitter)」與「流量指示器 (Flow Indicator)」的設備標籤（Tag No.），但有明確記載**廠牌、型號與類型**的流量計主要為以下幾款：

*   **廠牌：RMG**
    *   **型號：** GT400
    *   **類型：** 超音波流量計 (Ultrasonic Meter)
    *   **備註：** 應用於燃料氣系統 (Fuel Gas Metering)，設計防護等級為 IP66 及 IECex 防爆認證，設備標籤包含 C00EKU10/20/30BF001 [1]。

*   **廠牌：KOMETER (Korea Flow Meter Ind. Co., Ltd.)**
    *   **型號：** GA-101
    *   **類型：** 流量指示器 (Flow Indicator)
    *   **備註：** 用於空氣 (Air) 測量，量程為 50~500 Nm³/h，精確度 ±2.0% (F.S)。設備標籤包含 C10MAJ20BF002、C10MAJ30BF002、C10MAJ40BF002 [2-4]。

*   **廠牌：Rosemount / Emerson (於型錄中提及)**
    *   **型號：** 2051CF (以及型錄中另外提及的 3051S 系列)
    *   **類型：** 整合式流量計 (Integrated Flowmeters)
    *   **備註：** 包括阿牛巴流量計 (Annubar)、條件孔板 (Conditioning orifice)、緊湊型孔板 (compact orifice) 或一體式孔板流量計 (integral orifice flowmeter)。此資訊出現於壓力傳送器 (2051T) 的綜合產品型錄介紹中 [5-7]。

*(註：文件中如 HP/IP 飼水系統、主蒸汽系統、凝結水系統等試運轉計畫清單內，也列出了數十顆流量傳送器（例如 C10LAB22BF001、C10MAJ61BF011 等），但僅列出設備標籤與測試項目，未提供具體的廠牌與型號 [8-10] )。*

## AI篩選全黑啟動_格蘭氣封

經仔細審視所有來源文件，文件中確實有提及「流量傳送器」與「流量計」的相關資訊與設備標籤（Tag Number），但**完全沒有提及任何流量計的「廠牌」與「型號」**。

以下為文件中所提供的流量計與相關流量量測元件之類型與標籤資訊：

*   **設備類型：流量傳送器 (Flow Transmitter) / 蒸汽流量計 (Steam Flow meter)**
    *   **廠牌**：文件中未提及
    *   **型號**：文件中未提及
    *   **用途**：用於輔助蒸汽質量流量與減溫水流量等量測 [1, 2]
    *   **相關設備標籤 (RDS-PP Number)**：
        *   C10LAF31BF001 [3, 4]
        *   C10LAF31BF002 [3, 4]
        *   C10LBG10BF001 [4, 5]
        *   C10LBG21BF001 [4, 6]
        *   C10LBG21BF002 [4, 6]
        *   C10LBG31BF001 [6]
        *   C10LBG31BF002 [6]

*   **設備類型：孔口板 (Orifice)** （通常作為流量量測的一次元件）
    *   **廠牌**：文件中未提及
    *   **型號**：文件中未提及
    *   **相關設備標籤 (RDS-PP Number)**：
        *   C00LBG10RN401、C00LBG10RN411、C00LBG10RN421 [7]
        *   C00LBG20RN401、C00LBG20RN411、C00LBG20RN421、C00LBG20RN431 [7]
        *   C00LBG30RN401、C00LBG30RN411 [7]
        *   C00LBG40RN401、C00LBG40RN411、C00LBG40RN421 [7]
        *   C10LBG10RN411 [4]
        *   C10LBG21RN401、C10LBG21RN411、C10LBG21RN421 [4]

## GT 專屬儀控系統說明書與技術規範

**Confirming Final Results**

I've just concluded another round of document analysis. The "XC71A-00000-001-ab.pdf" file, a control logic description document, caught my attention. While it detailed various instruments like level and pressure transmitters, temperature sensors, and analyzers, it *lacked* any explicit mention of flow meters or flow transmitters, specifically their brands, models, or types. Although I found references like "LP FLOW RATE Low" in an alarm example and "Flow Rate 1" in a software block, no hardware flow meter details are present. The answer is still, conclusively, "無".




## ST汽輪機本體與蒸汽旁通說明

**Refining the Criteria**

I'm now clarifying the nuances of "no information". While the documents include flow meter references, tag numbers, and "flow meter" itself, they lack *specific* brand, model, or type details. I've re-assessed based on the literal phrasing "如果完全沒有提到任何流量計資訊，請單純回答「無」。" It seems these documents are not "completely without" the information, so I may need to add additional context to my reply. I'm focusing on the interpretation of "no information."




## GT概念學習資料

根據來源文件，筆記本中提到的「流量計」（Flow meter / Flow Transmitter）廠牌、型號與類型整理如下：

*   **Swagelok**
    *   **類型**：變面積式流量計 (Variable Area Flowmeter) [1, 2]。
    *   **型號**：具體提及型號包含 `VAF-G2-2466-3-0-Y` [1, 3]；另外文件中也涵蓋了完整的 G 系列玻璃管型 (G1, G2, G3, G4, GM, GP) 與 M 系列金屬管型 (M1, M2, M4, M4H) [2, 4, 5]。
*   **Micro Motion (Emerson 旗下)**
    *   **類型**：科氏力質量流量計 / 傳送器 (Coriolis Mass Flowmeter / Transmitter) [6-8]。
    *   **型號**：傳送器型號如 `2700R12BBIEZSX_07244PH` [7, 9]，並提及 1000 與 2000 系列傳送器（包含 1500, 1700, 2500, 2700 等模型）[8, 10]；感測器型號如 `CMFHC2M818N2BIEZZX_34270MCRTHTD1CV01PHSP` [6]。
*   **Emerson / Rosemount**
    *   **類型**：差壓式流量傳送器 (Differential Pressure Flow Transmitter) 及整合式孔板/阿牛巴流量計等 [11-14]。
    *   **型號**：
        *   水洗泵排放流量傳送器型號：`3051CD2A02A1JH2K8M4Z1` [12]。
        *   2051CF 系列流量計：包含 `2051CFA` (Annubar)、`2051CFC` (Compact Conditioning)、`2051CFP` (Integral Orifice) [13, 15, 16]。
        *   3051CF 系列流量計：包含 `3051CFA` (Annubar)、`3051CFC` (Compact Conditioning)、`3051CFP` (Integral Orifice) [14, 17, 18]。
*   **McCrometer**
    *   **類型**：晶圓錐形流量計 (Wafer Cone Flowmeter) [11]。
    *   **型號**：`VH02-A1SN3-M` [11]。
*   **Hedland**
    *   **類型**：視覺流量計 (Visual Flow Meter) / 水基流體流量計 (Flow Meters For Water-based Fluids) [19-21]。
    *   **型號**：具體型號如 `H883S-030` [19, 20]，以及其他 3500/6000 PSI 系列（文件範例提及如 `H 713 A-030`、`H TK 883`、`H RT 813` 等）[22-24]。
*   **Honeywell**
    *   **類型**：流量傳送器 (Flow Transmitter)（註：文件中將此設備用於渦輪機艙通風管道的流量傳送）[25, 26]。
    *   **型號**：`XNX/Optima` [25, 26]。
*   **Endress+Hauser**
    *   **類型**：熱質式質量流量計 (Thermal Mass Flowmeter，專門用於工業氣體與壓縮空氣) [27, 28]。
    *   **型號**：`t-mass 65F` [27, 28]。

## GE燃氣發電系統自動程序控制說明文件

**Clarifying Data Absence**

I'm now completely certain. The instructions explicitly direct me to respond with "無" if no brand, model, or type details are present for the flow meters. Even though the document *does* mention a "fuel gas flowmeter skid," the absence of requested specific information means I must comply with the "無" output directive, and I will report just "無."




## Block1系統說明書

根據來源文件中的詳細設備清單與系統描述，以下為文件中所提及的「流量計」(Flow meter) 與「流量傳送器」(Flow Transmitter) 的廠牌、型號及類型等資訊，已為您整理為條列式說明：

### 📌 已明確標示廠牌與型號的流量計

**1. 燃料氣計量用流量計 (Fuel Gas Ultrasonic Meter)**
*   **它是什麼 (What)**：用於精確測量進入電廠之天然氣流量的儀器 [1]。
*   **類型 (Type)**：超音波流量計 (Ultrasonic Meter) [1]。
*   **廠牌 (Brand)**：RMG [1]。
*   **型號 (Model)**：GT400 [1]。
*   **適用情況/位置 (When/Where)**：安裝於燃料氣計量與分析設備區 (Fuel Gas Metering and Analyzing Equipment)，用於整個電廠天然氣消耗量的計費與總量計算 [1]。

**2. 煙氣連續排放監測流量計 (CEMS Gas Flow Rate Measuring Device)**
*   **它是什麼 (What)**：用於量測煙囪排放廢氣流速的測量設備 [2]。
*   **類型 (Type)**：超音波傳輸時間差流量計 (Ultrasonic transit time difference measurement) [2]。
*   **廠牌 (Brand)**：SICK [2]。
*   **型號 (Model)**：FLOWSIC100 [2]。
*   **適用情況/位置 (When/Where)**：成對安裝於煙囪 (Chimney / Duct) 的兩側，屬於連續排放監測系統 (CEMS) 的一部分，用於監測排放氣體流速，並協助將原始排放濃度數據校正至標準狀態 [2]。

**3. 氨氣供應流量傳送器 (Ammonia Supply Flow Transmitter)**
*   **它是什麼 (What)**：用於量測供應至選擇性催化還原 (SCR) 系統的氨氣流量 [3]。
*   **類型 (Type)**：流量計 / 流量傳送器 (Flow Meter / Flow Transmitter) [3]。
*   **廠牌 (Brand)**：Micro Motion [3]。
*   **型號 (Model)**：F025S113CZAIEZZZZUA / 4200I12ABIAZZZAATG [3]。
*   **適用情況/位置 (When/Where)**：安裝於 SCR 系統的氨氣供應管線，傳送訊號至 DCDAS 控制系統以監控並精確控制氨氣注入量 [3]。

**4. 熱氣體再循環流量傳送器 (Hot Gas Re-circulation Flow Transmitter)**
*   **它是什麼 (What)**：用於量測 SCR 系統中熱氣體再循環風扇出口流量的儀器 [3]。
*   **類型 (Type)**：皮托管流量計 (Pitot Tube Flowmeter) [3]。
*   **廠牌 (Brand)**：Rosemount / Dwyer [3]。
*   **型號 (Model)**：3051SMV3M12G3R2E11A1AC2K7M5Q4 / DS-400 [3]。
*   **適用情況/位置 (When/Where)**：用於 SCR 系統，共有兩組（配合 Fan A 與 Fan B）來持續監控熱氣體再循環的流量狀態 [3]。

**5. 安全淋浴與洗眼器流量傳送器 (Safety Shower & Eyewash Flow Transmitter)**
*   **它是什麼 (What)**：監測緊急安全淋浴與洗眼設備水流狀態的傳送器 [3]。
*   **類型 (Type)**：流量傳送器 (Flow Transmitter) [3]。
*   **廠牌 (Brand)**：Rosemount [3]。
*   **型號 (Model)**：8732EMT2A1K7M4 / 8705TSA010C1M0K7B3 [3]。
*   **適用情況/位置 (When/Where)**：安裝於氨氣處理區等具危險性區域的安全洗眼/淋浴設備系統，當設備被啟動而產生水流時，可即時傳送高流量訊號至控制系統觸發警報 [3]。

---

### 📌 僅提及類型與功能，但未指明廠牌或型號的流量計

除了上述清單外，文件中還有提及以下幾種類型的流量計/傳送器（未標註具體廠牌及型號）：

*   **電磁流量傳送器 (Magnetic Flow Transmitter)**：
    *   **它是什麼 / 適用情況**：安裝於海水電解系統 (Seawater Electrolysis System) 的海水增壓泵 (Seawater Booster Pump) 出口端，用以監測海水供應流量 [4]。
*   **科氏力流量計 (Coriolis Flow Meter) / 孔板流量計 (Orifice Flow Meter)**：
    *   **它是什麼 / 適用情況**：在氣渦輪機的燃料氣控制系統 (Gas Fuel Control System) 中，可選用這兩種流量計（通常搭配 96FM-4 質量流量傳送器），負責測量送入氣渦輪機的天然氣質量流量。它們會在機組啟動 (Start-up flow) 或正常運轉 (Normal flow) 時提供不同量程的精確讀數供控制系統監控 [5]。

## 機組控制系統DCS試運轉手冊

以下是來源文件中所提及的所有「流量計」（Flow meter）、流量傳送器（Flow Transmitter）或相關流量指示/開關的廠牌、型號與類型：

*   **Emerson (Micro Motion)**
    *   **類型**：科里奧利流量計（Coriolis Flow Meter）[1-3]。
    *   **型號**：ELITE 系列流量計與密度計（包含 1700 與 2700 型號的傳送器）[3, 4]。
*   **Swagelok**
    *   **類型**：變面積流量計（Variable Area Flow Meter）/ 視覺流量計（Visual Flow Gauge）/ 流量指示器[5, 6]。
    *   **型號**：VAF-G2-2466-3-0 [5, 7, 8]、VAF-G2-2466-3-0-Y（G2 / G3 系列）[6]。
*   **Dwyer**
    *   **類型**：視覺流量計（Visual Flow Gauge）/ 流量指示器[5, 7]。
    *   **型號**：VA25437 [5, 7]。
*   **Matheson**
    *   **類型**：流量指示器（Flow Indicator）[7]。
    *   **型號**：FM-1000 [7]。
*   **Fluid Components International (FCI)**
    *   **類型**：流量開關（Flow Switch）/ 流量監控器[9, 10]。
    *   **型號**：FS10-A（具體料號包含 FCI-02592110B0A、FCI-050-01173）[9, 10]。

此外，文件中還有在 I/O 設定屬性表內提及一種泛用的流量計類型，但並未標示具體廠牌與型號：
*   **無特定廠牌型號**
    *   **類型**：電磁流量計（Electromagnetic Flow meter）[11]。

您是否需要我進一步為您整理這些流量計具體被應用在哪些系統（例如：危險氣體檢測系統、燃料氣體系統）中？

## FWP中高壓飼水泵

根據來源文件，這份筆記本中提到的「流量計」與相關視流指示器（Flow Gauge / Sight Flow Indicator / Flowmeter）的廠牌、型號與類型如下：

*   **廠牌：BH DESIGN**
    *   **型號**：BH DESIGN
    *   **類型**：視流指示器 / 流量計 (Sight Flow Indicator / Flow Gauge) [1-4]。
*   **廠牌：KLINGER**
    *   **型號**：KLINGER DESIGN
    *   **類型**：視流指示器 / 流量計 (Sight Flow Indicator / Flow Gauge) [5, 6]。
*   **廠牌：V AUTOMAT**
    *   **型號**：40S-SFI-F-A-1-F1-4
    *   **類型**：視流玻璃 / 視流指示器 (Sight Flow Glass / Sight Flow Indicator) [7, 8]。
*   **廠牌：Emerson / Rosemount**（記載於附錄的 Rosemount 3051 系列變送器手冊中）
    *   **型號**：
        *   Rosemount 3051CF 系列（包含 3051CFA, 3051CFC, 3051CFP）[9-11]。
        *   Rosemount 2051CFA, 2051CFC, 2051CFP [12, 13]。
    *   **類型**：流量計 (Flowmeter)，具體包含阿牛巴流量計 (Annubar Flowmeter)、緊湊型孔板流量計 (Compact Orifice Flowmeter) 及一體式孔板流量計 (Integral Orifice Flowmeter) [9, 12, 13]。

## CEP冷凝水泵

**Confirming No Relevant Instruments**

I've completed a thorough review of the provided instrument lists, specifically looking at the documents related to the oil level indicator, pressure gauges, restriction orifices, winding temperature detectors, bearing temperature detectors, and temperature indicators. I can definitively state that no flow meters or transmitters with specific brand, model, or type details are present in any of the reviewed sources. My conclusion from the previous review remains the same. The prompt's condition is fully met.





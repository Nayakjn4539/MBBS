---
status: pending
tags: []
subject: Psychiatry
topic: Substance Use
up: 182
---

# Alcohol Biomarkers

# Alcohol Biomarkers in Psychiatry: CDT, GGT, and MCV

When evaluating patients for Alcohol Use Disorder (AUD), relying solely on patient history can be unreliable due to denial, minimization, or lack of insight. Objective laboratory tests, specifically **state markers of heavy drinking**, are crucial diagnostic aids. These biomarkers reflect physiological alterations that occur after persistent heavy alcohol consumption (typically ≥4-8 drinks a day over several weeks). 

The three highest-yield blood biomarkers for psychiatric and medical evaluation are **Carbohydrate-Deficient Transferrin (CDT)**, **Gamma-Glutamyl Transferase (GGT)**, and **Mean Corpuscular Volume (MCV)**.

***

## Detailed Biomarker Profiles

### 1. Carbohydrate-Deficient Transferrin (CDT)
CDT is the deglycosylated form of the protein transferrin. It is currently one of the most reliable and specific biomarkers for heavy alcohol consumption. 
*   **Mechanism:** Chronic heavy drinking disrupts the normal glycosylation of transferrin in the liver, leading to a carbohydrate-deficient state. 
*   **Diagnostic Threshold:** Levels **>3.0%** (or >20 units) are highly indicative of regular heavy drinking, typically identifying individuals who consume 8 or more drinks daily. 
*   **Sensitivity & Specificity:** It boasts a sensitivity of 60-70% and an excellent specificity of 80-90%. 
*   **Kinetics & Monitoring:** CDT has a biological half-life of approximately **16 days**. Because it normalizes within days to weeks of stopping drinking, it is an exceptionally useful tool for **monitoring abstinence** and detecting recent relapses.

### 2. Gamma-Glutamyl Transferase (GGT)
GGT is an amino-acid transporting enzyme found in the liver that is temporarily induced by repetitive, heavy alcohol intake. 
*   **Diagnostic Threshold:** Levels **>35.0 U/L** or **~40 IU/L** are considered elevated. 
*   **Sensitivity:** It is highly sensitive, elevating in approximately **80%** of alcohol-dependent individuals. 
*   **Kinetics & Monitoring:** GGT responds very rapidly to changes in alcohol consumption. It can return to normal values rapidly (sometimes within 48 hours to 2-4 weeks of abstinence). 
*   **Clinical Pearl for Relapse:** Because of its rapid response time, an increase in GGT of **more than 50%** in a previously abstinent individual is a strong indicator of a resumption of heavy drinking. 

### 3. Mean Corpuscular Volume (MCV)
MCV measures the average volume (size) of red blood cells (RBCs).
*   **Mechanism:** Alcohol exerts a direct toxic effect on erythropoiesis in the bone marrow, leading to the production of abnormally large red blood cells (macrocytosis). Macrocytosis is observed in most patients who consume four or more drinks per day. 
*   **Diagnostic Threshold:** Values **>91 μm³** or **>92 fl** (normal is 80-90 fl) indicate elevation. 
*   **Sensitivity:** It is elevated in roughly **50% to 60%** of alcohol-dependent patients. 
*   **Kinetics & Monitoring:** Unlike CDT and GGT, MCV is a **poor method for monitoring abstinence**. Red blood cells have a lifespan of approximately **120 days**, meaning MCV takes several weeks to months to return to normal values after a patient stops drinking. 

***

## Fun & Easy Mnemonic for Exam Recall

To remember the clinical utility and timing of these three markers, remember the phrase: **C**atching **G**reat **M**arkers

1.  **C**DT = **C**urrently **D**rinking **T**oo much? *(Highly Specific; 16-day half-life makes it great for tracking recent habits).*
2.  **G**GT = **G**uides **G**reat **T**racking *(Fastest to normalize; >50% spike = immediate relapse indicator).*
3.  **M**CV = **M**acrocytes **C**an't **V**anish *(Takes 120 days to clear; proves chronic historical use, but useless for acute monitoring).*

***

## Synergistic Testing & Additional Clinical Pearls

No single biomarker is perfect, but combining them dramatically increases diagnostic accuracy:
*   **The Best Duo for Screening & Monitoring:** The combination of **CDT and GGT** yields the highest levels of sensitivity and specificity for identifying heavy drinking and actively monitoring abstinence.
*   **The Classic Diagnostic Duo:** **GGT and MCV** used together can successfully identify 3 out of 4 problem drinkers in the community. 
*   **AST:ALT Ratio:** When evaluating liver function tests (LFTs) in alcoholic liver disease, Aspartate Aminotransferase (AST) is typically more elevated than Alanine Aminotransferase (ALT), classically presenting in a ratio of **2:1 or greater**. 

***

## Comparison Table

| Biomarker | Full Name & Mechanism | Threshold & Sensitivity | Clinical Utility & Kinetics |
| --- | --- | --- | --- |
| **CDT** | **Carbohydrate-Deficient Transferrin** <br> • *Missing carbohydrate side chains due to alcohol-induced glycosylation disruption.* | • **Threshold:** >3.0% <br> • **Sensitivity:** 60-70% <br> • **Specificity:** 80-90% | • **Half-life:** ~16 days <br> • **Best for:** Identifying heavy daily drinking (8+ drinks/day) and highly specific monitoring of abstinence. |
| **GGT** | **Gamma-Glutamyl Transferase** <br> • *Hepatic enzyme induced by heavy alcohol processing.* | • **Threshold:** >35.0 U/L <br> • **Sensitivity:** ~80% | • **Half-life:** Very short. Returns to normal in days to weeks. <br> • **Best for:** Rapid relapse detection. A >50% rise during abstinence signifies relapse. |
| **MCV** | **Mean Corpuscular Volume** <br> • *Direct toxic effect of alcohol on erythropoiesis leads to macrocytosis.* | • **Threshold:** >91 μm³ or >92 fl <br> • **Sensitivity:** 50-60% | • **Half-life:** ~120 days (Lifespan of a Red Blood Cell) <br> • **Best for:** Proving a chronic history of heavy drinking. *Poor* for short-term abstinence monitoring. |

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---

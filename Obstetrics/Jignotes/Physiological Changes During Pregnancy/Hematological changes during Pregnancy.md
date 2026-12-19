---
status: pending
tags: []
subject: Obstetrics
topic: Physiological Changes During Pregnancy
up: 36
Date: 2026-09-29
Time: 14:50
video link:
---

### Hematological Changes During Pregnancy

During pregnancy, profound anatomical, physiological, and biochemical adaptations occur in the maternal body to accommodate the growing [[Human Chorionic Gonadotropin|fetus]] and placenta. The hematological system undergoes significant alterations to ensure adequate oxygen delivery, provide reserve for peripartum blood loss, and facilitate optimal fetal growth.

#### Blood Volume and Hemodynamics
The most striking hematological change is pregnancy-induced hypervolemia. The overall maternal blood volume increases by 30–40% (approximately 1500 to 2000 mL), reaching its peak at around 32 to 34 weeks of gestation. 

*   **Plasma volume**: Increases disproportionately by 40–50% (approximately 1250 mL).
*   **Red Cell volume**: Increases by 20–30% (approximately 350 mL). 

> [!warning] Diagram Alert
> Flowchart demonstrating the disproportionate rise in plasma volume versus red cell mass leading to physiological hemodilution of pregnancy

This disproportionate rise between the plasma volume and the red blood cell mass produces a state of hemodilution. 

| Parameters | Nonpregnant State | Pregnancy near term | Total Increment / Change |
| :--- | :--- | :--- | :--- |
| **Blood volume** | 4000 mL | 5500 mL | 1500 mL (+ 30–40%) |
| **Plasma volume** | 2500 mL | 3750 mL | 1250 mL (+ 40–50%) |
| **Red Cell volume** | 1400 mL | 1750 mL | 350 mL (+ 20–30%) |
| **Total Hemoglobin mass** | 475 g | 560 g | 85 g (+ 18–20%) |
| **[[Dengue Syndrome\|Hematocrit]]** | 38% | 32% | Diminished |

#### Red Blood Cells and Hemoglobin
Even though the total hemoglobin mass increases by 18–20%, the extensive hemodilution leads to an apparent fall in hemoglobin concentration.
*   At term, the hemoglobin concentration falls by about 2 g/dL from the nonpregnant value.
*   The hematocrit level simultaneously falls from approximately 38% to 32%.
*   There is a reduction in the relative number of circulating red blood cells by 15–20%.
*   The [[Red Cells|reticulocyte count]] is mildly increased to compensate for the higher turnover and [[erythropoiesis]].
*   This predictable drop in hemoglobin concentration is widely referred to as the physiological anemia of pregnancy. 

#### White Blood Cells and Inflammatory Markers
Pregnancy is characterized by a systemic activation of the immune system and an increase in various inflammatory markers.
*   **[[Leukocytosis]]**: The total leukocyte count increases significantly, ranging from 15,000 to 25,000/cu mm. 
*   This increase is predominantly due to a rise in [[Leukocyte Classification#Neutrophils|neutrophils]].
*   There is generally no change in the count of [[Neutrophil Structure and Function|eosinophils]].
*   Markers of inflammation such as [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP) and the ESR (ESR) are notably elevated during a normal pregnancy.

#### Coagulation System and Platelets
Normal pregnancy is a hypercoagulable state, serving as a physiological safeguard to prevent excessive [[postpartum hemorrhage]] during delivery.

*   **Increased Parameters**: There is an increase in total plasma protein mass, [[Fibrinogen]] (Factor I), and most [[clotting factors]] (excluding Factor XI and Factor XIII).
*   **Decreased Parameters**: Fibrinolytic activity, Prothrombin time (PT), Activated partial thromboplastin time (APTT), bleeding time, clotting time, and [[Protein S]] levels are all decreased.
*   **Platelet count**: The platelet count generally decreases as pregnancy progresses due to increased platelet consumption and hemodilution. 

**Benign gestational thrombocytopenia**:
*   This condition accounts for 80-90% of all cases of [[Drug Induced Thrombocytopenia|thrombocytopenia]] during pregnancy.
*   The platelet count drops but rarely falls below 70,000/mm³.
*   The condition is completely benign, asymptomatic, and poses no risk of bleeding to the mother or infant.

*Mnemonic to remember Coagulation Changes:* **"Fibers Rise, Times Drop"**
(Fibrinogen and Factors Rise; PT, APTT, and Bleeding/Clotting Times Drop).

#### Plasma Protein Changes
While the total amount of [[plasma proteins]] synthesized by the liver increases, the relative concentration drops due to plasma volume expansion.

| Parameters | Nonpregnant State | Pregnancy near term | Change |
| :--- | :--- | :--- | :--- |
| **Total protein** | 180 g | 230 g | Increased total mass |
| **Plasma protein concentration** | 7 g/100 mL | 6 g/100 mL | Decreased |
| **[[Albumin]]** | 4.3 g/100 mL | 3 g/100 mL | Decreased (~30%) |
| **Globulin** | 2.7 g/100 mL | 3 g/100 mL | Slight increase |
| **Albumin to Globulin ratio** | 1.7 : 1 | 1 : 1 | Decreased |

The slight increase in globulin levels is primarily attributed to a rise in transport proteins, notably [[thyroxine-binding globulin]] (TBG) and sex hormone-binding globulin (SHBG).

#### Iron Demand and Metabolism
The profound expansion of red blood cell mass alongside the demands of the developing fetus and placenta drastically increases the need for [[iron]]. Even an adequate diet cannot provide the extra demand for iron absorption, necessitating routine iron supplementation to prevent pathological [[iron deficiency anemia]].

---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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

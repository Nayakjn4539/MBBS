---
status: pending
tags: []
subject: Physiology
topic: Hemoglobin And Blood Indices
up: 435
---

# Blood Indices

## Overview of Blood Indices

Blood indices (or red blood cell indices) are calculated values derived from the total [[hemoglobin]] (Hb), packed cell volume (PCV or hematocrit), and total [[Red Cell Count#Red Blood Cell Count|red blood cell count]] (RBC count). They provide critical information about the size, weight, and hemoglobin concentration of an average red blood cell. Determination of these indices is of considerable clinical importance, particularly for the morphological classification and diagnosis of various forms of [[Definition and Classification of Anemia|anemia]].

> [!warning] Diagram Alert
> Flowchart summarizing the calculation of blood indices (MCV, MCH, MCHC) from fundamental complete blood count parameters (Hb, PCV, RBC count)

---

## Primary Blood Indices

### 1. Mean Corpuscular Volume (MCV)
The Mean Corpuscular Volume defines the average volume or size of a single red blood cell. 
*   **Formula:** MCV (fL) = (PCV or Hematocrit in % × 10) / RBC count (in millions/µL).
*   **Normal Value:** Approximately 87 fL (femtoliters).
*   **Clinical Significance:** Indicates the size of the erythrocyte.
    *   **Normocytic:** Normal size.
    *   **Microcytic:** MCV < 80 fL (e.g., seen in iron-deficiency anemia).
    *   **Macrocytic:** MCV > 95 fL (e.g., seen in [[megaloblastic anemia]]).

### 2. Mean Corpuscular Hemoglobin (MCH)
The Mean Corpuscular Hemoglobin defines the average weight or absolute amount of hemoglobin present in a single red blood cell.
*   **Formula:** MCH (pg) = (Hb in g/dL × 10) / RBC count (in millions/µL).
*   **Normal Value:** Approximately 29 pg (picograms).
*   **Clinical Significance:** Indicates the physical mass of hemoglobin per cell, which typically decreases in microcytic disorders and increases in macrocytic disorders.

### 3. Mean Corpuscular Hemoglobin Concentration (MCHC)
The Mean Corpuscular Hemoglobin Concentration defines the average concentration or percentage of hemoglobin in a given volume of packed red blood cells. It is a reliable indicator of the color of the RBC.
*   **Formula:** MCHC (%) = (Hb in g/dL / PCV or Hematocrit in %) × 100.
*   **Normal Value:** Approximately 33.3% to 34% (or 34 g/dL).
*   **Example Calculation:** If a patient's Hb is 15 g/dL and PCV is 45%, the MCHC = (15 / 45) × 100 = 33.3%.
*   **Clinical Significance:** Represents the degree of cellular hemoglobin saturation (pallor vs. normal color).
    *   **Normochromic:** Normal concentration and color.
    *   **Hypochromic:** MCHC < 25 g/dL (central pallor is increased, typical of iron-deficiency anemia).

---

## Additional Blood Indices

Besides the primary indices, other quantitative measurements of red cell morphology include:
*   **Mean Corpuscular Diameter (MCD):** The average diameter of 500 cells measured in a peripheral blood smear. The normal value is approximately 7.5 µm.
*   **Red Cell Distribution Width (RCDW):** A measure of the variation in red blood cell volume (anisocytosis).

---

## Application of Blood Indices in the Classification of Anemia

Blood indices are the cornerstone of the morphological classification of anemia. Based on these values, anemias are broadly classified as follows:

| Classification | MCV | MCH | MCHC | Common Examples |
| :--- | :--- | :--- | :--- | :--- |
| **[[Normochromic Normocytic Anemia]]** | Normal | Normal | Normal | Blood loss anemia, [[Aplastic anemia]], [[Auto-immune hemolytic anemia\|Hemolytic anemia]] |
| **Microcytic Hypochromic Anemia** | Decreased | Decreased | Decreased | Iron-deficiency anemia, [[Thalassemia]] |
| **[[Macrocytic Normochromic Anemia]]** | Increased | Increased | Normal | Megaloblastic anemia (e.g., Vitamin B12 or folate deficiency) |

> **💡 Mnemonic for Remembering the Primary Indices:**
> Remember **"Very Heavy Colors"** to match the index to its meaning!
> *   **V**olume = MC**V** (Size of the cell)
> *   **H**eavy = MC**H** (Weight of Hemoglobin)
> *   **C**olors = MCH**C** (Concentration / Color)

---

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

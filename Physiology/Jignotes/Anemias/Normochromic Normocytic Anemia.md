---
status: pending
tags: []
subject: Physiology
topic: Anemias
up: 438
---

# Normochromic Normocytic Anemia

Normochromic Normocytic Anemia is a category of [[Definition and Classification of Anemia|anemia]] characterized by an overall decrease in the number of [[Red Cells\|erythrocytes]], even though the individual red blood cells produced are of normal size and contain a normal amount of [[hemoglobin]].

> [!warning] Diagram Alert
> peripheral blood smear comparing normal blood cellularity with the reduced cellularity but normal cell morphology seen in normochromic normocytic anemia

#### Key Diagnostic Indices
In this classification of anemia, the standard red blood cell indices remain unaltered:
*   **Mean Corpuscular Volume (MCV):** Within the normal range.
*   **Mean Corpuscular Hemoglobin (MCH):** Within the normal range.
*   **Mean Corpuscular Hemoglobin Concentration (MCHC):** Within the normal range.
*   **Peripheral Blood Film:** The physical size and the hemoglobin concentration (color/pallor) of the red blood cells appear completely normal under microscopic examination.

#### Etiology and Primary Causes
Because the cells being produced are normal in their structure, the underlying pathology typically involves either a sudden loss of cells, accelerated destruction, or an inability of the bone marrow to produce an adequate volume of cells. 

| Cause Category | Specific Condition | Pathophysiological Mechanism |
| :--- | :--- | :--- |
| **Blood Loss** | Acute blood loss anemia | Substantial bleeding reduces total blood volume; subsequent hemodilution lowers total hemoglobin levels. |
| **Destruction** | [[Auto-immune hemolytic anemia\|Hemolytic anemia]] | Increased rate of red cell destruction outpaces the body's ability to replace them. |
| **Production Failure** | [[Aplastic anemia]] | Bone marrow failure leads to a near absence of hematopoietic precursor cells, halting adequate cell production. |
| **Systemic Disease** | [[Chronic renal failure]] | Kidneys fail to produce sufficient [[erythropoietin]], significantly impairing red cell production. |

#### Detailed Breakdown of Causes

1. **Acute Blood Loss**
   * Following a sudden and substantial hemorrhage, the total blood volume drops immediately, but the hemoglobin concentration in the residual blood initially remains normal. 
   * As compensatory mechanisms activate to restore volume, fluid shifts into the vascular space causing hemodilution, which then actively decreases the overall hemoglobin content without altering the size or shape of the existing cells.

2. **Hemolytic Anemia**
   * This results from a pathological increase in the rate of red cell destruction before the end of the typical 120-day erythrocyte lifespan. 
   * While the bone marrow usually ramps up production to compensate, the newly formed cells and the surviving cells maintain a normal size and color profile.

3. **Aplastic Anemia**
   * A severe form of anemia caused by impaired red cell production due to bone marrow failure. 
   * A marrow examination will typically show a near total absence of hematopoietic precursor cells, though the few erythrocytes that do make it into circulation are morphologically normal.

4. **Chronic Renal Failure**
   * The kidneys are the primary source of erythropoietin, the hormone required to stimulate [[erythropoiesis]]. 
   * In chronic failure, the lack of this hormone leads to a severe drop in the quantity of red blood cells produced, directly causing normochromic normocytic anemia.

#### Mnemonic for Causes
To easily remember the major conditions that cause Normochromic Normocytic Anemia, remember the acronym **HABA**:
*   **H** - **Hemolytic anemia**
*   **A** - **Acute blood loss**
*   **B** - **Bone marrow failure** (e.g., Aplastic anemia)
*   **A** - **Anemia** of **chronic renal failure**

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

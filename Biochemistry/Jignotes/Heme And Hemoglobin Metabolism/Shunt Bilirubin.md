---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 563
---
# Shunt Bilirubin

### Shunt Bilirubin (Early-Labeled Bilirubin)

Shunt bilirubin (also known as **early-labeled bilirubin**) refers to the fraction of [[bilirubin]] that is rapidly formed and excreted within the first few hours to days after [[heme synthesis]], bypassing the normal 120-day lifespan of a circulating [[Hemoglobin|erythrocyte]].

Normally, about **10% to 15%** of daily bilirubin production comes from this "shunt" pathway rather than the destruction of senescent (old) red blood cells.

#### Isotopic Labeling Experiment
The concept of shunt bilirubin was discovered through isotopic labeling studies:
1.  **Administration:** When a radiolabeled precursor like 15N-labeled [[glycine]] or 14C-labeled glycine is injected into the body, it is incorporated into newly synthesized [[heme]].
2.  **Observation:** Two distinct peaks of radioactive bilirubin excretion are observed:
    *   *First Peak (Early):* Appears very quickly (within 1 to 10 days). This represents the shunt bilirubin. 
    *   *Second Peak (Late):* Appears much later, around 100 to 120 days. This represents the bulk of bilirubin formed from the normal destruction of aging [[Red Cells|erythrocytes]].

> [!warning] Diagram Alert
> line graph showing two peaks of radiolabeled bilirubin excretion over time, an early peak at 1 to 10 days representing shunt bilirubin and a main peak around 120 days representing normal erythrocyte destruction

#### Components of Shunt Bilirubin
The early-labeled bilirubin fraction can be further subdivided into two distinct phases based on the source of the degraded heme.

| Component | Timing of Peak | Source / Mechanism |
| :--- | :--- | :--- |
| **Early-Early Part** | Within 1 to 3 hours | Reflects the rapid turnover of non-hemoglobin heme proteins in the liver (e.g., [[cytochromes]], [[catalase]], and peroxidase). |
| **Late-Early Part** | Within a few days (up to 10 days) | Reflects the degradation of heme directly within the bone marrow without ever being incorporated into circulating hemoglobin. This is the direct result of incomplete erythropoiesis or ineffective erythropoiesis. |

#### Clinical Significance
While a small amount of shunt bilirubin is physiologically normal, the "late-early" fraction becomes markedly elevated in disease states characterized by high rates of ineffective erythropoiesis (premature death of red blood cell precursors in the bone marrow).

Conditions with prominently elevated shunt bilirubin include:
*   **[[Thalassemias]]** (e.g., beta-thalassemia major)
*   **[[Pernicious anemia]]** (and other causes of [[megaloblastic anemia]])
*   **[[Porphyrias]]**, especially the erythropoietic porphyrias (e.g., [[congenital erythropoietic porphyria]])

***

#### Mnemonic
To easily remember the clinical conditions associated with an elevated shunt bilirubin, think of the word **PET**:
*   **P** - **Pernicious anemia** & **Porphyrias** (erythropoietic varieties)
*   **E** - **[[Erythropoiesis]]** (specifically, *ineffective* erythropoiesis)
*   **T** - **Thalassemias**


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
---

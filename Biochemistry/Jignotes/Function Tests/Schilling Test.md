---
status: pending
tags: []
subject: Biochemistry
topic: Function Tests
up: 608
---

### The Schilling Test

The Schilling test is a highly specific diagnostic investigation primarily utilized to evaluate the malabsorption of [[Vitamin B12\|vitamin B12]] (also known as [[Vitamin B12|cobalamin]]) and to pinpoint its underlying etiology. It effectively differentiates between dietary deficiency, gastric atrophy, [[pernicious anemia]], and other intestinal malabsorption syndromes.

#### Principle and Methodology
The test relies on tracing the body's ability to absorb an oral dose of vitamin B12 from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and subsequently excrete it. 

1. **Oral Administration (Radiolabeled Phase):** The patient is administered one microgram of oral radiolabeled vitamin B12. The tagging is typically done using radioactive isotopes of cobalt, such as **^60^Co**, **^58^Co**, or **^57^Co**.
2. **Parenteral Flushing Dose:** Shortly after the oral dose, a large, saturating "flushing out" dose of 1000 micrograms (1 mg) of stable, non-radiolabeled vitamin B12 is administered intramuscularly (parenterally). 
3. **Saturation and Excretion:** The massive parenteral dose saturates all the free vitamin B12 binding sites within the body's tissues. Because the receptors are saturated, any of the orally absorbed radiolabeled vitamin B12 is prevented from being stored and is instead forced to be excreted into the urine.
4. **Measurement:** A 24-hour urine sample is collected, and the urinary excretion of the radiolabeled B12 is quantified. Alternatively, the absorption can be evaluated by measuring fecal radioactivity or by using surface counting to detect radioactivity accumulating in the liver.

> [!warning] Diagram Alert
> Flowchart demonstrating the chronological steps of the Schilling Test, illustrating the oral intake of radiolabeled B12, the IM flushing dose, and the branching outcomes of normal vs abnormal urinary excretion.

#### Interpretation of Results

The excretion levels in the urine accurately reflect the functional capacity of the gastrointestinal mucosa to absorb the vitamin. 

* **Normal Absorption / Nutritional Deficiency:** In healthy individuals or those with a purely nutritional [[vitamin B12 deficiency]], the intestinal absorption machinery is intact, leading to enhanced absorption of the labeled dose. Consequently, significant radioactivity is noted in the liver or the urine, with very little radioactivity being lost in the feces.
* **Defective Absorption:** In conditions such as gastric atrophy or pernicious anemia, the radiolabeled vitamin B12 fails to be absorbed. The entire radioactive load is instead passed and excreted in the feces, meaning radioactivity is neither observed over the liver nor adequately excreted in the urine. Urinary excretion of less than 5 percent of the administered dose is strongly indicative of malabsorption.
* **Correction Phase:** If the initial urinary radioactivity is minimal, the test can be repeated with the simultaneous oral administration of intrinsic factor. If the addition of intrinsic factor enhances the absorption and normalizes the urinary radioactivity, the defect is definitively localized to the stomach (e.g., pernicious anemia).

#### Clinical Caveats and Limitations
While interpreting the test, the physician must ensure normal [[Kidney function tests|kidney function]]. Falsely low results (decreased urinary excretion) may be obtained in patients who have associated renal diseases, as their kidneys cannot efficiently clear the absorbed vitamin into the urine.

#### Diagnostic Breakdown

| Clinical Condition | Unassisted Urinary Excretion | Excretion + Oral Intrinsic Factor | Fecal Radioactivity |
| :--- | :--- | :--- | :--- |
| **Normal / Dietary Deficiency** | Normal (>5%) | Not Required | Minimal |
| **Pernicious Anemia** | Decreased (<5%) | Normal (>5%) | High (Initially) |
| **Intestinal Malabsorption** | Decreased (<5%) | Decreased (<5%) | High |
| **Renal Disease** | Falsely Decreased | Decreased | Minimal |

#### Mnemonic for the Schilling Test
To remember the steps and interpretation of the Schilling test, remember the word **SCHILL**:
* **S**aturate binding sites with a huge IM flushing dose.
* **C**obalt isotopes (^60^Co, ^58^Co, ^57^Co) are used to label the oral B12.
* **H**elp from Intrinsic Factor is given in Phase II if needed.
* **I**leal or gastric defects are what we are looking for.
* **L**evels are checked in the 24-hour urine sample.
* **L**ow excretion (<5%) means malabsorption or pernicious anemia.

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

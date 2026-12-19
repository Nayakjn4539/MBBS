---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 423
---

# Erythropoietin

### Erythropoietin (EPO)

Erythropoietin is a primary glycoprotein hormone that plays a fundamental role in the regulation and maintenance of [[erythropoiesis]] (the production of red blood cells).

#### Structure
*   **Composition:** Contains 165 [[amino acids]] and four oligosaccharide chains.
*   **Molecular Weight:** Approximately 34,000 daltons.
*   **Key Feature:** The attached oligosaccharide chains are absolutely essential for the physiological activity and stability of erythropoietin in vivo.

#### Sources of Erythropoietin
The production of erythropoietin is distributed across several organs, varying significantly by life stage and physiological need:

| Source | Percentage | Specific Cellular Location |
| :--- | :--- | :--- |
| **Kidneys** | ~85% | Produced by interstitial cells in the peritubular capillary bed. |
| **Liver** | ~15% | Produced by perivenous hepatocytes. The liver is the primary source during fetal life but only a secondary source in adults. |
| **Minor Sources** | Trace | Secreted in the brain (provides protection against excitotoxic damage triggered by [[hypoxia]]), [[uterus]], and oviducts (mediates estrogen-dependent [[angiogenesis]]). |

#### Stimuli and Regulation of Secretion
The predominant functional feedback regulator for erythropoietin production is **tissue oxygenation**. When oxygen delivery to the tissues is compromised, EPO secretion surges.

**Factors increasing erythropoietin secretion:**
*   **Hypoxia** (e.g., at high altitude, or due to pulmonary disease, low [[Blood Volume Measurement\|blood volume]], [[Definition and Classification of Anemia|anemia]], or poor blood flow).
*   **[[Alkalosis]]**.
*   **[[Androgens]]**.
*   **[[Catecholamines]]** (acting via beta-adrenergic receptors).
*   **[[Thyroxine]]**.
*   **Cobalt salts**.
*   **Nucleotides** (e.g., [[Adenylyl Cyclase-cAMP System|cAMP]], [[NAD]], NADP).
*   Products of red cell destruction (hemolysates).

> **Mnemonic for EPO Stimulators:** 
> **CATCH A** Breath!
> **C**obalt salts
> **A**ndrogens
> **T**hyroxine
> **C**atecholamines (Î²-receptor mediated)
> **H**ypoxia (Main stimulus!)
> **A**lkalosis

> [!warning] Diagram Alert
> Flowchart demonstrating the negative feedback loop where decreased tissue oxygenation (due to anemia, hypoxia, or low blood volume) stimulates the kidneys to release erythropoietin, which subsequently targets the bone marrow to increase red blood cell production and restore tissue oxygenation.

#### Mechanism of Action
1.  **Receptor Binding:** Erythropoietin binds to specific erythropoietin receptors located on the cell membrane of erythroid progenitor cells in the bone marrow. These receptors belong to the cytokine receptor superfamily (specifically, subfamily 1 homodimers).
2.  **Intracellular Signaling:** Binding causes receptor dimerization, which activates cytoplasmic tyrosine kinases.
3.  **Cellular Survival:** The primary cellular mechanism is the **inhibition of [[apoptosis]]** (programmed cell death) of immature red blood cells, allowing them to survive, multiply, and mature.

#### Physiological Functions
*   **Stimulation of Erythropoiesis:** It drives the differentiation of hematopoietic stem cells into proerythroblasts.
*   **Maturation of Progenitor Cells:** Promotes the maturation of colony-forming units-erythrocyte (CFU-E) and burst-forming units-erythrocyte (BFU-E) into mature [[Red Cells|erythrocytes]].
*   **Increased Hemoglobin Synthesis:** Accelerates the production of [[hemoglobin]] within the developing red blood cells.
*   **Capacity:** In the presence of adequate [[iron]] and other nutrients, maximal erythropoietin stimulation can increase the rate of red blood cell production by 10 or more times the normal basal rate.

#### Applied Physiology & Clinical Significance
*   **Anemia of Chronic Renal Failure:** Because the kidneys produce 85% of the body's erythropoietin, patients with [[chronic kidney disease]] or those undergoing nephrectomy develop severe anemia. The liver's 15% contribution is insufficient to meet the body's daily erythropoietic demand.
*   **Pharmacological Interventions:** Recombinant human erythropoietin (e.g., Epoetin alfa, Darbepoetin alfa) is formulated as an erythropoiesis-stimulating agent and widely used in clinical practice to treat anemia in patients with [[Chronic renal failure|end-stage renal disease]] undergoing hemodialysis.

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

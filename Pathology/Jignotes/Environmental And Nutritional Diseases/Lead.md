---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 314
---

# Lead

### Lead Toxicity (Plumbism)

**Lead** is a potent environmental toxin and heavy metal that induces widespread systemic damage when absorbed. Lead exposure predominantly occurs through ingestion or inhalation of contaminated air, water, and food.

#### Pathogenesis
*   **Affinity for Sulphydryl Groups**: Lead exerts its toxic effects primarily because it possesses a remarkably high affinity for **sulphydryl groups**.
*   **Enzymatic Inhibition**: By binding to these groups, it directly interferes with multiple [[Enzyme|enzymes]] involved in cellular metabolism, most notably those required for **haem synthesis**.
*   **Iron Incorporation Failure**: The toxic blockade prevents the proper incorporation of [[iron]] into haem, which subsequently results in elevated levels of **erythrocyte protoporphyrin**.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of lead toxicity, specifically highlighting the enzymatic blockade in the haem synthesis pathway and the resultant accumulation of erythrocyte protoporphyrin

#### Clinicopathological Features by Organ System

| Organ System | Pathological Feature / Clinical Manifestation | Underlying Mechanism |
| :--- | :--- | :--- |
| **Haematopoietic System / [[Blood]]** | **Microcytic hypochromic anaemia** <br> **Basophilic stippling** | Impaired haem synthesis leads to defective haemoglobin production. Ribosomal RNA degradation is inhibited, leaving visible clumps in [[Red Cells\|erythrocytes]] (stippling). |
| **Gingiva / [[Oral Cavity]]** | **Lead line** (Burton line) | Lead stimulates hyperpigmentation of the gums, forming a distinct dark line at the gingivodental junction. |
| **Kidneys** | **Chronic tubulointerstitial disease** | Excretion of lead occurs via the [[kidney]], resulting in chronic toxic injury to the renal tubules and interstitium. |
| **[[Right-Sided Heart Failure#Gastrointestinal Tract\|Gastrointestinal Tract]]** | **Abdominal pain** or **Lead colic** | Toxic effects on intestinal smooth muscle produce severe, cramping abdominal pain. |

#### Key Laboratory Findings
*   **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral Blood Smear]]**: Classic morphological presentation includes **basophilic stippling** within red blood cells and a background of **microcytic hypochromic anaemia**.
*   **Biochemical Analysis**: Detection of significantly increased levels of **erythrocyte protoporphyrin** due to the disrupted haem synthesis pathway.

*Mnemonic to remember the core features of Lead Toxicity:*
**LEAD**
*   **L**ines on the gingiva (**Lead line**)
*   **E**rythrocyte abnormalities (**Basophilic stippling** & increased **erythrocyte protoporphyrin**)
*   **A**bdominal distress (**Colics**)
*   **D**efective kidney (**Chronic tubulointerstitial disease**)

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

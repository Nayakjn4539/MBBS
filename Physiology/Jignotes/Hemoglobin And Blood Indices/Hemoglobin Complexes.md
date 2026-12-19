---
status: pending
tags: []
subject: Physiology
topic: Hemoglobin And Blood Indices
up: 434
---
# Hemoglobin Complexes

### Hemoglobin Complexes (Hemoglobin Ligands)

[[Hemoglobin]] (Hb) is a versatile transport protein that binds with oxygen and various other gases and chemicals to form specific complexes. These complexes are broadly classified into **normal (physiological)** complexes essential for gas transport, and **abnormal (pathological)** complexes that arise from exposure to toxins, drugs, or metabolic derangements.

> [!warning] Diagram Alert
> flowchart showing the formation of different hemoglobin complexes from normal hemoglobin under physiological and pathological conditions

#### Types of Hemoglobin Complexes

| Complex Name | Bound Substance / State | Clinical / Physiological Significance |
| :--- | :--- | :--- |
| **Oxyhemoglobin** | Oxygen (O2) | Normal arterial transport. |
| **Deoxyhemoglobin** | Unbound (Reduced Hb) | Normal venous blood; buffers [[Chemical acid-base buffer systems\|hydrogen ions]]. |
| **Carbaminohemoglobin** | [[Carbon Dioxide Transport in Blood\|Carbon dioxide]] (CO2) | Normal CO2 transport from tissues to lungs. |
| **Carboxyhemoglobin** | [[Carbon monoxide]] (CO) | Pathological; leads to severe [[hypoxia]]. |
| **[[Methemoglobinemia\|Methemoglobin]]** | Oxidized iron (Fe3+) | Pathological; incapable of binding oxygen. |
| **[[Glycated Hemoglobin]]** | [[Glucose]] | Diagnostic and prognostic marker for [[Diabetes Mellitus]]. |
| **Sulfhemoglobin** | Sulfur | Pathological complex; irreversible binding. |

---

### Detailed Breakdown of Key Hemoglobin Complexes

#### 1. Physiological Complexes
*   **Oxyhemoglobin (HbO2):** Formed when oxygen reversibly binds to the ferrous iron (Fe2+) in the [[heme]] group of the hemoglobin molecule. Because the iron remains in the Fe2+ state, this process is an *oxygenation*, not an oxidation reaction.
*   **Deoxyhemoglobin (Reduced Hemoglobin):** The form of hemoglobin that has released its oxygen. It readily binds to protons (H+), allowing it to act as a crucial intracellular buffer.
*   **Carbaminohemoglobin:** Formed when carbon dioxide binds to the amino groups of the globin polypeptide chains. This is a major mechanism for the transport of CO2 from peripheral tissues to the lungs for expiration. 

#### 2. Pathological & Clinical Complexes
*   **Carboxyhemoglobin:** Formed when carbon monoxide (CO) binds to the iron in heme. CO has a tremendously higher affinity for hemoglobin than oxygen. This creates a state of [[anemic hypoxia]] because the occupied hemoglobin can no longer transport oxygen to the tissues, even though the arterial partial pressure of oxygen remains normal.
*   **Methemoglobin:** Formed when the normally ferrous iron (Fe2+) in the heme group is oxidized to the ferric state (Fe3+). 
    *   *Pathophysiology:* In the ferric state, hemoglobin cannot bind oxygen. 
    *   *Etiology:* Often occurs under the influence of exogenous oxidizing agents such as nitrites or [[sulfonamides]]. 
    *   *Regulation:* Normally, methemoglobin is kept to a minimal level (around 1.5% of total Hb) by the continuous action of the enzyme methemoglobin reductase present within the red blood cells.
*   **Glycated Hemoglobin (HbA1c):** Formed via a non-enzymatic reaction where a glucose molecule permanently attaches to the terminal valine residue on each beta chain of the hemoglobin molecule. 
    *   *Clinical Application:* The percentage of HbA1c is directly proportional to the time-averaged blood glucose concentration over the lifespan of the red blood cell. It is profoundly increased in patients with poorly controlled diabetes mellitus. A level greater than 6.5% is considered diagnostic/abnormal.
*   **Other Abnormal Complexes:** Exposure to certain toxins and chemicals can produce rare entities like **sulfhemoglobin**, **cyanmethemoglobin**, and **nitrosohemoglobin**.

> **Mnemonic for Hemoglobin Complexes:**
> To remember the significant pathological and clinical hemoglobin complexes, think of **"M-C-G-S"** (My Cat Gets Sick):
> *   **M** = **Methemoglobin** (Oxidized iron, Fe3+)
> *   **C** = **Carboxyhemoglobin** (Carbon monoxide bound)
> *   **G** = **Glycated Hemoglobin** (Glucose bound / HbA1c)
> *   **S** = **Sulfhemoglobin** (Sulfur bound)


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

---
status: pending
tags: []
subject: Physiology
topic: Formation Of Adenosine Triphosphate
up: 724
---

# Anaerobic ATP Production

**Overview of Anaerobic Metabolism**
*   Anaerobic metabolism refers to the cellular processes that generate [[Adenosine Triphosphate]] (ATP) without the utilization of oxygen.
*   Under normal physiological conditions, less than 1% to 5% of the total energy liberated by the body is provided by anaerobic metabolism.
*   Despite its small overall contribution compared to aerobic pathways, it is a vital and rapid source of energy, especially during states of [[hypoxia]] or in specialized cells that lack [[mitochondria]] (e.g., erythrocytes).

**Primary Mechanism: Glycolysis**
*   The principal pathway for anaerobic ATP production is [[glycolysis]].
*   **Location:** This process takes place entirely within the [[cytoplasm]] of the cell.
*   **Substrate:** [[Glucose]], derived primarily from dietary [[carbohydrates]], serves as the primary substrate.
*   **Process:** Upon entering the cell, glucose undergoes a sequence of 10 successive chemical reactions, each catalyzed by specific protein enzymes.
*   **End Result:** The 6-carbon glucose molecule is ultimately split into two molecules of the 3-carbon compound, pyruvic acid.

> [!warning] Diagram Alert
> Flowchart illustrating the 10 successive chemical reactions of glycolysis converting a glucose molecule into two molecules of pyruvic acid and yielding ATP

**Energy Yield and Efficiency**
*   During the breakdown of glucose to pyruvic acid, the chemical energy released is utilized to convert a small amount of Adenosine Diphosphate (Adenosine Diphosphate) into ATP.
*   Because the glucose molecule is only partially disassembled without the presence of oxygen, the ATP yield is extremely low. It accounts for less than 5% of the overall [[Blood Glucose Regulation|energy metabolism]] of a typical cell, whereas the remaining 95% of ATP formation occurs aerobically in the mitochondria.

**Regulation Under Hypoxic Stress**
*   When tissues experience hypoxia (a lack of adequate oxygen), the body mounts a genetic response to sustain cellular energy.
*   The hypoxia-inducible factor (HIF) functions as a genetic "master switch" during these hypoxic states. 
*   Among its many actions, HIF upregulates the transcription of glycolytic enzyme genes involved with anaerobic metabolism, thereby enhancing the cell's ability to produce ATP anaerobically to survive the low-oxygen environment.

**Comparison of ATP Production Pathways**

| Feature | Anaerobic ATP Production | Aerobic ATP Production |
| :--- | :--- | :--- |
| **Primary Pathway** | Glycolysis | [[Citric acid cycle]] / [[Oxidative phosphorylation]] |
| **Cellular Location** | Cytoplasm | Mitochondrial matrix and [[ATP Synthase\|inner mitochondrial membrane]] |
| **Oxygen Requirement** | None | Required |
| **Primary Substrates** | Glucose | Pyruvic acid, [[Fatty acids]], [[Amino acids]] |
| **Major End Products** | Pyruvic acid, minor ATP | [[Carbon Dioxide Transport in Blood\|Carbon dioxide]], Water, abundant ATP |
| **Energy Contribution** | < 1% to 5% of total cellular energy | ~95% of total cellular energy |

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

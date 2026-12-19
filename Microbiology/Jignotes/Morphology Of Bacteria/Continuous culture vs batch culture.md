---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 47
---

# Continuous culture vs batch culture

### **Batch Culture**

*   **Definition**: A batch culture refers to the cultivation of bacteria in a closed vessel with a fixed volume of liquid medium, where nutrients are provided only once at the very beginning of the process. 
*   **Process Dynamics**: Because it is a closed system, the bacterial population follows the classic [[Phases of bacterial growth curve#Bacterial Growth Curve|bacterial growth curve]], progressing sequentially through the lag phase, log phase (or exponential phase), stationary phase, and finally the decline phase (or death phase).
*   **Limitations**: Over time, bacterial cell division and multiplication cease almost completely. This arrest in growth occurs due to the gradual depletion of essential nutrients and the simultaneous accumulation of toxic products and toxic metabolites within the closed environment. 

### **Continuous Culture**

*   **Definition**: A continuous culture is a highly specialized open system that supports bacterial growth continuously in a specific phase—most commonly the log phase or exponential phase—for an extended period of time.
*   **Mechanism**: The state of balanced growth is maintained by continuously adding fresh nutrients into the culture vessel while simultaneously removing toxic metabolites and excess bacterial cells at regular intervals. This prevents nutrient depletion and toxicity, allowing the bacteria to divide continuously.
*   **Apparatus Used**: Special devices are utilized to maintain this continuous flow and steady state, primarily the **chemostat** and the **turbidostat**.
*   **Applications**: It is widely used for industrial and research purposes, where a continuous, large-scale yield of bacterial cells or bacterial metabolites (like enzymes or toxins) is required.

> [!warning] Diagram Alert
> Line graph comparing the standard bacterial growth curve of a batch culture showing all four distinct phases versus the steady-state exponential growth in a continuous culture system

### **Differences between Batch Culture and Continuous Culture**

| **Feature** | **Batch Culture** | **Continuous Culture** |
| :--- | :--- | :--- |
| **System Type** | Closed system. | Open system. |
| **Nutrient Supply** | Provided only once at the beginning of the lag phase. | Fresh nutrients are added continuously at regular intervals. |
| **Waste Removal** | Toxic metabolites accumulate within the vessel. | Toxic metabolites and excess bacterial cells are continuously removed. |
| **Growth Phases** | Exhibits all phases: Lag phase, Log phase, Stationary phase, and Decline phase. | Maintained in a steady state, typically strictly in the log phase or exponential phase. |
| **Duration** | Short-term process; naturally ends when nutrients are exhausted. | Long-term process; runs continuously without nutrient depletion. |
| **Equipment** | Standard culture vessel or liquid medium flask. | Special devices like a chemostat or turbidostat. |
| **Use/Application** | General laboratory isolation, identification, and phenotypic testing. | Industrial manufacturing and specific research purposes. |

### **Mnemonic for Continuous Culture Requirements**
Remember the word **FREE** to recall the features of an open continuous system:
*   **F**resh nutrients added regularly.
*   **R**emoval of toxic metabolites continuously.
*   **E**xponential phase (or log phase) is maintained.
*   **E**quipment used includes the chemostat and turbidostat.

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

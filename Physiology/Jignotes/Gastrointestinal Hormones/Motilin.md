---
status: pending
tags: []
subject: Physiology
topic: Gastrointestinal Hormones
up: 615
---

# Motilin

### **Overview of Motilin**
Motilin is a 22-amino acid polypeptide hormone that plays a crucial role in regulating gastrointestinal motility. Because of its rhythmic, cyclical release, it is frequently referred to as the **"time keeper hormone"** of the gut.

### **Source of Secretion**
*   **Cells:** Secreted primarily by specialized Mo cells and enterochromaffin cells.
*   **Location:** These neuroendocrine cells are distributed throughout the mucosa of the stomach, small intestine (predominantly in the [[Parts of GI System|duodenum]] and jejunum), and the colon.

### **Mechanism of Action**
*   **Receptors:** Motilin acts by binding to specific G-protein-coupled receptors (GPCRs). 
*   **Target Tissue:** These receptors are localized on enteric neurons in the duodenum and colon, directly integrating with the [[enteric nervous system]] to execute motor responses.

### **Physiological Functions**
*   **Initiation of the Migrating Motor Complex (MMC):** Motilin is the primary hormone responsible for triggering the [[migrating motor complex]], which is a highly organized pattern of electrical and mechanical activity in the gut.
*   **Interdigestive Motility:** It produces intense contractions of smooth muscle in the stomach and intestines strictly during the *interdigestive period* (the fasting state between meals).
*   **Gastrointestinal "Housekeeping":** By initiating the MMC, motilin essentially acts as a luminal sweeper. It propels undigested food residue, excess secretions, desquamated epithelial cells, and bacteria distally through the gastrointestinal tract to prepare the gut for the next meal. 

> [!warning] Diagram Alert
> physiological pathway showing the cyclic release of motilin and the resulting propagation of the migrating motor complex along the gastrointestinal tract

### **Summary Table: Characteristics of Motilin**

| Feature | Description |
| :--- | :--- |
| **Chemical Nature** | 22-amino acid polypeptide |
| **Site of Production** | Mo cells and enterochromaffin cells |
| **Primary Anatomical Location**| Stomach, duodenum, jejunum, and colon |
| **Receptor Type** | G-protein-coupled receptors on enteric neurons |
| **Key Physiological Action** | Initiates the migrating motor complex |
| **State of Maximal Release** | Fasting state (interdigestive period) |

### **Mnemonic**
*   ***M**otilin **M**akes **C**ontractions*: Reminds you that **M**otilin stimulates the **M**igrating **M**otor **C**omplex during fasting to keep things moving.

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

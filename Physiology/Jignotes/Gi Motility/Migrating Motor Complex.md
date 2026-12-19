---
status: pending
tags: []
subject: Physiology
topic: Gi Motility
up: 673
---

# Migrating Motor Complex

The Migrating Motor Complex (MMC) is a specialized, highly coordinated pattern of gastrointestinal motility that occurs exclusively during the fasting state. Its primary physiological role is to clear the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] of undigested food residues and secretions, effectively sweeping them distally to prepare the small intestine for the next meal. 

### Phases of the Migrating Motor Complex
The peristaltic motor patterns of the MMC are organized into a sequence of three distinct phases:

*   **Phase I:** A period characterized by relative motor quiescence and inactivity.
*   **Phase II:** A period characterized by small, disorganized muscle contractions.
*   **Phase III:** The most active phase, consisting of large, powerful peristaltic contractions that last for approximately 10 minutes.

> [!warning] Diagram Alert
> flowchart showing the three phases of the migrating motor complex during the fasting state

### Hormonal Regulation
The initiation of the Migrating Motor Complex is primarily triggered by the hormone [[motilin]]. 

*   **Secretion:** Motilin is a 22-amino-acid polypeptide secreted by enterochromaffin cells and Mo cells found in the mucosa of the stomach, small intestine, and colon.
*   **Mechanism of Action:** During the interdigestive (between meals) period, motilin binds to G-protein-coupled receptors on enteric neurons. This initiates [[smooth muscle contraction]] in the stomach and intestines to drive the MMC.

### Summary Table: Phases of the MMC

| Phase | Distinguishing Characteristics | Overall Activity Level |
| :--- | :--- | :--- |
| **Phase I** | Relative motor quiescence | Resting / Inactive |
| **Phase II** | Small, disorganized contractions | Mild to moderate, irregular activity |
| **Phase III** | Large, strong contractions lasting ~10 minutes | Peak propulsive activity |

*Mnemonic:*
To easily remember the function and trigger of the MMC, think of the **M**ighty **M**aids **C**leaning service: it uses **M**otilin to sweep and clean the gut between meals!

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

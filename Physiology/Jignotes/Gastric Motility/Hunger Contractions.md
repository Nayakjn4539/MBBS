---
status: pending
tags: []
subject: Physiology
topic: Gastric Motility
up: 684
---

# Hunger Contractions

### **Overview of Hunger Contractions**
Hunger contractions are a distinct pattern of gastric motility that occur when the stomach is empty. They represent the movements of the empty stomach and are part of the fasting state motor activity that serves to clear the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and signal the need for nutrient intake.

### **Mechanism: The Migrating Motor Complex (MMC)**
During fasting or the interdigestive period, gastric motility and intestinal motility are organized into a cyclical pattern known as the [[migrating motor complex]]. This complex is responsible for the mechanical sweeping of the stomach and intestines and is divided into three functional phases:
*   **Phase I:** Characterized by relative motor quiescence (inactivity).
*   **Phase II:** Characterized by the onset of small, disorganized contractions.
*   **Phase III:** Characterized by strong, large contractions that last for approximately 10 minutes.

> [!warning] Diagram Alert
> flowchart showing the three phases of the migrating motor complex and its correlation with motilin hormone levels

### **Hormonal Regulation of Fasting Motility**
The intense contractions of the empty stomach are strictly regulated by specific gastrointestinal peptides and metabolic states:
*   **[[Motilin]]:** A 22-amino-acid polypeptide secreted by enterochromaffin cells and Mo cells located in the stomach, small intestine, and colon. 
    *   **Action:** Motilin acts on G-protein-coupled receptors located on enteric neurons to trigger the contraction of smooth muscle in the stomach and intestines during the interdigestive (between meals) period.
*   **[[Ghrelin]]:** A hormone secreted primarily by the stomach that plays an important role in the central control of feeding.
    *   **Action:** Circulating levels of ghrelin increase significantly before a meal, enhancing appetite and food intake in response to the empty stomach state.
*   **Plasma Glucose Levels:** As [[Blood glucose homeostasis|blood glucose]] levels fall, neuroglycopenic symptoms begin to appear, which primarily manifest as the sensation of hunger.

### **Physiological Significance**
*   **Housekeeping Function:** The primary purpose of these strong, fasting contractions is to clear undigested food residues from the intestinal lumen.
*   **Preparation for Digestion:** By sweeping the tract, hunger contractions and the migrating motor complex prepare the intestine to optimally receive, digest, and absorb the next meal.

**Mnemonic:**
To remember the phases of the migrating motor complex:
**Q**uietly **S**weep **L**eftovers!
*   **Q**uiet = Phase I (Relative Quiescence)
*   **S**mall = Phase II (Small disorganized contractions)
*   **L**arge = Phase III (Large contractions lasting 10 minutes)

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

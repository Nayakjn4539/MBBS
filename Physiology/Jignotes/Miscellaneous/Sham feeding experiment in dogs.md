---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1520
---

### Sham Feeding Experiment in Dogs

The **Sham Feeding Experiment** is a classic physiological study designed to assess and isolate the **cephalic phase of gastric secretion**. 

#### Overview of the Cephalic Phase
*   **Definition:** The **cephalic phase** (also known as the **pregastric phase**) refers to the secretion of **gastric juice** that occurs *before* food actually reaches the **stomach**.
*   **Contribution:** It accounts for approximately **40% to 50%** of the total **gastric secretion**.
*   **Stimuli:** It is triggered by the sight, smell, thought, or taste of food.

#### Experimental Design and Procedure
The experiment typically utilizes a dog as the experimental animal to demonstrate the integrity and neural mechanism of the **cephalic phase**.

**Surgical Preparations:**
1.  **Esophageal Fistula Creation:** A surgical opening (**fistula**) is created in the **esophagus** of the dog and diverted to the exterior at the neck. This ensures that when the animal eats, the swallowed food exits through the neck and *does not enter the stomach*.
2.  **Gastric Cannula Insertion:** A **cannula** is placed directly into the **stomach** to allow for the continuous collection of secreted **gastric juice**.

> [!warning] Diagram Alert
> A schematic showing a dog with an esophageal fistula at the neck allowing food to exit, and a gastric cannula in the stomach collecting gastric juice into a beaker during the process of eating.

**The Sham Feeding Process:**
*   The dog is presented with food and allowed to eat. 
*   Because of the **esophageal fistula**, the food falls out of the neck, creating a "sham" (fake) feeding scenario where the sensory experience of eating is present, but no food enters the **gastric lumen**.
*   Simultaneously, the **gastric juice** secreted by the **stomach** during this process is collected via the **gastric cannula**.
*   The collected **gastric juice** is then analyzed for its volume and biochemical composition.

#### Proving Neural Mediation (The Role of the Vagus Nerve)
To determine the pathway mediating this secretion, a secondary procedure is performed:
1.  **Bilateral Vagotomy:** The **vagus nerves** (which provide parasympathetic innervation to the **stomach**) are surgically severed.
2.  **Post-Vagotomy Sham Feeding:** The sham feeding process is repeated, and **gastric juice** is collected again for analysis.

#### Results and Conclusion
*   **Pre-Vagotomy:** The act of sham feeding induces a significant volume of **gastric secretion**, proving that sensory stimuli alone (without food in the **stomach**) are sufficient to trigger secretion.
*   **Post-Vagotomy:** Following the **bilateral vagotomy**, the sham feeding process *completely fails* to elicit **gastric secretion**. 
*   **Conclusion:** This unequivocally proves that the **cephalic phase** of **gastric secretion** is primarily and exclusively mediated by the **vagus nerve** (neurally mediated).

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

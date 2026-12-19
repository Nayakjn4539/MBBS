---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 243
---

# Inhibitors of the Citric Acid Cycle

### Major Pharmacological and Toxicological Inhibitors

The Citric Acid Cycle (also known as the [[Citric Acid Cycle\|TCA cycle]] or [[Citric Acid Cycle|Krebs cycle]]) is highly vulnerable to specific metabolic poisons and toxins. These inhibitors act on key enzymes, leading to the accumulation of metabolic intermediates and the disruption of cellular energy production.

**1. Fluoroacetate (Forms Fluorocitrate)**
*   **Target Enzyme:** Aconitase (Aconitate Hydratase).
*   **Mechanism of Action:** Fluoroacetate is a plant toxin (and synthetic pesticide component) that enters the mitochondria and is converted to fluoroacetyl-CoA. It then condenses with [[oxaloacetate]] via the enzyme citrate synthase to form a toxic analog called **fluorocitrate**. Fluorocitrate acts as a potent noncompetitive inhibitor of aconitase.
*   **Metabolic Consequence:** The cycle is blocked, leading to a massive accumulation of [[citrate]]. Because it hijacks the cycle's own enzymes to form the actual inhibitor, this mechanism is a classic example of **lethal synthesis**. 

**2. Arsenite**
*   **Target Enzyme:** [[Alpha-ketoglutarate dehydrogenase]] (and the [[pyruvate dehydrogenase complex]]).
*   **Mechanism of Action:** Arsenite acts as a noncompetitive inhibitor of alpha-ketoglutarate dehydrogenase. It specifically binds to the sulfhydryl groups of lipoic acid (lipomide), an essential coenzyme for this multienzyme complex. 
*   **Metabolic Consequence:** Results in the accumulation of alpha-ketoglutarate and halts the production of [[NADH]] and succinyl-CoA at this step.

**3. Malonate**
*   **Target Enzyme:** Succinate dehydrogenase.
*   **Mechanism of Action:** Malonate is a classic **competitive inhibitor** of succinate dehydrogenase. Because the molecular structure of malonate closely resembles that of succinate, it competes for the active site of the enzyme but cannot undergo dehydrogenation.
*   **Metabolic Consequence:** Results in the accumulation of succinate and completely shuts down the cycle's progression to fumarate.

---

### Physiological Inhibitors (Allosteric and Feedback Regulation)

The Citric Acid Cycle is tightly regulated by the energy status of the cell. High-energy signals act as intrinsic inhibitors to prevent the overproduction of [[Adenosine Triphosphate|ATP]] and reducing equivalents.

*   **Global Inhibitory Signals:** A high **ATP/Adenosine Diphosphate ratio** and a high **NADH/NAD+ ratio** universally signal an energy-rich state, inhibiting the progression of the cycle. 

**Specific Enzyme Regulation:**
*   **Citrate Synthase:** Allosterically inhibited by high levels of ATP, NADH, succinyl-CoA, and **long chain acyl-CoA**. 
*   **[[Isocitrate Dehydrogenase]]:** This rate-limiting step is strongly inhibited by high concentrations of ATP and NADH.
*   **Alpha-ketoglutarate Dehydrogenase:** Inhibited by its own end products: NADH and succinyl-CoA, as well as ATP. 
*   **Succinate Dehydrogenase:** Physiologically inhibited by **oxaloacetate**.

---

### Summary of TCA Cycle Inhibitors

| Target Enzyme | Inhibitor | Type of Inhibition | Resulting Accumulation |
| :--- | :--- | :--- | :--- |
| **Aconitase** | Fluoroacetate (via Fluorocitrate) | Noncompetitive | Citrate |
| **Alpha-ketoglutarate dehydrogenase** | Arsenite | Noncompetitive | Alpha-ketoglutarate |
| **Succinate dehydrogenase** | Malonate | Competitive | Succinate |
| **Succinate dehydrogenase** | Oxaloacetate | Physiological / Allosteric | Succinate |
| **Citrate Synthase** | ATP, NADH, Succinyl-CoA, Long chain acyl-CoA | Physiological / Allosteric | Acetyl-CoA, Oxaloacetate |

> [!warning] Diagram Alert
> flowchart showing the citric acid cycle enzymes and their specific inhibitors including fluoroacetate arsenite and malonate

### Easy Mnemonic for Toxic Inhibitors

**F**ast **A**aron **A**lways **A**te **M**y **S**nacks
*   **F**luoroacetate blocks **A**conitase
*   **A**rsenite blocks **A**lpha-ketoglutarate dehydrogenase
*   **M**alonate blocks **S**uccinate dehydrogenase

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

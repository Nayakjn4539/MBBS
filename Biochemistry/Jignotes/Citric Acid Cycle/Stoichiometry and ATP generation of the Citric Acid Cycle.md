---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 239
---

# Stoichiometry and ATP generation of the Citric Acid Cycle

### Citric Acid Cycle ([[Citric Acid Cycle\|TCA Cycle]] / [[Citric Acid Cycle|Krebs Cycle]])

> [!warning] Diagram Alert
> overall flowchart of the citric acid cycle highlighting the generation of nadh fadh2 and gtp

#### Overall Stoichiometry
The Citric Acid Cycle serves as the final common oxidative pathway for the catabolism of carbohydrates, lipids, and proteins. It oxidizes the two-carbon acetyl group of Acetyl-CoA into two molecules of [[Carbon Dioxide Transport in Blood|Carbon dioxide]] ($CO_2$). The overall stoichiometric equation for one complete turn of the TCA cycle is:

**Acetyl-CoA + 3 $NAD^+$ + FAD + GDP + $P_i$ + 2 $H_2O$ $\rightarrow$ 2 $CO_2$ + 3 [[NADH]] + 3 $H^+$ + FADH2 + GTP + CoA**

#### High-Energy Molecule Generation Steps
During the cycle, energy is captured in the form of reducing equivalents (NADH and FADH2) and high-energy phosphate bonds (GTP or [[Adenosine Triphosphate|ATP]]). 

| Enzyme | High-Energy Product | Type of Phosphorylation |
| :--- | :--- | :--- |
| **[[Isocitrate dehydrogenase]]** | NADH + $H^+$ | [[Oxidative phosphorylation]] (via [[Electron transport chain]]) |
| **[[Alpha-ketoglutarate dehydrogenase]]** | NADH + $H^+$ | Oxidative phosphorylation (via Electron transport chain) |
| **Succinate thiokinase** (or Succinyl-CoA synthetase) | GTP (equivalent to ATP) | Substrate-level phosphorylation |
| **Succinate dehydrogenase** | FADH2 | Oxidative phosphorylation (via Electron transport chain) |
| **Malate dehydrogenase** | NADH + $H^+$ | Oxidative phosphorylation (via Electron transport chain) |

#### ATP Yield per Molecule of Acetyl-CoA
When the reducing equivalents are oxidized through the Electron transport chain (ETC), they generate ATP via Oxidative phosphorylation. Based on modern P:O ratios (2.5 ATP per NADH and 1.5 ATP per FADH2):

*   **3 NADH** $\times$ 2.5 ATP/NADH = **7.5 ATP**
*   **1 FADH2** $\times$ 1.5 ATP/FADH2 = **1.5 ATP**
*   **1 GTP** (converted to ATP) = **1 ATP**
*   **Total = 10 ATP** per Acetyl-CoA oxidized.
*(Note: Older physiological calculations used 3 ATP/NADH and 2 ATP/FADH2, yielding 12 ATP per turn).*

#### Total ATP Yield per Molecule of [[Glucose]]
The complete oxidation of one molecule of glucose involves [[Glycolysis]], the [[Pyruvate dehydrogenase complex]] (PDH), and the Citric acid cycle. Because one glucose molecule yields two [[pyruvate]] molecules, the TCA cycle turns twice for every glucose metabolized.

| Metabolic Pathway | High-Energy Yield | ATP Produced |
| :--- | :--- | :--- |
| **Glycolysis** | Net 2 ATP, 2 cytosolic NADH | **7 ATP** (Assuming the Malate-aspartate shuttle is used) |
| **Pyruvate dehydrogenase complex** | 2 NADH | **5 ATP** |
| **Citric Acid Cycle** (2 turns) | 6 NADH, 2 FADH2, 2 GTP | **20 ATP** |
| **Net ATP from one Glucose** | | **32 ATP** |

> [!warning] Diagram Alert
> total atp yield per glucose molecule tracking glycolysis pdh and tca cycle

#### Easy Mnemonic for the TCA Cycle
To remember the sequence of substrates in the TCA cycle and locate where the energy is made, use this phrase: 

**"Citrate Is Krebs' Starting Substrate For Making Oxaloacetate"**
*   **C**itrate
*   **I**socitrate $\rightarrow$ *Produces 1st NADH*
*   **K**etoglutarate ($\alpha$-Ketoglutarate) $\rightarrow$ *Produces 2nd NADH*
*   **S**uccinyl-CoA $\rightarrow$ *Produces GTP*
*   **S**uccinate $\rightarrow$ *Produces FADH2*
*   **F**umarate
*   **M**alate $\rightarrow$ *Produces 3rd NADH*
*   **O**xaloacetate

#### Key Takeaways
*   The Citric Acid Cycle is an **amphibolic pathway**; it serves both catabolic (energy production) and anabolic (providing precursors for biosynthesis) roles.
*   The cycle strictly requires Oxygen as the final electron acceptor in the Electron transport chain to regenerate $NAD^+$ and FAD.
*   The only step generating ATP directly within the cycle is the conversion of Succinyl-CoA to Succinate via **Substrate-level phosphorylation**.
*   One turn of the cycle completely oxidizes the two carbons of Acetyl-CoA as $CO_2$, but there is no net synthesis or degradation of [[Oxaloacetate]] because it acts catalytically to keep the cycle running.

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

---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 236
---

# Isocitrate Dehydrogenase

### Overview of Isocitrate Dehydrogenase

Isocitrate Dehydrogenase (IDH) is a critical, highly regulated oxidoreductase enzyme that catalyzes the third step of the Citric Acid Cycle (also known as the [[Citric Acid Cycle\|TCA Cycle]] or [[Citric Acid Cycle|Krebs Cycle]]). It is responsible for the first oxidative decarboxylation reaction within the cycle, removing a carbon atom as carbon dioxide ($CO_2$) and generating high-energy reducing equivalents.

> [!warning] Diagram Alert
> Flowchart showing Isocitrate converting to Oxalosuccinate, then to alpha-Ketoglutarate, with NAD+ converting to NADH and release of CO2

### Reaction and Mechanism of Action

The conversion of isocitrate to alpha-ketoglutarate is a two-step process that occurs without the intermediate leaving the active site of the enzyme:

1.  **Dehydrogenation (Oxidation):** Isocitrate is oxidized to form a transient, unstable intermediate called oxalosuccinate. In this process, a pair of electrons is transferred to $NAD^+$, reducing it to [[NADH]] + $H^+$.
2.  **Decarboxylation:** The oxalosuccinate intermediate undergoes spontaneous decarboxylation (facilitated by a divalent metal cation such as $Mn^{2+}$ or $Mg^{2+}$, which interacts with the carbonyl group), releasing $CO_2$ and forming the 5-carbon compound alpha-ketoglutarate.

**Overall Reaction equation:**
*Isocitrate + $NAD^+$ $\rightleftharpoons$ alpha-Ketoglutarate + $CO_2$ + NADH + $H^+$*

### Isozymes of Isocitrate Dehydrogenase

There are different isozymes of IDH distributed across cellular compartments, differing primarily in their electron acceptor specificity (NAD+ vs. NADP+):

| Isozyme Type | Primary Location | Coenzyme Required | Primary Metabolic Role |
| :--- | :--- | :--- | :--- |
| **NAD+-dependent IDH** | [[Mitochondria\|Mitochondrial Matrix]] | $NAD^+$ | Primary enzyme for the Citric Acid Cycle; generates NADH for [[Oxidative Phosphorylation]]. |
| **NADP+-dependent IDH** | [[Cytosol]] and [[Mitochondria]] | $NADP^+$ | Generates [[NADPH]] necessary for reductive biosynthesis (e.g., lipid synthesis) and antioxidant defense (via [[Glutathione]]). |

### Regulation of Isocitrate Dehydrogenase

As one of the rate-limiting steps of the TCA Cycle, Isocitrate Dehydrogenase is strictly governed by [[allosteric regulation]] reflecting the energy status of the cell. 

*   **Allosteric Activators:** 
    *   **ADP**: Signals a low-energy state, prompting the enzyme to increase TCA cycle flux and generate more [[Adenosine Triphosphate|ATP]].
    *   **Calcium ($Ca^{2+}$)**: Specifically in skeletal muscle and [[cardiac muscle]], an influx of $Ca^{2+}$ during muscle contraction powerfully activates the enzyme to match the increased energy demand.
    *   **$NAD^+$**: High availability of oxidized substrates pushes the reaction forward.
*   **Allosteric Inhibitors:**
    *   **ATP**: Signals a high-energy state, acting as a feedback inhibitor.
    *   **NADH**: A high [NADH]/[$NAD^+$] ratio inhibits the enzyme directly via product inhibition.

**Mnemonic for IDH Regulation:**
> **"A**lways **D**oing **P**rogress (Activator = **ADP**)
> **A**lways **T**akes a **P**ause (Inhibitor = **ATP**)"

*Note on Bacterial Regulation:* In certain bacteria and plants, IDH is also regulated by covalent modification. A specific kinase phosphorylates and inactivates the enzyme, which shunts isocitrate into the Glyoxylate Cycle (to make glucose from lipids) instead of the TCA cycle.

### Energetics

*   The generation of 1 molecule of NADH by Isocitrate Dehydrogenase equates to the production of **2.5 ATP** when the electrons are subsequently passed through the [[Electron Transport Chain]].

### Clinical and Pathological Significance

**1. IDH Mutations and Cancer (Oncometabolism):**
*   Recent research has identified that somatic mutations in the genes encoding cytosolic or mitochondrial NADP+-dependent IDH result in a dangerous gain of function.
*   Instead of converting isocitrate to alpha-ketoglutarate, the mutant enzyme converts alpha-ketoglutarate into **2-hydroxyglutarate**.
*   2-hydroxyglutarate acts as an "oncometabolite." It competitively inhibits histone demethylase and DNA demethylases, causing profound alterations in gene regulation. 
*   This mutation is highly implicated in the pathogenesis of **Glial cell tumors (gliomas)** and acute myeloid leukemia (AML).

**2. Metabolic Acidosis and Hypoxia:**
*   Conditions causing hypoxia (like [[Myocardial Infarction)|myocardial infarction]] or shock) deplete oxygen, halting the Electron Transport Chain. This causes NADH to accumulate.
*   The high [NADH]/[$NAD^+$] ratio powerfully inhibits Isocitrate Dehydrogenase, stalling the TCA Cycle and diverting metabolism towards [[anaerobic glycolysis]] and [[Metabolic Acidosis|lactic acidosis]].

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

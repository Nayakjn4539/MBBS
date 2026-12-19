---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 127
---

### Feedback Inhibition

Feedback inhibition, also known as **end-product inhibition**, is a fundamental mechanism of enzyme regulation in which the final product of a metabolic pathway inhibits an enzyme that acts early in the sequence. This process is crucial for maintaining metabolic homeostasis and preventing the overproduction of cellular metabolites.

> [!warning] Diagram Alert
> Flowchart showing a linear metabolic pathway where Substrate A is converted to B, C, and finally Product D. An arrow from Product D loops back to the enzyme catalyzing the A to B conversion, indicating negative inhibition.

#### Mechanism of Action
*   **Targeting the Committed Step:** The end product typically targets the rate-limiting enzyme, which usually catalyzes the first committed step of the metabolic pathway.
*   **Allosteric Binding:** The final product acts as a **negative allosteric effector** (or modulator). It does not bind to the [[active site]] where the substrate binds. Instead, it binds to a distinct allosteric site on the enzyme.
*   **Conformational Change:** Binding of the inhibitor induces an unfavorable conformational change in the enzyme's structure. 
*   **Decreased Affinity:** This structural shift decreases the enzyme's affinity for its substrate, effectively slowing down or halting the forward reaction.

#### Biological Significance
*   **Prevention of Accumulation:** Prevents the unwanted and potentially toxic accumulation of the final product.
*   **Conservation of Energy:** Prevents the depletion of essential substrates and saves cellular energy (like [[Adenosine Triphosphate|ATP]]) that would otherwise be wasted on synthesizing an unneeded product.
*   **Dynamic Steady State:** Maintains optimal concentrations of intracellular metabolites by constantly adjusting the rate of the pathway according to the cell's immediate needs.

#### Classic Examples of Feedback Inhibition
Many vital biochemical pathways are tightly controlled by feedback inhibition to maintain cellular balance. 

| Metabolic Pathway | Rate-Limiting Enzyme | Feedback Inhibitor (End Product) |
| :--- | :--- | :--- |
| **[[Cholesterol synthesis]]** | [[HMG-CoA reductase]] | [[Cholesterol]] |
| **[[Heme synthesis]]** | [[ALA synthase]] ($\delta$-aminolevulinic acid synthase) | [[Heme]] |
| **[[Glycolysis]]** | [[Phosphofructokinase\|Phosphofructokinase-1]] (PFK-1) | ATP and [[Citrate]] |
| **Glycolysis** | [[Hexokinase]] | Glucose-6-phosphate |
| **Purine biosynthesis** | PRPP amidotransferase | [[Adenosine monophosphate\|AMP]] and GMP |

#### *Mnemonic to Remember Key Feedback Inhibitors*
To remember the major metabolic pathways and their feedback inhibitors, think of the mnemonic **"CHAP"** (Cells Halt Abundant Products):
*   **C**holesterol inhibits HMG-CoA reductase.
*   **H**eme inhibits ALA synthase.
*   **A**TP inhibits Phosphofructokinase-1 (PFK-1).
*   **P**urines (AMP/GMP) inhibit PRPP amidotransferase.

#### Distinction: Feedback Inhibition vs. Feed-Forward Activation
While feedback inhibition uses downstream products to *stop* an earlier reaction, **feed-forward activation** uses early substrates to *stimulate* a downstream enzyme. 
*   *Example of Feed-Forward:* In glycolysis, the accumulation of fructose-1,6-bisphosphate acts as a positive modifier to activate pyruvate kinase, ensuring the pathway keeps moving forward when upstream substrates are abundant.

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

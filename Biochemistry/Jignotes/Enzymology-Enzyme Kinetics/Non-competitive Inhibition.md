---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 120
---
# Non-competitive Inhibition

In non-competitive inhibition, the inhibitor binds to a distinct site on the enzyme other than the [[active site]]. It does not compete directly with the substrate and is not a structural analogue of the substrate.

*   **Binding Target:** The inhibitor can bind to either the free enzyme (E) or the enzyme-substrate complex (ES). 
*   **Resulting Complex:** Forms an inactive enzyme-inhibitor complex (EI) or enzyme-inhibitor-substrate complex (ESI).
*   **Mechanism:** Binding of the inhibitor induces a conformational change in the enzyme that drastically reduces or eliminates its catalytic activity, even if the substrate is already bound.
*   **Reversibility:** Increasing the substrate concentration **cannot** overcome or abolish the inhibition. While true non-competitive inhibition can be reversible, many clinically relevant examples act irreversibly (e.g., enzyme poisons).

---

### Kinetic Parameters

The distinguishing hallmark of non-competitive inhibition lies in its specific alterations to enzyme kinetic parameters:

1.  **$V_{max}$ (Maximal velocity): *Decreased***
    *   The total amount of functional enzyme available to catalyze the reaction is effectively reduced because the ESI complex cannot convert substrate into product. 
2.  **$K_m$ ([[Michaelis-Menten theory|Michaelis constant]]): *Unchanged*** 
    *   The inhibitor does not physically block the active site, nor does it alter the binding affinity of the enzyme for its substrate. 

**Mnemonic:** 
*   **NON**-competitive = **NO N**eed to change $K_m$ (affinity is untouched), **N**ot overcome by substrate.

---

### Graphical Representation 

#### Lineweaver-Burk Plot (Double Reciprocal Plot)
Plotting $1/V$ versus $1/[S]$ yields a straight line that helps distinguish the type of inhibition.

*   **x-intercept ($-1/K_m$):** Remains the same (lines meet at the same point on the x-axis).
*   **y-intercept ($1/V_{max}$):** Moves higher / away from zero (because $V_{max}$ is decreased, the reciprocal $1/V_{max}$ is increased).
*   **Slope ($K_m/V_{max}$):** Increases (becomes steeper).

> [!warning] Diagram Alert
> Lineweaver-Burk plot comparing normal enzyme kinetics with non-competitive inhibition, showing two lines intersecting at the exact same point on the negative x-axis, but the inhibited line having a higher y-intercept and steeper slope.

---

### Comparison Table: Competitive vs. Non-Competitive Inhibition

| Feature | [[Competitive Inhibition]] | Non-competitive Inhibition |
| :--- | :--- | :--- |
| **Binding Site** | Active site | Distinct site / Allosteric site |
| **Structural Resemblance** | Resembles the substrate | Does not resemble the substrate |
| **Binds To** | Free enzyme only | Free enzyme OR Enzyme-substrate complex |
| **Reversibility by excess Substrate** | Yes (inhibition is overcome) | No |
| **Effect on $V_{max}$** | Unchanged | Decreased |
| **Effect on $K_m$** | Increased (decreased affinity) | Unchanged (same affinity) |
| **Lineweaver-Burk Plot** | Lines intersect at the y-axis | Lines intersect at the x-axis |

---

### Clinically Important Examples (Poisons and Toxins)

In medical biochemistry, the kinetic profile of non-competitive inhibition is highly characteristic of enzyme poisons, heavy metals, and toxins. These agents typically bind tightly or irreversibly to essential functional groups (like sulfhydryl groups) on the enzyme. 

*   **[[Fluoride]]**: Inhibits enolase. 
    *   *Clinical application:* Fluoride is added to blood collection tubes (gray top) to halt [[glycolysis]] in red blood cells, allowing accurate measurement of [[Blood glucose homeostasis|blood glucose]].
*   **[[Cyanide Poisoning|Cyanide]]**: Inhibits cytochrome c oxidase (Complex IV of the [[electron transport chain]]), halting [[Oxidative Phosphorylation\|oxidative phosphorylation]] and cellular respiration.
*   **Iodoacetate**: Inhibits enzymes possessing active -SH groups (e.g., glyceraldehyde-3-phosphate dehydrogenase in glycolysis and the protease papain).
*   **Arsenite**: Inhibits [[alpha-ketoglutarate dehydrogenase]] and other enzymes utilizing lipoic acid.
*   **Diisopropyl fluorophosphate (DFP)**: A nerve agent that inhibits [[serine proteases]] such as acetylcholinesterase.

**Clinical Antidote Note:** 
Heavy metals often act as non-competitive irreversible inhibitors by targeting sulfhydryl (-SH) groups on enzymes. [[Dimercaprol]] (also known as British Anti-Lewisite or BAL) is an effective antidote because it provides competing -SH groups that bind the heavy metal, sparing the enzyme and restoring its function.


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

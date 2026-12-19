---
status: pending
tags: []
subject: Biochemistry
topic: Biological Oxidation
up: 252
---
### Anaerobic Dehydrogenases

Anaerobic dehydrogenases are a critical subgroup of [[oxidoreductases]], the class of enzymes responsible for catalyzing biological oxidation and reduction reactions in the body. 

Unlike their aerobic counterparts, anaerobic dehydrogenases **cannot react directly with molecular oxygen ($O_2$)**. Instead, they rely on intermediate electron acceptors to carry out the oxidation of their respective substrates. 

#### Key Characteristics
*   **Mechanism of Action:** They transfer hydrogen atoms or electrons from a substrate directly to an intermediate electron acceptor (such as NAD+, NADP+, or flavoproteins). 
*   **Link to the ETC:** The newly reduced intermediate carriers (e.g., $NADH$, $FADH_2$) subsequently transfer these electrons to other acceptors in the [[electron transport chain]] (ETC) for the eventual generation of [[adenosine triphosphate]] (ATP).
*   **No Peroxide Formation:** Because they do not interact directly with oxygen, they **never produce [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] ($H_2O_2$)** as a byproduct. Instead, they yield reduced coenzymes like $NADH + H^+$ or $FpH_2$.

> [!warning] Diagram Alert
> Flowchart illustrating the transfer of electrons from a substrate to an intermediate electron acceptor (NAD+/FAD) and subsequently to the electron transport chain without direct interaction with molecular oxygen

---

### Classification of Anaerobic Dehydrogenases

Based on the specific coenzyme they utilize, anaerobic dehydrogenases are divided into two main categories:

#### 1. Pyridine-Linked Dehydrogenases
These enzymes oxidize their substrates by transferring a hydride ion ($H^-$) to the pyridine-based coenzymes NAD+ or NADP+. The second hydrogen atom removed from the substrate is released into the surrounding medium as a free proton ($H^+$). The reaction then continues as $NADH$ or $NADPH$ donates electrons to the next enzyme in the chain. 

**A. $NAD^+$-Dependent Dehydrogenases:**
*   **Carbohydrate Metabolism:** Glyceraldehyde 3-phosphate dehydrogenase, [[Lactate dehydrogenase]], [[Pyruvate dehydrogenase complex]], and alpha-ketoglutarate dehydrogenase complex.
*   **Lipid Metabolism:** beta-Hydroxy acyl CoA dehydrogenase, beta-Hydroxybutyrate dehydrogenase, and Alcohol dehydrogenase.
*   **Protein/Amino Acid Metabolism:** Branched chain alpha-keto acid dehydrogenase, Glutamate dehydrogenase, and [[Isocitrate dehydrogenase]].

**B. $NADP^+$-Dependent Dehydrogenases:**
*   Glucose 6-phosphate dehydrogenase (key enzyme in the [[Energetics of HMP Shunt Pathway|HMP shunt]]).
*   Malic enzyme.

#### 2. Flavin-Linked Anaerobic Dehydrogenases
These enzymes utilize flavin adenine dinucleotide ($FAD$) or flavin mononucleotide ($FMN$) as their prosthetic groups to accept hydrogen/electrons.

**A. $FAD$-Linked Enzymes:**
*   Succinate dehydrogenase (an integral part of both the [[Citric Acid Cycle|TCA cycle]] and Complex II of the ETC).
*   Acyl-CoA dehydrogenase.
*   Diaphorase.

**B. $FMN$-Linked Enzymes:**
*   NADP-Cytochrome c reductase.

---

### Comparison: Anaerobic vs. Aerobic Dehydrogenases

Understanding the difference between the two classes of dehydrogenases is highly tested in examinations.

| Feature | Anaerobic dehydrogenases | [[Aerobic dehydrogenases]] |
| :--- | :--- | :--- |
| **Direct reaction with $O_2$** | Cannot react directly with molecular $O_2$. | Can react directly with molecular $O_2$. |
| **Electron/Hydrogen Transfer** | Transfers electrons to $NAD^+$, $NADP^+$, or flavoproteins ($Fp$), which are then oxidized in the electron transport chain. | Transfers hydrogen/electrons to flavoproteins ($Fp$), which are auto-oxidizable. |
| **End Products** | Produces $NADH + H^+$ or $FpH_2$. | Produces hydrogen peroxide ($H_2O_2$), which must be catabolized by [[catalase]]. |

---

### Mnemonic for Anaerobic Dehydrogenases
To remember the core concept of anaerobic dehydrogenases, remember:
**"NAD Can't Oxygenate Directly"**
*   **N**AD/**N**ADP/F**A**D are the coenzymes used.
*   **C**annot **O**xygenate **D**irectly (Cannot react directly with $O_2$, no $H_2O_2$ produced).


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

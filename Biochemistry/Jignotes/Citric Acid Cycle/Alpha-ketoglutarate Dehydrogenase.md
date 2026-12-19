---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 238
---

# Alpha-ketoglutarate Dehydrogenase

### Alpha-ketoglutarate Dehydrogenase Complex

The `alpha-ketoglutarate dehydrogenase complex` is a crucial, highly regulated [[multienzyme complex]] within the `Citric Acid Cycle` (TCA cycle) that catalyzes the conversion of a 5-carbon intermediate into a 4-carbon high-energy thioester.

#### Reaction Overview

- **Substrate**: `Alpha-ketoglutarate (5C)
- **Product**: `Succinyl-CoA (4C)
- **Reaction Type**: `Oxidative decarboxylation
- **Byproducts**: [[Carbon Dioxide Transport in Blood|Carbon dioxide]] ($CO_2$) and [[NADH]]
- **Reversibility**: It is a physiologically **unidirectional** (irreversible) step.
- **Cycle position**: This represents the _second_ `oxidative decarboxylation` step in the `Citric Acid Cycle`.

> [!warning] Diagram Alert
> Flowchart illustrating the oxidative decarboxylation of alpha-ketoglutarate to succinyl-CoA, showing the entry of NAD+ and CoA-SH, and the exit of NADH, H+, and CO2

#### Structural Composition

The enzyme functions as a massive `multienzyme complex` associated with the [[ATP Synthase|inner mitochondrial membrane]].

- It is structurally and mechanistically highly analogous to the [[Pyruvate dehydrogenase complex]] (PDH).
- The first two enzyme activities are similar to the corresponding components of the `Pyruvate dehydrogenase complex`, while the third enzyme (dihydrolipoyl dehydrogenase) is exactly the same in both complexes.

#### Coenzymes Required

Because of its structural similarity to the `Pyruvate dehydrogenase complex`, the `alpha-ketoglutarate dehydrogenase complex` requires the exact same five coenzymes for its catalytic activity.

| Coenzyme / Cofactor              | Vitamin Precursor                             | Function / Note                                                        |
| :------------------------------- | :-------------------------------------------- | :--------------------------------------------------------------------- |
| **Thiamine Pyrophosphate (TPP)** | [[Vitamin B1]] (Thiamine)                     | Acts as a coenzyme for the decarboxylation step.                       |
| **Lipoamide / Lipoic acid**      | Not a true vitamin (synthesized endogenously) | Required for the oxidative transfer of the intermediate.               |
| **Coenzyme A (CoA-SH)**          | [[Vitamin B5]] (Pantothenic acid)             | Attaches to the active carboxylic acid residue to form `Succinyl-CoA`. |
| **FAD**                          | [[Vitamin B2]] (Riboflavin)                   | Acts as an electron acceptor.                                          |
| **NAD+**                         | [[Vitamin B3]] (Niacin)                       | Final electron acceptor; gets reduced to `NADH`.                       |

> **Mnemonic for the 5 Coenzymes:**
> **T**ender **L**oving **C**are **F**or **N**ancy
>
> - **T** = **T**PP
> - **L** = **L**ipoate
> - **C** = **C**oA
> - **F** = **F**AD
> - **N** = **N**AD+

#### Energetics

- The reaction generates **1 molecule of `NADH`**.
- When this `NADH` is oxidized through the [[Electron transport chain]] (ETC), it yields **2.5 ATPs** (or 3 ATPs based on older bioenergetic calculations).

#### Regulation of the Enzyme Complex

Unlike the `Pyruvate dehydrogenase complex`, the `alpha-ketoglutarate dehydrogenase complex` is _not_ regulated by a protein-kinase-mediated phosphorylation/dephosphorylation mechanism. It is primarily controlled by allosteric effectors:

- **Allosteric Inhibitors (High Energy Signals)**:
  - [[Adenosine Triphosphate|ATP]] and `GTP
  - `NADH`
  - `Succinyl-CoA` (Feedback inhibition by product)
- **Allosteric Activators**:
  - [[Calcium|Calcium ions]] ($Ca^{2+}$) activate the complex in certain tissues like `skeletal muscle. This stimulation by $Ca^{2+}$ ensures that tension development during [[Mechanism of Skeletal Muscle Contraction\|muscle contraction]] is tightly integrated with `ATP production.
  - High levels of `Adenosine Diphosphate and `NAD+`signal a low energy state and broadly stimulate the`Citric Acid Cycle`.

#### Clinical and Applied Biochemistry

- **Arsenite Poisoning**:
  - `Arsenite is a potent non-competitive inhibitor of the `alpha-ketoglutarate dehydrogenase complex`.
  - It binds to the `lipoic acid` (lipoamide) cofactor, stalling the `Citric Acid Cycle` and severely impairing `cellular respiration and [[Glycogen Storage|energy production]].
- **Thiamine Deficiency**:
  - Conditions like Beriberi, `Wernicke-Korsakoff syndrome, or `chronic alcoholism lead to a deficiency in `Thiamine Pyrophosphate`.
  - Since the enzyme strictly requires TPP, its activity is markedly decreased.
  - This causes a reduction in `ATP production`, heavily impairing function in tissues with high metabolic demand, particularly the [[Central Nervous System]].
  - _Diagnostic Lab Finding_: Patients will display elevated blood levels of `alpha-ketoglutarate` and [[pyruvate]] after a carbohydrate-rich meal.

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

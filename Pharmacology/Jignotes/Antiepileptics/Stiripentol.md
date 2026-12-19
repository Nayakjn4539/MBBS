---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 428
---

# Stiripentol

**Stiripentol** is a specialized antiepileptic drug (ASD) utilized in the management of specific, severe seizure disorders.

#### Mechanism of Action
*   **GABAA Receptor Modulation:** Stiripentol acts as a positive allosteric modulator at the GABAA receptors. By interacting with these receptors, it enhances the inhibitory effects of [[gamma-aminobutyric acid]] in the [[central nervous system]], thereby raising the seizure threshold and suppressing epileptic discharges.

#### Therapeutic Uses
*   **Dravet Syndrome:** The primary clinical application for stiripentol is the treatment of Dravet syndrome, which is a severe myoclonic epilepsy of infancy. It is typically used as an adjunctive therapy when seizures remain inadequately controlled by other antiepileptic agents.

#### Pharmacokinetics and Drug Interactions
*   **[[Cytochrome P450]] Inhibition:** A defining and clinically crucial characteristic of stiripentol is its extensive interaction with the hepatic cytochrome P450 enzyme system. It acts as a potent inhibitor of various CYP-mediated metabolic pathways in humans.
*   **Clinical Implication:** Because it inhibits these enzymes, stiripentol can significantly alter the metabolism and increase the plasma concentrations of other co-administered antiepileptic drugs. This pharmacokinetic interaction requires careful therapeutic drug monitoring and dose adjustments to avoid toxicity.

> [!warning] Diagram Alert
> flowchart showing the dual action of stiripentol acting on GABAA receptors to increase CNS inhibition and acting on liver CYP450 enzymes to inhibit metabolism of co-administered AEDs

#### Summary Table

| Feature | Description |
| :--- | :--- |
| **Class** | Antiepileptic drug / Antiseizure medication |
| **Target Receptor** | GABAA receptors (Positive allosteric modulator) |
| **Primary Indication** | Dravet syndrome |
| **Major Interaction** | Potent inhibitor of cytochrome P450 enzymes |

#### Mnemonic to Remember Stiripentol
**S.T.I.R.**
*   **S** - **S**evere myoclonic epilepsy in infancy (Dravet syndrome)
*   **T** - **T**hickens the inhibitory tone via GABAA receptors
*   **I** - **I**nhibits cytochrome P450 enzymes
*   **R** - **R**equires dose adjustment of other antiepileptic drugs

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

---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 820
---

# Receptor Down-regulation

### Receptor Down-regulation in Hormone Physiology

Receptor down-regulation is a critical negative feedback mechanism by which target cells decrease their responsiveness to a specific Functional Organization Of The Human Body And Control Of Internal Environment or [[Neurotransmitter Exocytosis\|neurotransmitter]] following prolonged, high-level exposure. This physiological adaptation prevents overstimulation of the target tissue and helps maintain overall cellular Functional Organization Of The Human Body And Control Of Internal Environment. 

> [!warning] Diagram Alert
> flowchart illustrating the cellular mechanisms of receptor down regulation including receptor internalization degradation and decreased receptor synthesis

#### Cellular Mechanisms of Down-regulation
When a cell is continuously exposed to an excess of an agonist (like a hormone), it actively reduces its sensitivity to that signal. This reduction in sensitivity (also called desensitization) is achieved through several cellular mechanisms:

*   **Receptor Internalization (Endocytosis):** The [[cell membrane]] invaginates and engulfs the receptor-ligand complexes, pulling them into the intracellular compartment. For example, prolonged exposure to muscarinic agonists causes a decrease in [[muscarinic receptors]] via internalization.
*   **Receptor Degradation:** Once internalized, the receptors may fuse with [[lysosomes]] and undergo enzymatic destruction rather than being recycled back to the cell surface.
*   **Decreased Receptor Synthesis:** High intracellular signaling may inhibit the gene transcription or translation processes responsible for producing new receptor proteins.
*   **Receptor Uncoupling (Inactivation):** The receptor remains on the surface but is chemically modified (e.g., via phosphorylation), which uncouples it from its [[G Proteins|G-proteins]] or internal second messenger pathways.

***Mnemonic to remember mechanisms of Down-regulation:***
**I D**on't **S**ee **I**t!
*   **I**nternalization
*   **D**egradation
*   **S**ynthesis decrease
*   **I**nactivation

#### Clinical Application: [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]
The physiological impact of down-regulation is perfectly illustrated by pheochromocytoma, a tumor of the [[adrenal medulla]] that hypersecretes [[catecholamines]] (like [[norepinephrine]] and [[epinephrine]]).

*   **The Pathophysiology:** Chronic hypersecretion of catecholamines constantly bombards the [[adrenergic receptors]] on peripheral blood vessels.
*   **The Down-regulation Effect:** In an attempt to adapt, the postsynaptic tissues drastically decrease the number of their adrenergic receptors (down-regulation).
*   **The Clinical Consequence (Orthostatic Hypotension):** Despite having extremely high circulating levels of catecholamines (which typically cause [[Systemic hypertension|hypertension]]), these patients often experience profound blood pressure drops upon standing. This paradoxical orthostatic hypotension occurs because the down-regulated receptors are unable to mount a sufficient vasoconstrictive response during a normal [[baroreceptor reflex]] when shifting to an upright posture.

#### Comparison: Down-regulation vs. Up-regulation

To fully understand down-regulation, it is helpful to contrast it with its physiological opposite, [[receptor up-regulation]]. 

| Feature | Down-regulation | Up-regulation |
| :--- | :--- | :--- |
| **Stimulus** | Prolonged exposure to high levels of a hormone/ligand. | Absence or chronically low levels of a hormone/ligand. |
| **Receptor Density** | Decreased number of active receptors on the cell membrane. | Increased number of active receptors on the cell membrane. |
| **Cellular Sensitivity** | Decreased sensitivity to the hormone (desensitization). | Increased sensitivity to the hormone ([[hypersensitivity]]). |
| **Classic Example** | Blunted baroreceptor response in pheochromocytoma. | Denervation hypersensitivity following nerve injury. |

*Note on Denervation Hypersensitivity:* When a nerve is damaged and the target tissue is deprived of its normal neurotransmitter input, the tissue compensates by vastly increasing the number and sensitivity of its receptors, illustrating classic up-regulation.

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

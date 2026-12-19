---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 907
---

# Catecholamine Synthesis

### Overview of Adrenal Medullary Secretions
The [[Adrenal Medulla]] comprises the inner 10% to 20% of the Adrenal gland. It develops from neuroectodermal tissue and functions as a modified sympathetic ganglion. The tissue consists of clumps and strands of Chromaffin cells that act as neuroendocrine cells, secreting [[Catecholamines]] directly into the bloodstream rather than into a synaptic cleft.

**Hormonal Proportions (in Humans):**
*   **[[Epinephrine]] (Adrenaline):** 80–85%
*   **[[Norepinephrine]] (Noradrenaline):** 10–20%
*   **[[Dopamine Precursor - Levodopa|Dopamine]]:** 1–3%

### Pathway of Catecholamine Synthesis
Catecholamines are synthesized from the amino acid [[Tyrosine]], which can also be formed from dietary [[Phenylalanine]] via [[Phenylalanine hydroxylase]] in the liver. Tyrosine is transported into the catecholamine-secreting neurons via a Na+-dependent carrier. The synthesis follows a strict enzymatic sequence:

> [!warning] Diagram Alert
> flowchart showing the stepwise enzymatic conversion of tyrosine to epinephrine, including enzymes and subcellular locations

**1. Hydroxylation of Tyrosine (Rate-Limiting Step)**
*   **Reaction:** Tyrosine $\rightarrow$ Dihydroxyphenylalanine (DOPA)
*   **Enzyme:** Tyrosine hydroxylase
*   **Location:** Cytoplasm 

**2. Decarboxylation of DOPA**
*   **Reaction:** DOPA $\rightarrow$ Dopamine
*   **Enzyme:** Amino acid decarboxylase (also known as Dopa decarboxylase)
*   **Location:** Cytoplasm

**3. Transport and Hydroxylation of Dopamine**
*   Dopamine is actively transported from the cytoplasm into the secretory granules (vesicles) by the vesicular monoamine transporter (VMAT).
*   **Reaction:** Dopamine $\rightarrow$ Norepinephrine
*   **Enzyme:** Dopamine-beta-hydroxylase 
*   **Location:** Inside the secretory granules

**4. Methylation of Norepinephrine**
*   Norepinephrine diffuses out of the granule and back into the cytoplasm for the final conversion.
*   **Reaction:** Norepinephrine $\rightarrow$ Epinephrine
*   **Enzyme:** [[Phenylethanolamine-N-methyltransferase]] (PNMT)
*   **Location:** Cytoplasm

**5. Storage of Epinephrine**
*   The newly synthesized Epinephrine is transported back into the secretory granules for storage until a physiological trigger initiates release.

*Mnemonic for the synthesis sequence:* "**T**yrosine **D**ecides **D**opamine's **N**ext **E**nvironment" 
(**T**yrosine $\rightarrow$ **D**OPA $\rightarrow$ **D**opamine $\rightarrow$ **N**orepinephrine $\rightarrow$ **E**pinephrine)

### Enzymes, Locations, and Regulators
| Substrate | Enzyme | Subcellular Location | Primary Stimulator / Inducer |
| :--- | :--- | :--- | :--- |
| **Tyrosine** | Tyrosine hydroxylase | Cytoplasm | Sympathetic stimulation |
| **DOPA** | Dopa decarboxylase | Cytoplasm | - |
| **Dopamine** | Dopamine-beta-hydroxylase | Secretory granules | Sympathetic stimulation |
| **Norepinephrine** | Phenylethanolamine-N-methyltransferase | Cytoplasm | [[Cortisol]] (Glucocorticoids) |

### Regulation of Catecholamine Synthesis
The synthesis of Catecholamines is tightly regulated by both neural and hormonal inputs:
*   **Neural Control:** Stress, hypovolemia, hypoglycemia, and trauma stimulate the [[Autonomic Nervous System|sympathetic nervous system]]. Preganglionic fibers release [[Acetylcholine]], which binds to nicotinic receptors on the Chromaffin cells. This sympathetic stimulation directly induces the activity of Tyrosine hydroxylase (the rate-limiting enzyme) and Dopamine-beta-hydroxylase.
*   **Hormonal Control (Cortisol):** The Adrenal Medulla receives a direct, rich blood supply from the [[Adrenal Cortex]] via the medullary plexus of vessels. This bathes the Chromaffin cells in highly concentrated Cortisol. High levels of Cortisol specifically induce the expression of PNMT. This mechanism explains why Epinephrine synthesis is almost entirely restricted to the Adrenal Medulla (peripheral sympathetic nerve endings lack this high cortisol exposure and therefore lack PNMT).

### Storage and Secretion
*   **Storage:** Catecholamines are highly concentrated inside dense-core secretory vesicles. They are co-packaged with [[Adenosine Triphosphate|ATP]], Chromogranin A, Neuropeptide Y, and Opioid peptides (such as Met-enkephalins and endorphins).
*   **Mechanism of Secretion:** During a stress response, the release of Acetylcholine from preganglionic fibers increases the permeability of the Chromaffin cells to Na+, causing depolarization. This depolarization induces an influx of Ca2+ through voltage-gated calcium channels. The rise in intracellular calcium triggers the exocytosis of the secretory granules, releasing the Catecholamines directly into the bloodstream to act on distant target cells.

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

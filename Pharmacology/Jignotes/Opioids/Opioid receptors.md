---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 542
---

# Opioid Receptors

## Overview and Classification
Opioid receptors belong to the class A or rhodopsin family of **[[G Proteins|G protein-coupled receptors]]** (GPCRs). They mediate the pharmacological effects of both exogenous **[[opioid analgesics]]** and endogenous **opioid peptides**. 

There are three classical types of opioid receptors (sharing 55%–58% sequence homology) and one structurally related receptor:
1.  **Mu (μ) receptor**
2.  **Kappa (κ) receptor**
3.  **Delta (δ) receptor**
4.  **Nociceptin receptor** (NOPr)

## Structure of Opioid Receptors
> [!warning] Diagram Alert
> Structure of a typical G-protein coupled opioid receptor showing seven transmembrane domains, extracellular loops, and an intracellular tail

*   Like typical GPCRs, they possess **seven transmembrane domains** connected by intracellular and extracellular loops.
*   The extracellular **amino terminus** contains potential glycosylation sites.
*   The intracellular **carboxy tail** contains tyrosine and serine phosphorylation sites where **arrestins** interact, playing a role in receptor desensitization.
*   An essential, conserved **aspartate residue** is present in the transmembrane bundle, required for binding to the tertiary nitrogen atom found in all opioid drugs.

## Mechanism of Action (Transducer Mechanisms)
Opioid receptors function as inhibitory GPCRs. When an agonist binds to the receptor, it couples with inhibitory **Gi/Go proteins**, triggering a cascade of cellular events that dampen neuronal excitability:

1.  **Inhibition of Adenylyl Cyclase**: This leads to a decrease in the intracellular levels of **[[Adenylyl Cyclase-cAMP System|cAMP]]**.
2.  **Presynaptic Action**: Receptor activation closes **voltage-gated calcium channels**, decreasing calcium influx into the nerve terminal. This strongly inhibits the exocytotic release of excitatory neurotransmitters such as **glutamate** and **substance P**.
3.  **Postsynaptic Action**: Receptor activation opens **potassium channels**, increasing potassium efflux from the cell. This causes **membrane hyperpolarization**, rendering the postsynaptic neuron less likely to fire an action potential.

## Types of Opioid Receptors and Their Characteristics

### 1. Mu (μ) Receptor
The mu receptor is the primary target for most clinically used opioid analgesics (e.g., [[morphine]], [[fentanyl]]) and is responsible for both their therapeutic efficacy and their major adverse effects.
*   **Endogenous Ligands**: **Endorphins** (e.g., β-endorphin) and **Endomorphins**.
*   **Key Locations**: Dorsal horn of the spinal cord, periaqueductal gray (PAG), [[thalamus]], nucleus accumbens, [[amygdala]], cerebral cortex, and the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Subtypes and Functions**:
    *   **µ1**: Primarily mediates **supraspinal analgesia**.
    *   **µ2**: Mediates **spinal analgesia**, **respiratory depression**, **euphoria**, **physical dependence**, **miosis**, and **[[constipation]]** (decreased gastrointestinal motility).

### 2. Kappa (κ) Receptor
*   **Endogenous Ligands**: **Dynorphins** (Dynorphin A and B).
*   **Key Locations**: Dorsal horn of the spinal cord, periaqueductal gray, and Adrenal Gland.
*   **Subtypes and Functions**:
    *   **κ1**: Primarily mediates **spinal analgesia**.
    *   **κ3**: Mediates lower-ceiling **supraspinal analgesia**.
    *   **Other Actions**: Uniquely mediates **dysphoria** and **psychotomimetic effects** (e.g., hallucinations, racing thoughts), as well as **[[sedation]]** and **miosis**.

### 3. Delta (δ) Receptor
*   **Endogenous Ligands**: **Enkephalins** (Met-enkephalin and Leu-enkephalin).
*   **Key Locations**: Pontine nucleus, amygdala, olfactory bulbs, cerebral cortex, and the myenteric plexus.
*   **Functions**: Mediates **spinal analgesia**, affective behaviors, **proconvulsant action**, and reduced gastrointestinal motility.

### 4. Nociceptin Receptor (NOPr)
*   **Endogenous Ligand**: **Nociceptin/orphanin FQ**.
*   While structurally similar to classical opioid receptors, it has distinct pharmacology and does not bind typical opioid drugs.

## Summary of Receptor Actions

| Receptor Type | Endogenous Ligands | Major Pharmacological Actions |
| :--- | :--- | :--- |
| **Mu (μ) receptor** | Endorphins, Endomorphins | [[Analgesia]] (supraspinal and spinal), respiratory depression, euphoria, sedation, miosis, constipation, dependence |
| **Kappa (κ) receptor** | Dynorphins | Analgesia (mostly spinal), dysphoria, psychotomimetic effects, sedation, miosis |
| **Delta (δ) receptor** | Enkephalins | Spinal analgesia, affective behaviors, proconvulsant action, reduced GI motility |

*Mnemonic to remember Mu receptor effects:*
**MUSCARINE**
*   **M** - **Miosis**
*   **U** - **[[Urinary retention]]**
*   **S** - **Sedation**
*   **C** - **Constipation** / **[[Seizures|Convulsions]]**
*   **A** - **Analgesia**
*   **R** - **Respiratory depression**
*   **I** - **Increase in muscle rigidity**
*   **N** - **No bile flow** (contraction of the sphincter of Oddi)
*   **E** - **Euphoria**

## Clinical Considerations
*   **Receptor Desensitization and Tolerance**: Prolonged exposure to opioid agonists leads to reduced responsiveness (tolerance). This occurs partly because the phosphorylated receptor interacts with **β-arrestin**, uncoupling from the G protein and internalizing into endosomes. Note that tolerance *does not* readily develop to the miotic or constipating effects.
*   **Opioid-induced hyperalgesia**: Paradoxically, chronic opioid exposure can induce a state of increased pain sensitivity (allodynia or hyperalgesia). This phenomenon is distinct from tolerance and may involve the activation of **NMDA receptors** and other mediators.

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

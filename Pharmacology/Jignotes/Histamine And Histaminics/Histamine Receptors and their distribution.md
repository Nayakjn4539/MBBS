---
status: pending
tags: []
subject: Pharmacology
topic: Histamine And Histaminics
up: 117
---

# Histamine Receptors and their distribution

### [[Histamine#Histamine Receptors|Histamine Receptors]] Overview

[[Histamine]] exerts its diverse physiological and pharmacological effects by binding to four specific subtypes of histamine receptors: **H1, H2, H3,** and **H4**. All four of these are G-protein-coupled receptors (GPCRs) that link to different intracellular second-messenger systems. 

> [!warning] Diagram Alert
> Schematic flowchart showing a cell membrane with H1, H2, H3, and H4 receptors, their specific G-protein coupling (Gq, Gs, Gi), and their subsequent intracellular second messenger pathways (IP3/DAG, cAMP modulation)

---

### 1. H1 Receptor

*   **G-Protein Coupling:** Gq/11 protein.
*   **Second Messenger:** Activates the PLC-IP3-Ca2+ pathway, leading to increased intracellular [[calcium]] ($\uparrow$ Ca2+), and activates enzymes like protein kinase C and endothelial nitric oxide synthase.
*   **Distribution:**
    *   Smooth muscle (bronchial, intestinal, vascular).
    *   Endothelial cells of small blood vessels.
    *   [[Central nervous system]] (highly concentrated in regions controlling neuroendocrine function, behavior, and nutritional state).
    *   Sensory nerve endings.
*   **Major Functions:**
    *   **Allergy and Inflammation:** Mediates immediate hypersensitivity reactions, including [[urticaria]], bronchoconstriction, and [[anaphylaxis]].
    *   **Vascular Effects:** Causes vasodilation (via [[Nitric oxide]] release from endothelium) and increases capillary permeability, leading to [[edema]] and wheal formation.
    *   **Neurological Effects:** Stimulates sensory nerve endings causing pruritus (itch) and pain, and triggers the flare component of the [[triple response]].
    *   **CNS Effects:** Promotes wakefulness, arousal, and suppresses appetite.

### 2. H2 Receptor

*   **G-Protein Coupling:** Gs protein.
*   **Second Messenger:** Stimulates adenylyl cyclase, leading to an increase in intracellular [[cyclic AMP]] ($\uparrow$ cAMP) and activation of protein kinase A.
*   **Distribution:**
    *   Gastric parietal cells.
    *   [[Cardiac muscle]].
    *   Vascular smooth muscle.
    *   Mast cells and Central nervous system.
*   **Major Functions:**
    *   **Gastrointestinal:** Potently stimulates gastric acid secretion from [[parietal cells]]. 
    *   **Cardiovascular:** Increases the force of contraction (positive inotropic effect) and heart rate (positive chronotropic effect), and causes relaxation of vascular smooth muscle.
    *   **CNS Effects:** Involved in neuronal physiology and synaptic plasticity.

### 3. H3 Receptor

*   **G-Protein Coupling:** Gi/o protein.
*   **Second Messenger:** Inhibits adenylyl cyclase ($\downarrow$ cAMP), activates [[Insulin|MAP kinase]], and modulates voltage-gated calcium channels.
*   **Distribution:**
    *   Expressed mainly in the Central nervous system (prominently in the [[basal ganglia]], [[hippocampus]], and cerebral cortex).
    *   Functions pre- and postsynaptically on neurons.
*   **Major Functions:**
    *   Acts as presynaptic autoreceptors on histaminergic neurons to inhibit histamine synthesis and release.
    *   Acts as heteroreceptors on non-histaminergic neurons to inhibit the release of other neurotransmitters (e.g., [[serotonin]], [[norepinephrine]], [[Dopamine Precursor - Levodopa\|dopamine]], [[acetylcholine]], and [[Gamma-Aminobutyric Acid|GABA]]).
    *   Agonism promotes sleep, while antagonism promotes wakefulness.

### 4. H4 Receptor

*   **G-Protein Coupling:** Gi/o protein.
*   **Second Messenger:** Inhibits adenylyl cyclase ($\downarrow$ cAMP) and increases intracellular calcium ($\uparrow$ Ca2+).
*   **Distribution:**
    *   Primarily found on cells of hematopoietic origin (e.g., [[Neutrophil Structure and Function|eosinophils]], [[dendritic cells]], mast cells, [[monocytes]], [[basophils]], and [[T cells]]).
    *   Also detected in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], dermal fibroblasts, primary sensory afferent neurons, and the CNS.
*   **Major Functions:**
    *   Regulates immune responses by inducing cellular shape change, chemotaxis, and cytokine secretion.
    *   Upregulates adhesion molecules.
    *   Heavily implicated in the pathogenesis of allergic inflammation, [[asthma]], [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], and [[atopic dermatitis]].

---

### Summary Table: Features of Histamine Receptors

| Feature | H1 Receptor | H2 Receptor | H3 Receptor | H4 Receptor |
| :--- | :--- | :--- | :--- | :--- |
| **G-protein** | Gq/11 protein | Gs protein | Gi/o protein | Gi/o protein |
| **Second Messenger** | $\uparrow$ IP3, $\uparrow$ DAG, $\uparrow$ Ca2+ | $\uparrow$ cAMP | $\downarrow$ cAMP | $\downarrow$ cAMP, $\uparrow$ Ca2+ |
| **Primary Location** | Smooth muscle, Endothelium, CNS | Gastric parietal cells, [[Heart]] | CNS neurons | Immune cells |
| **Key Clinical Role** | Allergy, Anaphylaxis, Wakefulness | Gastric acid secretion | Neurotransmitter modulation | Chemotaxis, Inflammation |
| **Representative Agonist** | 2-Methylhistamine | Amthamine | (R)-$\alpha$-Methylhistamine | 4-Methylhistamine |

---

### 💡 Mnemonics for Quick Recall

**1. Remembering the G-Proteins:**
* **Q**ueens **S**ing **I**n **I**ndia 
  * H1 = G**q**
  * H2 = G**s**
  * H3 = G**i**
  * H4 = G**i**

**2. Remembering the Primary Locations/Functions (The "1-2-3-4" Rule):**
* **1** = **1st** line of defense (Skin/Nose/Allergies & Smooth muscle).
* **2** = **2** meals a day (Stomach/Acid secretion).
* **3** = **3** pounds of brain (CNS/Autoreceptors).
* **4** = **4** types of immune cells (Eosinophils, Mast cells, T-cells, Basophils).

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

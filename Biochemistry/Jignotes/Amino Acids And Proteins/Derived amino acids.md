---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 59
---

### Derived Amino Acids

Derived amino acids are unique amino acid structures that are not directly coded by the standard [[genetic code]] during translation (with a few exceptions). Instead, they are typically formed through the enzymatic modification of standard amino acids or exist as independent metabolic intermediates. 

They are broadly classified into two major categories:
1. **Derived Amino Acids Found in Proteins** (formed via post-translational modification)
2. **Derived Amino Acids Not Found in Proteins** (free-floating metabolic intermediates or derivatives)

> [!warning] Diagram Alert
> Flowchart classifying Derived Amino Acids into "Found in Proteins" (e.g., Hydroxyproline, Cystine) and "Not Found in Proteins" (e.g., Ornithine, GABA) with their respective examples

---

### 1. Derived Amino Acids Found in Proteins
These amino acids are incorporated into a polypeptide chain as standard amino acids and subsequently undergo post-translational modification (such as hydroxylation, carboxylation, or methylation) to acquire their final functional form.

| Derived Amino Acid | Precursor Amino Acid | Location / Function | Clinical / Biochemical Significance |
| :--- | :--- | :--- | :--- |
| **4-Hydroxyproline** & **5-Hydroxylysine** | [[Proline]] & [[Lysine]] | Found abundantly in [[Alveolar-Capillary Membrane\|collagen]]. Essential for stabilizing the triple-helix structure. | The hydroxylation reaction requires [[Vitamin C]] (ascorbic acid). Deficiency leads to unstable collagen, resulting in [[Scurvy]]. |
| **Gamma-carboxyglutamate** | [[Glutamic acid]] | Found in clotting factors (Factors II, VII, IX, X) and proteins like [[Physiology of Bone Formation and Remodeling\|Osteocalcin]]. Binds [[Calcium\|Calcium ions]]. | The carboxylation reaction requires [[Vitamin K]]. Deficiency leads to bleeding diathesis. |
| **Cystine** | [[Cysteine]] | Found in proteins requiring structural stability (e.g., [[Insulin]], [[Immunoglobulins]], Keratin). | Formed by the covalent linkage of two cysteine residues via a disulfide bond. |
| **Desmosine** & **Isodesmosine** | Lysine | Found in elastin fibers (e.g., in blood vessels, lungs, skin). | Forms extensive covalent cross-links that give elastin its rubber-like stretchability. |
| **Methyllysine** | Lysine | Found in [[myosin]] (a contractile protein in muscle). | Contributes to the structural and functional properties of muscle fibers. |

---

### 2. Derived Amino Acids Not Found in Proteins (Non-Protein Amino Acids)
These are free-floating amino acids that never enter polypeptide chains. They are either vital intermediates in major metabolic pathways (like the [[Urea cycle]]) or serve specialized physiological roles such as neurotransmitters and Functional Organization Of The Human Body And Control Of Internal Environment.

#### A. Intermediates of Metabolic Pathways
| Non-Protein Amino Acid | Metabolic Pathway / Role | Biochemical Significance |
| :--- | :--- | :--- |
| **Ornithine**, **Citrulline**, **Argininosuccinate** | Intermediates of the Urea cycle. | Help in the detoxification of highly toxic [[ammonia]] into excretable urea. |
| **[[One-Carbon Metabolism\|Homocysteine]]** | Intermediate in methionine metabolism and the activated methyl cycle. | Elevated plasma levels (hyperhomocysteinemia) act as a major risk factor for [[cardiovascular diseases]] and [[thrombosis]]. |
| **Homoserine** | Intermediate in the metabolism of [[threonine]], aspartate, and [[methionine]]. | - |

> **Mnemonic for Urea Cycle Intermediates (Non-protein amino acids):**
> **O**range **C**oloured **A**pples 
> (**O**rnithine, **C**itrulline, **A**rgininosuccinate)

#### B. Physiological Mediators & Neurotransmitters
Several critical signaling molecules are formed by the decarboxylation or modification of standard amino acids:
*   **[[Gamma-aminobutyric acid]] (GABA):** Formed by the decarboxylation of Glutamate. It is the primary inhibitory [[Neurotransmitter Exocytosis\|neurotransmitter]] in the central nervous system.
*   **[[Histamine]]:** Formed by the decarboxylation of [[Histidine]]. A major mediator of allergic reactions and gastric acid secretion.
*   **[[Thyroxine]] (T4) & [[Triiodothyronine]] (T3):** Iodine-containing [[thyroid hormones]] derived from [[Tyrosine]].
*   **[[Infant Feeding and Breastfeeding|Taurine]]:** Formed by the metabolism of Cysteine. Important for the conjugation of bile acids (e.g., forming taurocholic acid).
*   **[[Dopamine Precursor - Levodopa|Dopamine]], [[Epinephrine]], [[Norepinephrine]]:** [[Catecholamines]] derived from Tyrosine. Function as major neurotransmitters and hormones.
*   **[[Serotonin]] & [[Melatonin]]:** Derived from the aromatic amino acid [[Tryptophan]].

---

### 3. Non-Standard Amino Acids Used as Drugs
Certain derived or synthetic amino acids are utilized therapeutically in clinical medicine:

*   **[[D-Penicillamine]]:** A metabolite of penicillin used as a chelating agent in the treatment of [[Wilson's disease]] (to effectively chelate excess [[copper]]) and [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]].
*   **N-Acetylcysteine (NAC):** Used as a mucolytic, an antioxidant, and as the specific antidote for [[Acetaminophen|acetaminophen toxicity]] (paracetamol poisoning).
*   **[[Gabapentin]]:** A derivative of GABA (gamma-aminobutyrate linked to cyclohexane) used extensively as an anticonvulsant and for neuropathic pain.
*   **Azaserine:** Acts as an anticancer agent.
*   **[[Cycloserine]]:** Used as a second-line antituberculosis drug.

---

### 4. Special Exceptions: The 21st and 22nd Amino Acids
Although technically incorporated during translation (co-translationally) rather than being true post-translational derived amino acids, these are highly specialized and often discussed alongside nonstandard amino acids:
*   **[[Selenocysteine]] (The 21st Amino Acid):** Contains a [[selenium]] atom instead of sulfur. Coded by the stop codon **UGA** via a special recoding mechanism (requiring a SECIS element). Found in critical antioxidant enzymes like Glutathione peroxidase and Thioredoxin reductase.
*   **Pyrrolysine (The 22nd Amino Acid):** Coded by the stop codon **UAG**. Found primarily in certain methanogenic archaea and bacteria.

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

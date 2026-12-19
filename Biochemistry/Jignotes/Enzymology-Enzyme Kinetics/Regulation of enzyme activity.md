---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 124
---
### Regulation of Enzyme Activity

The regulation of enzyme activity is essential for maintaining cellular economy and metabolic homeostasis. The living system continuously adjusts the rate of biochemical reactions to meet the body's physiological demands. Regulation is achieved broadly through two mechanisms: long-term control of enzyme quantity and short-term control of enzyme quality (catalytic activity).

---

#### 1. Control of Enzyme Quantity (Long-Term Regulation)
This mechanism regulates the absolute number of enzyme molecules present in the cell. It involves changes at the genetic level and takes hours to days to manifest.

**A. Control of Enzyme Synthesis ([[Induction]] and [[Repression]])**
*   **Constitutive Enzymes (House-keeping enzymes):** Levels remain constant and are not regulated by the body's metabolic state.
*   **Adaptive Enzymes:** Synthesis fluctuates based on the body's needs.
    *   **Enzyme Induction:** Increased synthesis of an enzyme at the gene level, usually mediated by hormones or metabolites.
        *   *Examples:* [[Insulin]] induces the synthesis of glycolytic enzymes such as [[Glycolysis|Glucokinase]], [[Phosphofructokinase]], and Pyruvate kinase. [[Cortisol]] induces Pyruvate carboxylase and Tryptophan oxygenase.
    *   **Enzyme Repression:** Decreased synthesis of an enzyme.
        *   *Examples:* Excess dietary [[Cholesterol]] represses the synthesis of [[HMG-CoA reductase|HMG CoA reductase]]. High levels of [[Heme]] repress [[ALA synthase]] to prevent accumulation of porphyrin intermediates. Adequate [[Glucose]] represses the synthesis of Pyruvate carboxylase.

**B. Control of Enzyme Degradation**
*   Proteins and enzymes undergo continuous turnover. Short-lived or defective proteins are targeted for destruction via the **[[Ubiquitin-Proteasome pathway]]**.
*   In this ATP-dependent process, proteins are tagged with [[Ubiquitin]] and subsequently degraded by a [[Proteasome]] complex.
*   *Clinical Correlation:* Dysfunction in this degradation pathway leads to the accumulation of misfolded proteins, playing a role in neurodegenerative conditions like [[Alzheimer's disease]] and [[Parkinson's disease]].

---

#### 2. Control of Enzyme Quality / Catalytic Activity (Short-Term Regulation)
This mechanism modulates the activity of existing enzyme molecules and operates on a minute-to-minute or second-to-second basis.

**A. Covalent Modification**
Enzyme activity is regulated by the addition or removal of functional groups through covalent bonds.

*   **Irreversible Covalent Modification ([[Serine Proteases#Zymogen Activation|Zymogen Activation]]):**
    *   Enzymes are synthesized as inactive precursors (Zymogens or Proenzymes) to protect the tissues of origin from autodigestion.
    *   Activated by the selective proteolytic cleavage of peptide bonds.
    *   *Examples:* Trypsinogen is cleaved to active [[Trypsin]]. Activation of [[Clotting factors]] in the coagulation cascade.
*   **Reversible Covalent Modification:**
    *   **Phosphorylation/Dephosphorylation:** The most common and versatile mechanism. It is heavily dictated by the **Insulin/Glucagon ratio**.
        *   **[[Glucagon]]** (fasting state) increases cAMP, activating Protein kinase A, which *phosphorylates* regulatory enzymes.
        *   **Insulin** (well-fed state) activates Phosphoprotein phosphatase, which *dephosphorylates* regulatory enzymes.
    *   **ADP Ribosylation:** Addition of ADP-ribose from NAD+. *Example:* Cholera toxin and Pertussis toxin act via the ADP-ribosylation of [[G Proteins|G-proteins]]. 

| Enzyme | Active State | Pathway Promoted | 
| :--- | :--- | :--- | 
| **[[Glycogen phosphorylase]]** | Phosphorylated | [[Glycogenolysis]] (Breakdown) |
| **Hormone sensitive lipase** | Phosphorylated | [[Lipolysis]] (Breakdown) |
| **[[Glycogen synthase]]** | Dephosphorylated | [[Glycogenesis]] (Synthesis) |
| **[[Acetyl-CoA carboxylase]]** | Dephosphorylated | Fatty acid synthesis (Synthesis) |
| **HMG CoA reductase** | Dephosphorylated | [[Cholesterol synthesis]] (Synthesis) |
| **Pyruvate dehydrogenase** | Dephosphorylated | Link reaction to [[Citric Acid Cycle\|TCA cycle]] |
| **Pyruvate kinase** | Dephosphorylated | Glycolysis |

> **Mnemonic:** **"P"**hosphorylation usually **P**romotes **P**arting (Breakdown/Catabolism like Glycogenolysis and Lipolysis), while Dephosphorylation builds things up (Anabolism like Glycogenesis and Lipid synthesis).

**B. [[Allosteric Regulation]]**
*   **[[Allosteric enzymes]]** contain a specialized regulatory site (the **Allosteric site**) distinct from the **Catalytic site** (Active site).
*   Binding of a modifier/effector to the allosteric site induces a conformational change that alters the enzyme's affinity for its substrate.
    *   **Positive modifiers (Activators):** Increase enzyme affinity for the substrate.
    *   **Negative modifiers (Inhibitors):** Decrease enzyme affinity for the substrate.
*   Allosteric modifiers are *not* structural analogs of the substrate.
*   These enzymes are typically multi-subunit and exhibit **[[Cooperative binding]]**, resulting in a **sigmoidal (S-shaped) curve** rather than standard Michaelis-Menten (hyperbolic) kinetics.
*   *Feedback Inhibition:* The final end-product of a metabolic pathway acts as a negative allosteric modifier on the rate-limiting enzyme of that same pathway. *Example:* Heme inhibits ALA synthase to prevent toxic accumulation of precursors.

> [!warning] Diagram Alert
> A graph showing the sigmoidal velocity curve of an allosteric enzyme shifting to the left (increased affinity) with a positive modifier and shifting to the right (decreased affinity) with a negative modifier

---

#### 3. Enzyme Stabilization
*   Enzymes undergo constant wear and tear. Specific ligands can bind to the enzyme and stabilize its active conformation, thereby preventing degradation and effectively increasing the overall catalytic activity.
*   *Examples:*
    *   **Tryptophan pyrrolase** is stabilized by its substrate, [[Tryptophan]].
    *   **Phosphofructokinase** is stabilized by [[Growth hormone]].
    *   Enzymes possessing active sulfhydryl (-SH) groups (such as Papain and Urease) are stabilized and protected from oxidation by **[[Glutathione]]**.

---

#### 4. Compartmentalization
*   The regulation of metabolic pathways is tightly controlled by restricting specific enzymes to distinct subcellular organelles (e.g., [[Mitochondria]], [[Lysosomes]], [[Cytoplasm]]).
*   This segregation prevents futile cycles (simultaneous synthesis and degradation) and provides control points since intermediates must be transported across organelle membranes via specific carrier proteins.
*   *Examples:* Key metabolic pathways like **[[Gluconeogenesis]]**, the **[[Urea cycle]]**, and **[[Heme synthesis]]** have their enzymes compartmentalized between the mitochondria and the cytoplasm. The mandatory shuttling of intermediates (e.g., Malate, Citrulline) acts as a critical regulatory bottleneck.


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

---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 818
---

# Target Cell Receptors

### Target Cell Receptors in Hormone Physiology

Hormones exert their specific effects by binding to highly specific target cell receptors. The binding of a hormone to its receptor forms a hormone-receptor complex, which triggers a cascade of intracellular events that mediate the physiological response.

#### 1. Location of Hormone Receptors
Receptors are large proteins, and each cell typically contains 2,000 to 100,000 receptors. Their location strictly depends on the chemical nature of the hormone:
*   **In or on the surface of the [[cell membrane]]**: Specific for protein, peptide, and catecholamine hormones (which are water-soluble and cannot readily cross the lipid bilayer).
*   **In the cell cytoplasm**: Specific for [[steroid hormones]] (which are highly lipid-soluble).
*   **In the cell nucleus**: Specific for [[thyroid hormones]] (e.g., [[thyroxine]] and [[triiodothyronine]]) which directly regulate genetic machinery.

> [!warning] Diagram Alert
> Schematic showing the locations of various hormone receptors including membrane-bound for peptides and amines, cytoplasmic for steroids, and nuclear for thyroid hormones

#### 2. Types of Hormone Receptors & Signaling Mechanisms

**A. G-Protein-Coupled Receptors (GPCRs)**
*   **Structure**: Seven-transmembrane spanning proteins that loop in and out of the cell membrane.
*   **Mechanism**: The cytoplasmic tail is coupled to heterotrimeric G proteins (composed of $\alpha$, $\beta$, and $\gamma$ subunits). Upon ligand binding, a conformational change causes the exchange of GDP for GTP on the $\alpha$ subunit, which dissociates and activates or inhibits downstream effector proteins (e.g., adenylyl cyclase or phospholipase C).
*   **Examples**: Receptors for [[prostaglandins]], most [[peptide hormones]], and [[catecholamines]] (e.g., $\alpha$ and $\beta$ [[adrenergic receptors]]).

**B. Enzyme-Linked Receptors**
*   **Structure**: Transmembrane proteins that pass through the membrane only once. They lack [[G Proteins|G proteins]] but contain an intracellular enzyme domain or are closely associated with an enzyme.
*   **Subtypes**:
    *   **Tyrosine Kinase Receptors**: The hormone binds to the extracellular domain, causing receptor dimerization and autophosphorylation. 
        *   *Example:* Insulin receptor (a tetramer of 2 $\alpha$ and 2 $\beta$ subunits; the $\beta$ subunits exhibit [[BCR-ABL Tyrosine Kinase Inhibitors|tyrosine kinase]] activity).
    *   **[[JAK-STAT pathway]]**: A cytokine receptor family. Binding causes activation of the associated janus kinase (JAK2), which phosphorylates STAT proteins (Signal Transducer and Activator of Transcription). 
        *   *Examples:* [[Growth hormone]], [[leptin]], and [[erythropoietin]].

**C. Ligand-Gated Ion Channels**
*   **Mechanism**: Binding of the hormone or [[Neurotransmitter Exocytosis|neurotransmitter]] (e.g., [[acetylcholine]] at [[nicotinic receptors]]) causes a conformational change that opens or closes a channel for ions like $Na^+$, $K^+$, or $Ca^{2+}$, changing the electrical state of the cell.

**D. [[Intracellular Receptors]] (Nuclear & Cytoplasmic)**
*   **Mechanism**: Lipid-soluble hormones enter the cell and bind to specific intracellular receptors. The activated hormone-receptor complex then translocates to the nucleus and binds to a specific regulatory DNA sequence called the hormone response element.
*   **Effect**: Modulates gene transcription (formation of mRNA) and subsequent protein synthesis, permanently altering cellular function.
*   **Examples**: Steroid hormones (glucocorticoids, mineralocorticoids, androgens, estrogens) and thyroid hormones.

#### 3. Major Second Messenger Systems
When hormones bind to cell membrane receptors, they cannot enter the cell. Instead, they generate intracellular signals known as [[second messengers]].

| Second Messenger System | Effector Enzyme | Key Second Messengers | Downstream Kinase / Effect | Example Hormones |
|---|---|---|---|---|
| **[[Adenylyl Cyclase-cAMP system]]** | Adenylyl cyclase | [[cyclic AMP]] (cAMP) | Activates protein kinase A | GHRH, CRH, GnRH, FSH, LH, ADH (V2), Catecholamines ($\beta$ receptors) |
| **Membrane Phospholipid-Phospholipase System** | Phospholipase C | Inositol triphosphate (IP3) and Diacylglycerol (DAG) | IP3 mobilizes $Ca^{2+}$; DAG activates protein kinase C | Catecholamines ($\alpha_1$ receptors), Oxytocin, GnRH |
| **[[Calcium-Calmodulin System]]** | Calcium channels | Intracellular $Ca^{2+}$ and [[Calmodulin]] | Activates calmodulin-dependent kinases | Muscle contraction, neurotransmitter release |

*Mnemonic for cAMP utilizing hormones*: **FLAT ChAMP** 
(**F**SH, **L**H, **A**CTH, **T**SH, **C**RH, **h**CG, **A**DH(V2 receptor), **M**SH, **P**TH)

> [!warning] Diagram Alert
> Flowchart illustrating the secondary messenger pathways focusing on Adenylyl cyclase cAMP, Phospholipase C IP3 and DAG, and the Calcium Calmodulin complex

#### 4. Regulation of Receptor Responsiveness
The responsiveness of a target cell to a hormone depends on the number of receptors and their affinity. This is dynamically regulated to maintain homeostasis:

*   **Down-regulation (Desensitization)**: A decrease in the number of active receptors in response to prolonged exposure to high concentrations of a hormone.
    *   *Mechanisms*:
        1. Inactivation of receptor molecules.
        2. Inactivation of intracellular signaling proteins.
        3. Internalization and sequestration of the receptor via [[endocytosis]].
        4. Destruction of receptors by [[lysosomes]].
        5. Decreased synthesis of new receptors.
*   **Up-regulation**: An increase in the number or affinity of receptors when hormone levels are chronically low, making the target tissue more sensitive to the hormone's stimulating effects.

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

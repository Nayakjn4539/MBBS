---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 32
---
# Mechanism of Drug Action - Receptors

### Fundamental Concepts of Receptor Pharmacology

[[Pathophysiological role of Leukotrienes#Receptors|Receptors]] are specific regulatory macromolecules (predominantly [[Protein|proteins]]) located on the cell surface or intracellularly that interact with drugs and endogenous mediators to produce a biological effect. They act as the sensing elements in the system of chemical communications that coordinate physiological functions. 

*   **Drug-Receptor Complex**: The interaction between a drug and its target receptor. Binding is usually reversible and mediated by low-energy forces (hydrogen, hydrophobic, and van der Waals bonds) or ionic bonds, though some drugs form irreversible covalent bonds.
*   **Affinity**: The tendency of a drug to bind to its receptor. It is inversely proportional to the equilibrium dissociation constant (Kd)â€”the concentration at which 50% of receptors are occupied.
*   **Efficacy (Intrinsic Activity)**: The ability of the bound drug to activate the receptor and elicit a maximal clinical response. 
*   **Potency**: The relative dose of a drug required to produce a given effect. A highly potent drug requires a lower dose to achieve its effect.

> [!warning] Diagram Alert
> Drug-receptor binding kinetics and formation of the drug-receptor complex triggering a biological response

### The Two-State Receptor Model

Receptors exist in a dynamic equilibrium between two principal conformations: an active state (**Ra state**) and an inactive state (**Ri state**). 

*   **Basal Activity**: Also known as constitutive activity, this occurs when a small proportion of receptors spontaneously exist in the Ra state, generating a response in the absence of any ligand.
*   **Agonists** selectively bind to and stabilize the Ra state.
*   **Inverse agonists** selectively bind to and stabilize the Ri state, thereby reducing basal activity.
*   **Neutral [[Mechanism of Drug Action - Receptors#Antagonists|antagonists]]** have equal affinity for both the Ra and Ri states, leaving the basal equilibrium undisturbed but preventing agonist binding.

### Receptor Ligands and Drug Actions

Drugs are classified based on their interaction with receptors and their intrinsic efficacy.

#### Agonists
Drugs that bind to a receptor and activate it to produce a response.
*   **Full agonists**: Exhibit high intrinsic efficacy and produce the maximal possible biological effect.
*   **Partial agonists**: Exhibit lower intrinsic efficacy; they produce a submaximal response even at 100% receptor occupancy and can act as antagonists in the presence of a full agonist.
*   **Inverse agonists**: Bind to the receptor and produce an effect entirely opposite to that of a conventional agonist by shifting the receptor equilibrium toward the inactive state.

#### Antagonists
Drugs that bind to the receptor but possess zero efficacy; they block the action of endogenous or exogenous agonists.
*   **Competitive antagonists**: Compete reversibly with agonists for the same orthosteric binding site. Their blockade can be overcome by increasing the concentration of the agonist.
*   **Noncompetitive antagonists**: Bind irreversibly to the orthosteric site or reversibly to an allosteric site, preventing receptor activation regardless of agonist concentration.

#### Allosteric Modulators
Drugs that bind to a distinct allosteric site (separate from the primary orthosteric site) and modify the receptor's affinity or efficacy for its primary ligand.
*   **Positive allosteric modulators (PAMs)**: Enhance receptor activation (e.g., [[benzodiazepines]] on GABAA receptors).
*   **Negative allosteric modulators (NAMs)**: Inhibit receptor activation without competing directly at the agonist site.

### The Four Major Receptor Families

Drugs primarily target four super-families of receptors, distinguished by their molecular structure and signal transduction mechanisms.

| Receptor Family | Location | Mechanism / Effector | Speed of Action | Examples |
| :--- | :--- | :--- | :--- | :--- |
| **Type 1: Ligand-gated ion channels** (Ionotropic) | Cell membrane | Opens/closes a central ion pore | Milliseconds | Nicotinic acetylcholine receptors, GABAA receptors, Glutamate receptors |
| **Type 2: [[G Proteins\|G protein-coupled receptors]]** (Metabotropic) | Cell membrane | Activates a G-protein (Gs, Gi, Gq) to modulate second messengers | Seconds to minutes | [[Muscarinic receptors]], [[Adrenergic receptors]], [[Opioid receptors]] |
| **Type 3: Kinase-linked receptors** (Enzyme-linked) | Cell membrane | Intracellular kinase domain phosphorylates proteins (e.g., JAK/STAT or MAPK pathways) | Minutes to hours | Insulin receptors, Growth factor receptors, [[Cytokine receptors]] |
| **Type 4: Nuclear receptors** (Intracellular) | Cytoplasm or Nucleus | Migrates to DNA to regulate gene transcription | Hours to days | Steroid receptors, Thyroid hormone receptors, Vitamin D receptors |

*Mnemonic to remember the speed of receptor action:* **I G**o **K**ill **N**ow
**(I)**onotropic (Milliseconds) $\rightarrow$ **(G)**PCRs (Seconds) $\rightarrow$ **(K)**inase-linked (Minutes/Hours) $\rightarrow$ **(N)**uclear (Hours/Days).

> [!warning] Diagram Alert
> General structure of the four main receptor families, depicting transmembrane domains, ligand-binding sites, and intracellular effectors

### Specific Transduction Pathways (GPCRs)
G protein-coupled receptors consist of a seven-transmembrane alpha-helical motif and signal through specific [[G Proteins|G-proteins]]:
1.  **Gs pathway**: Stimulates adenylyl cyclase, increases [[Adenylyl Cyclase-cAMP System|cAMP]], and activates protein kinase A (PKA).
2.  **Gi pathway**: Inhibits adenylyl cyclase, decreases cAMP, and can open K+ channels leading to hyperpolarization.
3.  **Gq pathway**: Activates phospholipase C, hydrolyzing PIP2 into IP3 (increases intracellular Ca2+) and DAG (activates protein kinase C).

### Receptor Regulation and Adaptation

Receptors are dynamic and their expression or sensitivity can change over time in response to continuous drug exposure.
*   **Desensitization**: A rapid, short-term reduction in response following continuous agonist exposure. Often involves receptor phosphorylation by G-protein-coupled receptor kinases (GRKs) and subsequent binding of beta-arrestin, which blocks further G-protein interaction.
*   **Down-regulation**: A long-term decrease in total receptor expression at the cell surface due to receptor internalization and degradation in lysosomes, typically triggered by prolonged agonist administration.
*   **Up-regulation**: An increase in receptor number and sensitivity, typically occurring after prolonged exposure to an antagonist or following nerve denervation (denervation supersensitivity).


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

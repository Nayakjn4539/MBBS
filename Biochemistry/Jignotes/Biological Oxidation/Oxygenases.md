---
status: pending
tags: []
subject: Biochemistry
topic: Biological Oxidation
up: 250
---
# Oxygenases

### Overview of Oxygenases

Oxygenases belong to the major class of [[oxidoreductases]], which are enzymes that catalyze biological oxidation reactions. Unlike other enzymes in this class (such as oxidases and dehydrogenases) that are primarily concerned with energy production, oxygenases are mainly involved in the synthesis and degradation of various metabolites. 

Their defining characteristic is their ability to catalyze the direct transfer and incorporation of molecular oxygen ($O_2$) into a substrate molecule. 

The catalytic process generally involves two distinct steps:
1. Molecular oxygen is bound to the enzyme at its [[active site]].
2. The bound oxygen is then reduced or transferred directly to the substrate.

Based on how the oxygen atoms are utilized, oxygenases are classified into two major subgroups: **Dioxygenases** and **Monooxygenases**.

> [!warning] Diagram Alert
> Flowchart illustrating the reaction mechanisms of Dioxygenases vs Monooxygenases, showing the exact fate of the two oxygen atoms from an O2 molecule in each pathway

---

### 1. Dioxygenases (True Oxygenases)

Dioxygenases are enzymes that catalyze the incorporation of **both atoms** of molecular oxygen ($O_2$) directly into the substrate. 

*   **General Reaction Equation:** 
    $A + O_2 \rightarrow AO_2$
*   **Key Characteristics:** No reducing equivalents (like [[NADH]] or [[NADPH]]) are needed for this class of enzymes because both oxygen atoms are consumed by the substrate itself.
*   **Important Examples in the Human Body:**
    *   **Homogentisate oxidase** (involved in the catabolism of [[tyrosine]]).
    *   **L-tryptophan pyrrolase** (also known as tryptophan dioxygenase, involved in the oxidation of [[tryptophan]]).
    *   **Carotene 15,15'-dioxygenase** (involved in the cleavage of beta-carotene).
    *   Enzymes like **cyclooxygenase** and **lipoxygenase** (involved in synthesizing [[prostaglandins]] and [[leukotrienes]] from [[arachidonic acid]]).

---

### 2. Monooxygenases (Mixed-Function Oxidases / Hydroxylases)

Monooxygenases are enzymes that incorporate **only one atom** of molecular oxygen into the substrate. The other oxygen atom is reduced to form water ($H_2O$). 

Because an hydroxyl group (-OH) is typically incorporated into the substrate, these enzymes are frequently referred to as **hydroxylases**.

*   **General Reaction Equation:**
    $A-H + O_2 + BH_2 \rightarrow A-OH + H_2O + B$
    *(Where $BH_2$ represents a cosubstrate providing reducing equivalents)*
*   **Key Characteristics:**
    *   They require two substrates: the main substrate (which accepts one oxygen atom) and a cosubstrate (which furnishes hydrogen atoms to reduce the second oxygen atom to water).
    *   The necessary reducing equivalents are predominantly donated by coenzymes such as **NADPH** or **NADH**.
*   **Important Examples in the Human Body:**
    *   **[[Phenylalanine hydroxylase]]**.
    *   **Tyrosine hydroxylase**.
    *   **Tryptophan hydroxylase**.
    *   **Cytochrome P450 monooxygenase** system.
    *   **Nitric oxide synthase**.

> **Mnemonic to remember important Monooxygenases:**
> **"P.T.T. Drives Metabolism"**
> **P**henylalanine hydroxylase
> **T**yrosine hydroxylase
> **T**ryptophan hydroxylase
> **D**etoxification enzymes ([[Cytochrome P450]])
> **M**onooxygenases!

---

### Deep Dive: The Cytochrome P450 System

The **Cytochrome P450 (CYP450)** system is the most biologically significant family of monooxygenases. 

#### Structural and Operational Features
*   **Nomenclature:** Named because they absorb light at exactly 450 nm when their [[heme]] group binds to carbon monoxide. The abbreviation "CYP" is used, followed by family and subfamily identifiers (e.g., CYP1A1).
*   **Location:** Found prominently localized in the [[endoplasmic reticulum]] (microsomes) of the liver, as well as in [[mitochondria]].
*   **Cofactor Requirement:** They strictly require **NADPH** (not NADH) as a coenzyme. Electrons are transferred from NADPH to the cytochrome P450 enzyme, enabling the reductive activation of molecular oxygen.
*   **Reaction Formula:** $R-H + O_2 + NADPH + H^+ \rightarrow R-OH + H_2O + NADP^+$.

#### Biological Roles of Cytochrome P450
1.  **Biotransformation and Detoxification:** CYP450 enzymes are responsible for Phase I detoxification of xenobiotics (foreign compounds like drugs, pollutants, and chemical carcinogens). By adding a hydroxyl group, they make these hydrophobic drugs more water-soluble for excretion.
2.  **Steroid Synthesis:** Required for steroid hydroxylation in the [[adrenal cortex]], testis, and ovary.
3.  **Inducibility:** These enzymes are inducible. For example, phenobarbital or [[Alcohol - Acute and Chronic|ethanol]] consumption can induce the synthesis of specific CYP450 isoforms, rapidly increasing the metabolism of co-administered drugs like [[Warfarin Sodium\|warfarin]].

---

### Summary Comparison Table

| Feature | Dioxygenases (True Oxygenases) | Monooxygenases (Mixed-Function Oxidases) |
| :--- | :--- | :--- |
| **Oxygen Incorporation** | Both atoms of $O_2$ are incorporated into the substrate. | Only one atom of $O_2$ is incorporated into the substrate. |
| **Fate of 2nd Oxygen Atom**| N/A (incorporated into substrate). | Reduced to form $H_2O$. |
| **Requirement for Cosubstrate**| Not required. | Requires reducing equivalents (e.g., NADPH, NADH). |
| **Common Function/Name** | Cleavage of aromatic rings, synthetic pathways. | Hydroxylation reactions (also called hydroxylases). |
| **Key Examples** | Homogentisate oxidase, L-tryptophan pyrrolase. | Phenylalanine hydroxylase, Cytochrome P450. |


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

---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 17
---

# Biotransformation - Phase I

### Biotransformation: Phase I Reactions

Biotransformation (also known as drug metabolism) occurs primarily in the liver, but also in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], kidneys, and [[Anantomical development of lungs|lungs]]. Its core physiological purpose is to convert lipophilic drug molecules into more polar, water-soluble metabolites that can be readily excreted from the body. 

Phase I reactions act as a preparatory step. They typically insert or unmask a polar functional "handle" (such as $-OH$, $-SH$, or $-NH_2$) to make the drug susceptible to subsequent Phase II conjugation. Most Phase I reactions convert active therapeutic agents into less active or inactive forms. However, in some cases, Phase I metabolism activates an inactive prodrug into a pharmacologically active metabolite (e.g., the conversion of [[codeine]] to [[morphine]]).

#### Major Types of Phase I Reactions
The three principal chemical reactions involved in Phase I are oxidation, reduction, and hydrolysis.

**1. Oxidation**
The most common Phase I reaction, characterized by the addition of oxygen or the removal of hydrogen. This process is heavily dependent on the microsomal enzyme system.
$$ \text{Drug} + O_2 + \text{NADPH} + H^+ \xrightarrow{\text{CYP450}} \text{Drug-OH} + H_2O + \text{NADP}^+ $$

**2. Reduction**
Characterized by the removal of oxygen or the addition of hydrogen to the parent drug molecule.
$$ \text{Drug} \xrightarrow{[H]} \text{Reduced Metabolite} $$

**3. Hydrolysis**
The cleavage of drug molecules (such as esters or amides) via the addition of water.
$$ \text{R-CO-O-R'} + H_2O \xrightarrow{\text{Hydrolytic Enzymes}} \text{R-COOH} + \text{R'-OH} $$

#### Enzymes Mediating Phase I
The vast majority of Phase I metabolism is carried out by specific enzyme systems:
*   **[[Cytochrome P450]] (CYP450) Superfamily**: A large group of heme proteins that bind oxygen and facilitate oxidation.
*   **Flavin-containing monooxygenases**.
*   **Hydrolytic enzymes**.

> [!warning] Diagram Alert
> Flowchart showing the progression of a lipophilic parent drug undergoing Phase I reactions (Oxidation, Reduction, or Hydrolysis) via CYP450 to become a polar metabolite, subsequently entering Phase II conjugation for elimination.

#### The Cytochrome P450 System (CYP450)
CYP450 enzymes are responsible for the vast majority of Phase I reactions. 
*   **Nomenclature**: The naming follows the root *CYP*, followed by an Arabic number denoting the family, a letter for the subfamily, and another number for the specific gene isoform (e.g., CYP3A4, CYP2D6, CYP1A2).
*   *Trivia*: They are termed "P450" because they are plant-derived pigments that absorb light strongly at a wavelength of 450 nm.

| CYP Isoenzyme | Common Substrates / Role in Metabolism |
| :--- | :--- |
| **CYP3A4** | The most abundant enzyme; responsible for the metabolism of the largest number of therapeutic drugs. |
| **CYP2D6** | Highly polymorphic. Metabolizes codeine, antidepressants, and many cardiovascular drugs. |
| **CYP2C9** | Highly polymorphic. Metabolizes narrow therapeutic index drugs like [[Warfarin Sodium\|warfarin]] and [[phenytoin]]. |
| **CYP1A2** | Metabolizes [[paracetamol]], theophylline, and tacrine. |

#### Modulation of Phase I Enzymes
Drug interactions frequently occur because certain drugs can influence the metabolism of other medications by inducing or inhibiting hepatic CYPs.

**1. Enzyme Induction**
Inducers increase the activity and synthesis of microsomal enzymes, leading to *more rapid metabolism* and elimination of co-administered drugs.
*   *Clinical Impact*: Results in decreased drug efficacy (drug failure) or increased toxicity if the drug is a prodrug that requires conversion into a toxic/active metabolite.

> **Mnemonic for Enzyme Inducers**: **CRAP GPS**
> *   **C** = [[Carbamazepine]]
> *   **R** = [[Rifampicin]]
> *   **A** = Alcohol (Chronic use)
> *   **P** = Phenytoin / Phenobarbital
> *   **G** = Griseofulvin
> *   **P** = Polycyclic aromatic hydrocarbons (Benzopyrene)
> *   **S** = St. John's wort

**2. [[Enzymes#Enzyme Inhibition|Enzyme Inhibition]]**
Inhibitors competitively decrease the activity of metabolizing enzymes, leading to *decreased clearance* and higher plasma concentrations of the drug.
*   *Clinical Impact*: Greatly increases the risk of drug toxicity.

> **Mnemonic for Enzyme Inhibitors**: **A QUICK VEG**
> *   **A** = Acute alcohol
> *   **Q** = Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine
> *   **U** = Ulcer drug ([[Cimetidine]])
> *   **I** = [[Isoniazid]]
> *   **C** = [[Ciprofloxacin]] / [[Clarithromycin]]
> *   **K** = [[Ketoconazole]]
> *   **V** = Valproate
> *   **E** = [[Erythromycin]]
> *   **G** = Grapefruit juice

#### Clinical Significance: Pharmacogenetics
[[Cytochrome P450#Genetic Polymorphisms|Genetic polymorphisms]] in CYP450 enzymes (especially CYP2D6 and CYP2C19) can create populations of metabolizers at two opposite extremes:
*   **Ultra-rapid metabolizers**: Bear a high risk of therapeutic failure due to excessively fast clearance of the drug.
*   **Poor metabolizers**: Bear a high risk of drug toxicity due to the slow clearance and subsequent accumulation of the drug.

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

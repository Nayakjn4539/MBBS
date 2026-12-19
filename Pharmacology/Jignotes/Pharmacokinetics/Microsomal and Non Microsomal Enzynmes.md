---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 19
---
# Microsomal and Non Microsomal Enzynmes

### Drug-Metabolizing Enzymes

Drug metabolism (Biotransformation) occurs primarily in the liver and is carried out by enzymes that convert lipid-soluble drugs into more water-soluble metabolites for excretion. These enzymes are broadly classified into two categories based on their intracellular location: Microsomal Enzymes and Non-Microsomal Enzymes.

> [!warning] Diagram Alert
> Flowchart showing the classification of drug-metabolizing enzymes into microsomal (located in ER) and non-microsomal (located in cytoplasm/mitochondria/plasma) with key examples of each

#### 1. Microsomal Enzymes
*   **Location:** Located primarily in the lipophilic membranes of the [[Cytoplasm and its organelles\|smooth endoplasmic reticulum]] of [[Bilirubin Metabolism|hepatocytes]] (and to a lesser extent in the kidney, lungs, and intestinal mucosa).
*   **Catalytic Activity:** They catalyze the majority of [[Biotransformation - Phase I|Phase I reactions]] (such as oxidation, reduction, and hydrolysis) and *one* major Phase II reaction, which is glucuronidation.
*   **Key Enzymes:**
    *   **Cytochrome P450 enzymes (CYP450):** Heme-containing proteins that absorb maximum light at 450 nm wavelength. They are responsible for the vast majority of oxidative metabolism.
    *   **Glucuronyl transferase (UGT):** The only microsomal Phase II enzyme; catalyzes glucuronide conjugation.
    *   **Flavin-containing monooxygenases (FMOs):** Participate in phase I oxidation.
*   **Inducibility:** Highly inducible by various drugs and environmental factors.
*   **Inhibitability:** Easily inhibited by competing drugs, leading to clinically significant [[drug interactions]].

#### 2. Non-Microsomal Enzymes
*   **Location:** Found in the [[cytoplasm]], [[mitochondria]], and [[Blood|blood plasma]].
*   **Catalytic Activity:** They catalyze a few Phase I reactions and *all* Phase II reactions except glucuronidation.
*   **Key Enzymes:**
    *   **Monoamine oxidase (MAO):** Associated chiefly with the outer surface of mitochondria; oxidizes catecholamines and other monoamines.
    *   **Catechol-O-methyltransferase (Catechol-O-Methyltransferase):** Largely cytosolic; metabolizes catecholamines.
    *   **Esterases and Amidases:** Found in plasma (e.g., pseudocholinesterase) and tissues; hydrolyze ester and amide bonds.
    *   **Alcohol dehydrogenase and Aldehyde dehydrogenase:** Cytosolic enzymes responsible for the metabolism of [[Alcohol - Acute and Chronic|ethanol]].
    *   **Conjugating enzymes (Non-microsomal Phase II):** Examples include Acetyltransferases (NAT), Sulfotransferases (SULT), and Glutathione-S-transferases (GST).
*   **Inducibility:** Generally *not* inducible (with a few exceptions like aldehyde dehydrogenase induction by barbiturates).
*   **Genetic Polymorphism:** High susceptibility to genetic variations (e.g., slow vs. fast acetylators via N-acetyltransferase).

#### Comparison of Microsomal and Non-Microsomal Enzymes

| Feature | Microsomal Enzymes | Non-Microsomal Enzymes |
| :--- | :--- | :--- |
| **Primary Location** | Smooth endoplasmic reticulum | Cytoplasm, Mitochondria, Plasma |
| **Types of Reactions** | Mostly Phase I reactions + Glucuronidation | Few Phase I reactions + All Phase II reactions (except glucuronidation) |
| **Major Examples** | CYP450, Glucuronyl transferase, FMO | MAO, COMT, Esterases, Alcohol dehydrogenase |
| **Enzyme Induction** | Highly inducible by drugs | Generally non-inducible |
| **Enzyme Inhibition** | Highly susceptible to inhibition | Less susceptible, but can be inhibited |
| **Substrate Specificity** | Broad specificity (lipid-soluble drugs) | Narrow specificity (water-soluble drugs) |

#### Modulation of Microsomal Enzymes: Induction and Inhibition

Microsomal Enzymes can be modulated by other drugs, which forms the basis for numerous pharmacokinetic drug interactions.

**1. Enzyme Induction**
*   *Mechanism:* Certain drugs increase the synthesis of CYP450 enzyme proteins, leading to an apparent increase in enzyme activity (increased *Vmax* with unchanged *Km*).
*   *Consequences:* Decreased intensity and duration of action of drugs inactivated by metabolism (e.g., failure of oral contraceptives), or increased toxicity of drugs activated by metabolism.

*Mnemonic for Enzyme Inducers:* **"GPRS Cell Phone"**
*   **G** - Griseofulvin
*   **P** - [[Phenytoin]]
*   **R** - [[Rifampicin]]
*   **S** - Smoking / St. John's wort
*   **C** - [[Carbamazepine]]
*   **P** - Phenobarbital
*(Note: Chronic alcohol consumption is also a potent inducer)*

**2. Enzyme Inhibition**
*   *Mechanism:* Drugs compete for the catalytic binding site of the enzyme, reducing its metabolic capacity.
*   *Consequences:* Reduced clearance, increased plasma half-life, and increased risk of drug toxicity.

*Mnemonic for Enzyme Inhibitors:* **"VITAMIN C K E G"**
*   **V** - Valproate
*   **I** - [[Isoniazid]]
*   **C** - [[Cimetidine]] / [[Ciprofloxacin]]
*   **K** - [[Ketoconazole]]
*   **E** - [[Erythromycin]] (and other Macrolides like [[Clarithromycin]])
*   **G** - Grapefruit juice
*(Note: Acute alcohol consumption also acts as an inhibitor)*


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

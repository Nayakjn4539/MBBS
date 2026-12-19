---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 62
---

# Biologically important peptides

### Definition and Overview
Peptides are short chains of [[amino acids]] linked by covalent peptide bonds. While true proteins typically contain more than 50 amino acids and possess complex higher-order structures, peptides usually contain fewer residues (e.g., dipeptides, tripeptides, oligopeptides, and small polypeptides). Despite their small size, naturally occurring peptides exhibit highly potent biological, hormonal, and physiological activities within the human body.

### Classification by Length and Function

#### 1. Dipeptides (2 amino acids)
*   **Aspartame**: Chemically known as aspartyl-phenylalanine methyl ester. It is commercially utilized as a low-calorie artificial sweetener.
*   **Carnosine**: A dipeptide composed of beta-alanine and [[histidine]], abundantly found in skeletal muscle and brain tissue.
*   **Anserine**: A methyl derivative of carnosine (methylcarnosine) also present in skeletal muscle.

#### 2. Tripeptides (3 amino acids)
*   **[[Glutathione]] (GSH)**: Chemically, it is **gamma-glutamyl-cysteinyl-glycine**. 
    *   *Functions*: Serves as the body's primary intracellular antioxidant and redox buffer. It scavenges toxic free radicals and peroxides, keeping enzymes in an active state and maintaining erythrocyte membrane integrity. It also plays a vital role in the [[Meister Cycle|Meister's cycle]] (gamma-glutamyl cycle) for the absorption and transport of amino acids in the intestine and kidneys.
*   **[[Thyrotropin-releasing hormone]] (TRH)**: Its sequence is Glu-His-Pro (with modified terminal groups). 
    *   *Functions*: Synthesized in the Adrenal Gland, it stimulates the release of thyrotropin (TSH) from the anterior pituitary gland.

#### 3. Pentapeptides (5 amino acids)
*   **Enkephalins**: Examples include methionine enkephalin and leucine enkephalin. 
    *   *Functions*: Found in the brain, these peptides act as endogenous opiates (neuromodulators) that inhibit the sense of pain.

#### 4. Octapeptides (8 amino acids)
*   **[[Angiotensin|Angiotensin II]]**: 
    *   *Functions*: A highly potent pressor agent that causes vasoconstriction, elevates [[blood pressure]], and stimulates the release of [[aldosterone]] from the [[adrenal cortex]].

#### 5. Nonapeptides (9 amino acids)
*   **[[Oxytocin]]**: 
    *   *Functions*: Secreted by the posterior pituitary gland, it stimulates uterine contraction during labor and promotes milk ejection from the mammary glands during lactation.
*   **[[Antidiuretic Hormone|Vasopressin]] (Antidiuretic Hormone / ADH)**: 
    *   *Functions*: Regulates the body's retention of water by increasing water reabsorption in the collecting ducts of the kidneys.
*   **[[Bradykinin]]**: 
    *   *Functions*: Acts as a powerful vasodilator and smooth muscle relaxant. It is produced from [[plasma proteins]] by enzymes like kallikrein or snake venom.

#### 6. Decapeptides (10 amino acids)
*   **Angiotensin I**: An inactive precursor formed by the action of renin on angiotensinogen. It is cleaved by angiotensin-converting enzyme (ACE) to form the active Angiotensin II.
*   **Kallidin**: A vasodilator decapeptide functionally and structurally related to bradykinin.

#### 7. Polypeptides (Larger Chains)
*   **[[Insulin]]**: Contains 51 amino acids distributed across two polypeptide chains (the A chain has 21 amino acids, and the B chain has 30 amino acids) held together by disulfide bonds. It is crucial for regulating [[Blood glucose homeostasis|blood glucose]] levels.
*   **[[Glucagon]]**: A single-chain polypeptide containing 29 amino acids that opposes the action of insulin by promoting [[glycogenolysis]] and [[gluconeogenesis]].
*   **Gastrointestinal hormones**: Includes peptides such as [[Gastrin]], [[Secretin]], and [[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK) that coordinate the secretion of digestive enzymes and gastric acid.

#### 8. Peptide Antibiotics
Several microorganisms synthesize peptides with antibiotic properties. Unlike mammalian proteins, these often feature cyclic structures and contain unusual D-amino acids.
*   **Gramicidin S**: A cyclic decapeptide containing D-phenylalanine.
*   **[[Bacitracin]]**, **Tyrocidin**, and **Actinomycin**.

### Summary Table of Biologically Important Peptides

| Peptide Molecule | Size | Primary Function/Significance |
| :--- | :--- | :--- |
| **Aspartame** | 2 (Dipeptide) | Artificial sweetener |
| **Glutathione (GSH)** | 3 (Tripeptide) | Major cellular antioxidant, amino acid transport |
| **Thyrotropin-releasing hormone** | 3 (Tripeptide) | Stimulates TSH release from anterior pituitary |
| **Enkephalins** | 5 (Pentapeptide) | Endogenous pain inhibition |
| **Angiotensin II** | 8 (Octapeptide) | Vasoconstriction, elevates blood pressure |
| **Oxytocin** | 9 (Nonapeptide) | Uterine contraction, milk ejection |
| **Vasopressin (ADH)** | 9 (Nonapeptide) | Renal water retention |
| **Bradykinin** | 9 (Nonapeptide) | Potent vasodilation |
| **Angiotensin I** | 10 (Decapeptide) | Inactive precursor to Angiotensin II |
| **Gramicidin S** | 10 (Decapeptide) | Bacterial antibiotic (contains D-amino acids) |
| **Insulin** | 51 (Polypeptide) | Lowers blood glucose levels |

> [!warning] Diagram Alert
> Flowchart demonstrating the synthesis and proteolytic cleavage cascade of Angiotensinogen to Angiotensin I and Angiotensin II, illustrating the functional activation of these biologically important peptides

***

*Mnemonic to remember the major 9-amino-acid peptides (Nonapeptides)*: 
**O.V.B.** (Over Very Big)
*   **O** = **Oxytocin**
*   **V** = **Vasopressin**
*   **B** = **Bradykinin**

*Mnemonic to remember the vascular actions of peptides*:
*   **A**ngiotensin **A**mplifies blood pressure (vasoconstrictor).
*   **B**radykinin **B**rings down blood pressure (vasodilator).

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

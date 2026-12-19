---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 60
---

### Non-Protein Amino Acids

Non-protein amino acids are amino acids that do not have specific DNA codons and are never incorporated into newly synthesized polypeptide chains during [[translation]]. Despite not being part of standard [[Protein|proteins]], these molecules exist freely within cells and play highly specialized and critical roles in intermediary metabolism, nerve impulse transmission, and [[Principal Cells#Pharmacology|pharmacology]].

> [!warning] Diagram Alert
> Flowchart showing the derivation of key non-protein amino acids from their standard amino acid precursors, such as Glutamate converting to GABA, and Tyrosine converting to DOPA and Thyroxine

#### I. $\alpha$-Amino Acids Not Found in Proteins

These amino acids possess an alpha-amino group but are solely utilized as metabolic intermediates or specialized molecules rather than building blocks for proteins.

| Non-Protein Amino Acid | Primary Biological Function / Clinical Significance |
| :--- | :--- |
| **Ornithine** | Intermediate in the [[Urea Cycle\|urea cycle]]; derived from [[arginine]]. |
| **Citrulline** | Intermediate in the urea cycle. |
| **Argininosuccinic acid** | Key intermediate in the biosynthesis of urea. |
| **[[Thyroxine]] (T4)** | Thyroid hormone derived from [[tyrosine]]; regulates [[basal metabolic rate]]. |
| **[[Triiodothyronine]] (T3)** | The highly active thyroid hormone derived from tyrosine. |
| **[[S-Adenosylmethionine]] (SAM)** | The principal methyl donor in biological [[transmethylation reactions]]. |
| **[[One-Carbon Metabolism\|Homocysteine]]** | Intermediate in methionine metabolism; elevated levels are an independent risk factor for coronary heart disease. |
| **Homoserine** | Intermediate linking [[threonine]], aspartate, and [[methionine]] metabolism. |
| **3,4-Dihydroxy phenylalanine (DOPA)** | Neurotransmitter and direct precursor for melanin pigment and [[catecholamines]]. |
| **[[Kidney function tests\|Creatinine]]** | Waste product derived from muscle metabolism and excreted continuously in urine. |
| **Ovothiol** | Sulfur-containing [[amino acid]] found in fertilized eggs; acts as a potent antioxidant. |

*Mnemonic for Urea Cycle non-protein amino acids:* 
**"Our Citrulline is Awesome"** 
**O**rnithine, **C**itrulline, **A**rgininosuccinic acid

#### II. Non-$\alpha$-Amino Acids

In these structures, the amino group is attached to a carbon other than the alpha carbon.

| Non-$\alpha$-Amino Acid | Primary Biological Function / Clinical Significance |
| :--- | :--- |
| **Beta-Alanine** | Major component of [[pantothenic acid]] ([[Vitamin B5]]) and [[Co-enzymes\|coenzyme A]]. |
| **Beta-Aminoisobutyric acid** | Represent an end product of pyrimidine metabolism. |
| **[[Gamma-aminobutyric acid]] ([[Gamma-Aminobutyric Acid\|GABA]])** | A major inhibitory neurotransmitter in the [[central nervous system]] derived from the decarboxylation of [[glutamic acid]]. |

#### III. Non-Protein Amino Acids Useful as Drugs

Several synthetic or naturally occurring amino acid derivatives are extensively utilized in clinical medicine as [[Hyperlipidemia#Pharmacological Agents|pharmacological agents]].

*   **[[D-Penicillamine]] (D-dimethylglycine):** A metabolite of penicillin used in chelation therapy for [[Wilson's disease]] due to its ability to effectively chelate [[copper]].
*   **N-Acetylcysteine:** Acts as an antioxidant and mucolytic agent used in the treatment of [[cystic fibrosis]] and chronic renal insufficiency.
*   **[[Gabapentin]]:** Chemically, gamma-aminobutyric acid linked to cyclohexane; used widely as an anticonvulsant and for neuropathic pain.
*   **Azaserine:** Structurally similar to [[glutamine]]; utilized as an anticancer drug.
*   **[[Cycloserine]]:** An effective antituberculosis drug.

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

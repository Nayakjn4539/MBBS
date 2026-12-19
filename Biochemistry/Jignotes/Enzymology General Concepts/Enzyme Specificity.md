---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 99
---
# Enzyme Specificity

Enzyme specificity refers to the highly selective ability of an [[Enzyme|enzyme]] to discriminate between competing substrates and catalyze a precise chemical reaction. This characteristic is a fundamental property of the enzyme's [[active site]]. Specificity is crucial because it allows thousands of distinct [[Enzyme\|enzymes]] to coexist within a single cell and precisely control complex metabolic pathways without interfering with one another.

Broadly, enzyme specificity is classified into three main categories:
1. **Substrate Specificity**
2. **Reaction Specificity** 
3. **Stereospecificity** (Optical Specificity)

---

### 1. Substrate Specificity
This type of specificity is based on the structural features of the substrate that the enzyme recognizes. It is further subdivided into three distinct levels of strictness:

#### A. Absolute Substrate Specificity
The enzyme will act on *only one specific substrate* to catalyze a single, specific reaction. 
*   **Example 1:** Urease uniquely catalyzes the hydrolysis of urea into [[ammonia]] and carbon dioxide. It will absolutely not act on thiourea, even though it is structurally very similar to urea.
*   **Example 2:** [[Glycolysis|Glucokinase]] specifically acts only on [[glucose]].
*   **Example 3:** Glucose oxidase selectively oxidizes only beta-D-glucose and ignores all other isomeric forms.

#### B. Relative Substrate Specificity
The enzyme acts on structurally related substances, discriminating based on specific chemical groups or bonds rather than the entire molecule. It is divided into two sub-types:
*   **Group Specificity:** The enzyme acts on multiple substrates that possess a specific chemical group. 
    *   *Example:* [[Trypsin]] specifically hydrolyzes peptide bonds formed by the carboxyl groups of basic amino acids like [[arginine]] or [[lysine]]. Conversely, chymotrypsin cleaves peptide bonds attached to aromatic amino acids ([[phenylalanine]], [[tyrosine]], and [[tryptophan]]).
*   **Bond Specificity:** The enzyme acts on multiple substrates containing a particular type of chemical bond, regardless of the rest of the molecular structure.
    *   *Example:* Salivary alpha-amylase specifically cleaves alpha-1,4-glycosidic bonds in various carbohydrate polymers. Lipases specifically hydrolyze ester bonds in different [[lipids]].

#### C. Broad Substrate Specificity
The enzyme can act on a much wider range of structurally related substrates.
*   *Example:* [[Hexokinase]] acts on multiple hexose sugars, including glucose, [[fructose]], and [[mannose]], but will not act on galactose.

---

### 2. Reaction Specificity
In reaction specificity, an enzyme is highly specific to the *type of reaction* it catalyzes, rather than being strictly specific to a single substrate. The same substrate can undergo multiple different reactions, but each distinct reaction pathway requires its own specific enzyme.
*   *Example:* [[Pyruvate]] can undergo several different physiological reactions (e.g., reduction to lactate, oxidative decarboxylation to acetyl-CoA, or carboxylation to oxaloacetate). Each of these distinct transformations is catalyzed by a completely different enzyme, which catalyzes *only* that specific reaction. 
*   *Example 2:* An [[amino acid]] can undergo [[transamination]], oxidative deamination, or decarboxylationâ€”each process requires a distinct, reaction-specific enzyme.

> [!warning] Diagram Alert
> Flowchart demonstrating a single central substrate (e.g., pyruvate) entering multiple different metabolic reaction pathways, with each branching pathway mediated by a separate, highly specific enzyme

---

### 3. Stereospecificity (Optical Specificity)
Enzymes exhibit strict specificity toward stereoisomers (compounds with the exact same molecular formula but different spatial configurations). An enzyme will typically act on only one specific optical isomer. 
*   **Human enzymes** are predominantly specific for L-amino acids and D-sugars.
*   *Example 1:* L-amino acid oxidase only acts on L-amino acids, while D-amino acid oxidase only acts on D-amino acids.
*   *Example 2:* Fumarase uniquely hydrates the *trans* isomer fumaric acid to form malic acid, but it has absolutely no action on the corresponding *cis* isomer, maleic acid.
*   *Example 3:* [[Lactate dehydrogenase]] acting on pyruvate will solely produce the L-isomer of lactate, and never the D-isomer.

---

### Summary of Enzyme Specificity

| Type of Specificity | Defining Characteristic | Classical Example |
| :--- | :--- | :--- |
| **Absolute Specificity** | Acts strictly on one single, specific substrate | Urease acting only on urea |
| **Group Specificity** | Acts on a specific chemical group within molecules | Trypsin acting on arginine/lysine peptide bonds |
| **Bond Specificity** | Acts on a specific chemical bond type | [[Lipase]] acting on ester bonds |
| **Broad Specificity** | Acts on a family of related substrates | Hexokinase phosphorylating various hexoses |
| **Reaction Specificity**| Catalyzes only one specific type of reaction for a substrate | Different enzymes catalyzing different reactions on pyruvate |
| **Stereospecificity** | Acts on only one specific stereoisomer | Fumarase acting only on *trans* fumaric acid |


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

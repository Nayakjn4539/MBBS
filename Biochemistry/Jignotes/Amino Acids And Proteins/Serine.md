---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 75
---

# Serine

### Structure and Classification of Serine

Serine is a simple, naturally occurring [[amino acid]] that plays a highly versatile and central role in human metabolism. It participates in a vast array of biosynthetic pathways, structural protein formations, and enzymatic regulations. 

| Feature | Description |
| :--- | :--- |
| **Side Chain Characteristic** | Hydroxyl group-containing (-OH), making it a polar and hydrophilic amino acid. |
| **Nutritional Requirement** | Non-essential amino acid (can be synthesized adequately within the human body). |
| **Metabolic Fate** | Glucogenic (its carbon skeleton can be converted to [[glucose]] via [[pyruvate]]). |
| **Charge at Physiological pH** | Uncharged polar. |

---

### Biosynthesis of Serine

Serine is synthesized in the body via two primary routes:

1. **From Glycolytic Intermediates:**
   * Synthesized directly from the glycolytic intermediate 3-phosphoglycerate. 
   * This multi-step pathway involves oxidation, transamination, and dephosphorylation to yield serine.
2. **From Glycine (Reversible Pathway):**
   * Generated from [[glycine]] via the enzyme serine hydroxymethyl transferase.
   * This is a freely reversible reaction.
   * **Cofactors required:** Pyridoxal phosphate (PLP/Vitamin B6) and [[Folic Acid|folic acid]] (specifically, tetrahydrofolate).

> [!warning] Diagram Alert
> reversible conversion between glycine and serine showing the role of tetrahydrofolate and pyridoxal phosphate

---

### Catabolism of Serine

The primary catabolic route for serine involves its conversion into pyruvate, allowing it to enter gluconeogenesis or the TCA cycle.
* **Enzyme:** Serine dehydratase 
* **Process:** Non-oxidative deamination.
* **Mechanism:** Serine undergoes dehydration and subsequent deamination to yield pyruvate and free [[ammonia]] (NH3).

---

### Metabolic Functions and Specialized Products

Serine is highly active metabolically and serves as a crucial precursor for numerous biomolecules. 

#### 1. Contribution to the One-Carbon Pool
* Serine is the primary and most important donor of one-carbon groups.
* During its conversion to glycine by serine hydroxymethyl transferase, it donates its $\beta$-carbon to tetrahydrofolate (THFA) to form N5,N10-methylene tetrahydrofolate.

#### 2. Synthesis of Cysteine
* Serine is essential for the formation of the sulfur-containing amino acid [[cysteine]].
* In the transsulfuration pathway, serine combines with [[One-Carbon Metabolism|homocysteine]] to form cystathionine. 
* Therefore, serine provides the carbon skeleton for cysteine, while the sulfur atom is donated by [[methionine]].

#### 3. Synthesis of Lipids and Sphingolipids
* **Phospholipids:** It is directly incorporated into membrane phospholipids such as phosphatidyl serine (cephalin).
* **Sphingolipids:** Serine condenses with palmitoyl CoA to form [[sphingosine]]. Sphingosine is the backbone for [[ceramide]], which in turn is the precursor for all [[sphingolipids]] (e.g., [[sphingomyelin]], [[cerebrosides]], [[gangliosides]]).

#### 4. Synthesis of Ethanolamine and Choline
* Serine undergoes decarboxylation (requiring pyridoxal phosphate) to form [[Glycerophospholipids|ethanolamine]].
* Ethanolamine undergoes three successive methylation reactions (using S-adenosyl methionine as the methyl donor) to form choline (trimethyl ethanolamine). 
* Choline can be further oxidized to betaine (trimethyl glycine).

#### 5. Precursor for Selenocysteine
* Serine serves as the precursor amino acid for [[selenocysteine]] (the 21st protein-forming amino acid). Serine attached to its specific tRNA is modified to selenocysteine cotranslationally before being incorporated into selenoproteins like glutathione peroxidase and thioredoxin reductase.

#### 6. Protein Modification and Enzyme Regulation
* **Phosphorylation:** Because of its hydroxyl (-OH) group, serine (along with [[threonine]] and [[tyrosine]]) is one of the most common sites for phosphorylation by protein kinases. This covalent modification acts as an on/off switch for numerous metabolic enzymes.
* **Glycosylation:** The hydroxyl group of serine serves as the attachment point for carbohydrates in the formation of O-linked glycoproteins.

#### 7. Role in Enzyme Active Sites ([[Serine Proteases]])
* Serine is a critical residue in the active sites of a specific class of proteolytic enzymes known as serine proteases.
* Examples include digestive enzymes ([[trypsin]], chymotrypsin, elastase) and various blood coagulation factors (e.g., [[Direct Thrombin Inhibitors|thrombin]], Fibrinolytics).

> [!warning] Diagram Alert
> metabolic pathways and specialized products derived from serine including choline sphingosine and cysteine

---

### Pharmacological Significance: Serine Analogs

Certain drugs mimic the structure of serine to act as metabolic inhibitors:

| Drug | Pharmacological Application |
| :--- | :--- |
| **[[Cycloserine]]** | Acts as an **antituberculous drug** (antibiotic). |
| **Azaserine** | Acts as an **anticancer drug** (inhibits purine biosynthesis). |

---

### Mnemonic for Functions of Serine

To easily remember the diverse metabolic roles of serine, use the mnemonic **"SCOPES"**:

* **S** - **Sphingosine** synthesis (condenses with Palmitoyl CoA)
* **C** - **Cysteine** synthesis (provides the carbon skeleton)
* **O** - **O-linked glycosylation** and **One-carbon pool** donor
* **P** - **Phosphorylation** (site for protein kinases) and **Phosphatidyl serine**
* **E** - **Ethanolamine** (formed via decarboxylation)
* **S** - **Serine proteases** (active site component like trypsin)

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

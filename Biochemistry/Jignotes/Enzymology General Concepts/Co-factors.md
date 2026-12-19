---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 96
---
# Co-factors

### Structural Organization of Complex Enzymes

In enzymology, many enzymes require an additional non-protein component to exert their full catalytic activity. A complete, catalytically active enzyme is called a [[Enzyme|Holoenzyme]]. 

*   **Apoenzyme**: The purely protein component of the enzyme. It is catalytically inactive on its own.
*   **Co-factor**: The non-protein component that binds to the apoenzyme to make it catalytically active. 

> [!warning] Diagram Alert
> Flowchart demonstrating the components of a Holoenzyme: Apoenzyme (Protein part) + Co-factor (Non-protein part) = Holoenzyme (Active)

---

### Classification of Co-factors

Co-factors are broadly divided into two major categories based on their chemical nature: **organic molecules (Co-enzymes)** and **inorganic molecules (Metal ions)**.

#### 1. Co-enzymes (Organic Co-factors)
*   **Properties**: They are low molecular weight, non-protein organic molecules that are heat stable.
*   **Function**: They act as a second substrate or co-substrate in the enzymatic reaction, frequently aiding in the transfer of chemical groups or electrons.
*   **Origin**: Most co-enzymes are derived from [[Vitamins (Water Soluble - B Complex, C)|B-complex vitamins]].

#### 2. Inorganic Co-factors (Metal Ions)
Predominantly comprised of dietary minerals, inorganic co-factors are essential for maintaining the structural integrity of the enzyme or participating directly in the catalytic mechanism. They interact with the Apoenzyme in two distinct ways:
*   **Metalloenzymes**: The metal ion is tightly and permanently integrated into the enzyme's structure. The metal is an absolute requirement for the enzyme's catalytic activity.
*   **Metal-activated enzymes**: The metal ion is *not* tightly integrated but transiently binds to the enzyme or substrate. The presence of the metal acts as a facilitator for the enzyme's action. 

*Note:* When a co-enzyme or a metalloenzyme co-factor is very tightly (often covalently) bound to the apoenzyme, it is specifically referred to as a **Prosthetic group**.

---

### Major Co-enzymes and Their Vitamin Precursors

| **Vitamin Precursor** | **Active Co-enzyme Form** | **Associated Enzymatic Reactions / Functions** |
| :--- | :--- | :--- |
| **[[Vitamin B1\|Thiamine]] (B1)** | Thiamine pyrophosphate (TPP) | Oxidative decarboxylation, Transketolase reactions. |
| **[[Vitamin B2\|Riboflavin]] (B2)** | FAD, FMN | Oxidation-reduction reactions (e.g., Succinate dehydrogenase, Complex I & II of ETC). |
| **[[Vitamin B3\|Niacin]] (B3)** | NAD+, NADP+ | Oxidation-reduction reactions (most dehydrogenases). |
| **[[Pantothenic acid]] (B5)** | Co-enzyme A (CoA) | Transfer of acyl groups, Fatty acid synthesis. |
| **[[Vitamin B6\|Pyridoxine]] (B6)** | Pyridoxal phosphate (PLP) | Transamination, Decarboxylation, Trans-sulfuration. |
| **[[Folic Acid\|Folic acid]] (B9)** | Tetrahydrofolate (THFA) | One-carbon metabolism/transfer. |
| **[[Vitamin B12\|Cobalamin]] (B12)** | Methylcobalamin, Adenosylcobalamin | Methylation reactions (Homocysteine methyltransferase), Methyl-malonyl CoA mutase. |
| **Ascorbic acid (Vit C)**| Ascorbate | Hydroxylation reactions (e.g., Prolyl & Lysyl hydroxylase for Collagen synthesis). |

---

### Medically Important Metal Co-factors

The body relies on various trace elements to activate key physiological enzymes. Deficiencies in these inorganic co-factors lead to specific clinical syndromes.

| **Metal Ion** | **Enzymes Utilizing the Co-factor** | **Clinical / Applied Significance** |
| :--- | :--- | :--- |
| **[[Zinc]] (ZnÂ²âº)** | Carbonic anhydrase, Carboxypeptidase A, Alcohol dehydrogenase, [[ALA dehydratase]], Cytosolic superoxide dismutase. | Deficiency causes **[[Acrodermatitis enteropathica]]**, alopecia, diarrhea, and visual disturbances (due to impaired Retinol dehydrogenase). |
| **[[Copper]] (CuÂ²âº)** | Tyrosinase, Cytochrome c oxidase (Complex IV of ETC), Lysyl oxidase. | Deficiency causes hypopigmentation (decreased Melanin synthesis), and bleeding manifestations due to defective collagen cross-linking. |
| **[[Iron]] (Fe)** | *Heme:* Complex III & IV of ETC, Nitric oxide synthase, [[Hydroperoxidases\|Peroxidase]], [[Catalase]]. <br>*Non-heme:* Complex I & II of ETC, Tryptophan dioxygenase. | Functions heavily as an electron carrier and free radical scavenger. |
| **[[Magnesium]] (MgÂ²âº)**| Kinases, Phosphatases, Enolase. | Acts primarily in reactions involving ATP/POâ‚„ group transfers. |
| **[[Selenium]] (Se)** | Glutathione peroxidase, Thioredoxin reductase, Deiodinase. | Vital free radical scavenger and essential for thyroid hormone synthesis. |
| **[[Manganese]] (MnÂ²âº)**| Arginase, Ribonucleotide reductase, Mitochondrial superoxide dismutase. | Integral for urea cycle and purine catabolism. |
| **[[Molybdenum]] (Mo)** | Xanthine oxidase. | Deficiency leads to **Hypouricemia**. |
| **[[Calcium]] (CaÂ²âº)** | [[Lipase]], Lecithinase. | Operates primarily as a metal-activated enzyme facilitator. |
| **[[Potassium]] (Kâº)** | Pyruvate kinase, [[Na+-K+ ATPase]]. | Essential for maintaining electrochemical gradients and terminal glycolysis. |

#### Mnemonics for Key Metalloenzymes

**To remember the crucial ZINC dependent enzymes:**
*Zinc Cures All Alcoholic Cravings Sometimes*
*   **C** = Carbonic anhydrase
*   **A** = ALA dehydratase
*   **A** = Alcohol dehydrogenase
*   **C** = Carboxypeptidase
*   **S** = [[Superoxide dismutase]] (Cytosolic)

**To remember the crucial COPPER dependent enzymes:**
*Copper needs TLC*
*   **T** = Tyrosinase
*   **L** = Lysyl oxidase
*   **C** = Cytochrome C oxidase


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

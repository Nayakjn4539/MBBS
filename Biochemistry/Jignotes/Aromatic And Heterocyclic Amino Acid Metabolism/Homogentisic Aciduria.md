---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 529
---
# Homogentisic Aciduria

### Homogentisic Aciduria (Alkaptonuria)

**[[Alkaptonuria]]**, also known as **Homogentisic Aciduria**, is a rare [[Inborn errors of metabolism|inborn error of metabolism]] affecting the catabolic pathway of the aromatic amino acids, [[Phenylalanine]] and [[Tyrosine]]. It is of great historical significance, as it was the first condition recognized by Sir Archibald Garrod as an "inborn error of metabolism" and is a classic member of Garrod's tetrad.

#### Biochemical Defect and Genetics
*   **Enzyme Defect:** Complete deficiency of **Homogentisate oxidase** (also known as Homogentisate 1,2-dioxygenase).
*   **Inheritance Pattern:** Autosomal recessive disorder.
*   **Pathogenic Accumulation:** The enzymatic block prevents the cleavage of the benzene ring of Homogentisic acid (homogentisate) into Maleylacetoacetate. This leads to a massive accumulation of Homogentisic acid in the blood, tissues, and its subsequent excretion in the urine.

> [!warning] Diagram Alert
> Flowchart showing the catabolic pathway of Tyrosine, highlighting the block at Homogentisate oxidase, the accumulation of Homogentisic acid, and its subsequent spontaneous oxidation into Benzoquinone acetate and Alkapton pigment

#### Pathophysiology
1.  **Accumulation:** Homogentisic acid builds up in cells and extracellular fluids.
2.  **Spontaneous Oxidation:** When exposed to oxygen, light, and an alkaline environment (such as standing urine), the colorless Homogentisic acid auto-oxidizes to **Benzoquinone acetate**.
3.  **Polymerization:** Benzoquinone acetate rapidly polymerizes to form a melanin-like, black-brown insoluble pigment known as **Alkapton**.
4.  **Tissue Deposition:** The Alkapton pigment has a high affinity for connective tissue and binds tightly to [[Alveolar-Capillary Membrane|collagen]], causing structural damage and discoloration.

#### Clinical Manifestations
The disease is typically benign in childhood and usually asymptomatic until the 3rd or 4th decade of life. The clinical presentation is defined by a classic triad:

1.  **Homogentisic Aciduria (Black Urine Disease):**
    *   The earliest sign, often noticed in infancy as dark staining of diapers.
    *   Freshly voided urine is normal in color but darkens (turns brownish-black) upon standing, exposure to air, or alkalinization.
2.  **Ochronosis:**
    *   The progressive deposition of black-brown Alkapton pigment in connective tissue, cartilage, and skin.
    *   Clinically visible as bluish-black discoloration of the [[sclera]], pinna of the ear, nasal cartilage, and intervertebral discs.
3.  **Ochronotic Arthritis:**
    *   Usually presents after age 40.
    *   Pigment deposition in the articular cartilage leads to cartilage brittleness, fragmentation, and severe, crippling [[osteoarthritis]].
    *   Commonly affects the large weight-bearing joints (knees, hips) and the spine (leading to a "bamboo spine" appearance on X-ray, similar to [[ankylosing spondylitis]]).

#### Diagnostic Laboratory Findings

| Test Name | Result / Observation | Biochemical Basis |
| :--- | :--- | :--- |
| **Visual Inspection of Urine** | Turns black on standing or upon alkalinization | Auto-oxidation and polymerization of Homogentisic acid to Alkapton. |
| **Benedict's Test** | Strongly Positive (Green/Orange/Red precipitate) | Homogentisic acid is a strong reducing agent. *Clinical trap: It may be misdiagnosed as [[Glycosuria]] or [[Diabetes mellitus]].* |
| **Ferric Chloride Test** | Positive (Transient blue-green color) | Detects the presence of aromatic ring compounds in the urine. |
| **Silver Nitrate Reduction Test** | Positive (Black precipitate) | Reduces silver nitrate to metallic silver due to reducing properties of Homogentisic acid. |
| **Gas Chromatography-Mass Spectrometry (GC-MS)** | Elevated levels of Homogentisic acid | Definitive quantitative diagnosis. |

> **Mnemonic for Alkaptonuria Clinical Features: "The 3 B's"**
> *   **B**lack Urine (on standing)
> *   **B**lack Connective Tissue (Ochronosis)
> *   **B**ad Joints (Arthritis in adulthood)

#### Management and Treatment
Although alkaptonuria is not typically life-threatening, the resulting arthritis is severely morbid. Treatment focuses on reducing the accumulation of Homogentisic acid:

*   **Dietary Modification:** Restriction of dietary Phenylalanine and Tyrosine (low-protein diet) to reduce the precursors of Homogentisic acid.
*   **Pharmacotherapy:** 
    *   **Nitisinone (NTBC):** A potent inhibitor of **4-hydroxyphenylpyruvate dioxygenase** (the enzyme upstream of homogentisate). This prevents the formation of Homogentisic acid, effectively halting the progression of ochronosis.
    *   **[[Vitamin C]] (Ascorbic Acid):** High doses are often administered because of its antioxidant properties, which help decrease the oxidation of Homogentisic acid to Benzoquinone acetate, although it does not prevent joint damage completely.
*   **Symptomatic Treatment:** Pain management for [[arthritis]]; joint replacement surgeries (e.g., knee or hip arthroplasty) in advanced stages.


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

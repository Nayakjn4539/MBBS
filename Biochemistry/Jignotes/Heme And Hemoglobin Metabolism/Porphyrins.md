---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 580
---

# Porphyrins

### Structure and Chemistry of Porphyrins

Porphyrins are complex, cyclic, and planar compounds that play a fundamental role in the metabolism of living organisms. They act as the central prosthetic group for several vital proteins, notably [[hemoglobin]] and [[cytochromes]]. 

*   **Basic Structure:** They are formed by the linkage of four pyrrole rings (labeled I, II, III, and IV).
*   **Linkages:** The pyrrole rings are joined together by four methenyl bridges (also called methylidene bridges, =CH-), designated as α, β, γ, and δ.
*   **Numbering:** The outer carbons of the four pyrrole rings that are not linked to the methenyl bridges are numbered 1 to 8. These positions serve as the attachment sites for various side chains.

> [!warning] Diagram Alert
> diagram showing the basic cyclic structure of a porphyrin ring composed of four pyrrole rings connected by methenyl bridges

### Side Chains and Major Types of Porphyrins

Different porphyrins vary based on the nature and arrangement of the side chains attached to the 1 through 8 positions of the pyrrole rings. The major side chains are:
*   **A** = Acetate ($-CH_2COO^-$)
*   **P** = Propionate ($-CH_2CH_2COO^-$)
*   **M** = Methyl ($-CH_3$)
*   **V** = Vinyl ($-CH=CH_2$)

There are three primary types of porphyrins in the human body, which differ in their side-chain compositions and water solubility:

| Porphyrin Type | Side Chains Present | Water Solubility |
| :--- | :--- | :--- |
| **Uroporphyrin** | Acetate (A) and Propionate (P) | Most water-soluble |
| **Coproporphyrin** | Methyl (M) and Propionate (P) | Intermediate solubility |
| **Protoporphyrin IX** | Methyl (M), Vinyl (V), and Propionate (P) | Least water-soluble |

***Mnemonic to remember the order of formation and side chains:***
**U** **C**an **P**roduce: **U**roporphyrin (A,P) → **C**oproporphyrin (M,P) → **P**rotoporphyrin (M,V,P). Notice how Acetate is decarboxylated to Methyl, and then some Propionates are oxidatively decarboxylated to Vinyls!

### Porphyrin Isomers (Type I vs. Type III)

Because the side chains can be arranged in different sequences around the tetrapyrrole ring, multiple isomers can exist.
*   **Type I Isomers:** The side chains are arranged symmetrically (e.g., A-P-A-P-A-P-A-P).
*   **Type III Isomers:** The side chains are arranged asymmetrically. The substitution pattern on the fourth pyrrole ring (Ring D) is reversed (e.g., A-P-A-P-A-P-**P-A**). 
*   *Clinical Significance:* Only **Type III porphyrins** (and their derivative, Protoporphyrin IX) are physiologically important and predominant in humans. 

### Porphyrinogens vs. Porphyrins

It is crucial to distinguish between the precursors and the final products in heme biosynthesis:
*   **Porphyrinogens:** These are the true biochemical intermediates in the synthesis of [[heme]]. They exist in a chemically reduced state and are **colorless**. 
*   **Porphyrins:** These are oxidized versions of porphyrinogens. The oxidation of the methylene bridges forms conjugated double bonds, making porphyrins highly **colored** compounds.

### Physical and Chemical Properties

**1. Formation of Metalloporphyrins**
Porphyrins readily bind metal ions to form complexes, with the metal coordinating to the nitrogen atoms of the four pyrrole rings.
*   **Heme (Ferroprotoporphyrin):** Contains ferrous iron ($Fe^{2+}$) at its center. Heme is the prosthetic group for hemoglobin, [[myoglobin]], [[cytochrome c]], [[cytochrome P450]], [[catalase]], and tryptophan pyrrolase.
*   **Chlorophyll:** A plant pigment containing magnesium ($Mg^{2+}$) at the center of the porphyrin ring.

> [!warning] Diagram Alert
> structure of heme showing protoporphyrin IX coordinating a central ferrous iron atom

**2. Optical Properties & The Soret Band**
When viewed through a spectroscope, all porphyrins exhibit a sharp, highly characteristic absorption band near 400 nm. This distinguishing feature is called the **Soret band**.

**3. Fluorescence**
When porphyrins are dissolved in strong mineral acids or organic solvents and illuminated by ultraviolet (UV) light, they emit a strong **red fluorescence**. This property is frequently used in clinical laboratories to detect small amounts of free porphyrins in urine, feces, or red blood cells.

### Applied and Clinical Biochemistry

**1. Photosensitivity in Porphyrias**
*   [[Porphyrias]] are a group of metabolic disorders caused by enzyme deficiencies in the heme biosynthesis pathway, leading to the accumulation of porphyrinogens.
*   In the skin, these accumulated colorless porphyrinogens spontaneously oxidize in the presence of light into colored porphyrins.
*   These porphyrins are photosensitizing molecules. When exposed to visible light (around 400 nm), they become excited and react with molecular oxygen to form highly reactive **superoxide radicals**. 
*   These oxygen radicals cause severe oxidative damage to cell membranes and lysosomes, releasing destructive proteolytic enzymes that cause blistering skin lesions, scarring, and severe pruritus (itching and burning).

**2. Cancer Phototherapy (Photodynamic Therapy)**
*   The unique photodynamic properties of porphyrins are utilized therapeutically in oncology. 
*   Tumors selectively take up more porphyrins than normal healthy tissues.
*   By administering hematoporphyrin (or related compounds) to a patient and then exposing the tumor to an argon laser, the localized porphyrins become excited and produce targeted cytotoxic free radicals that destroy the tumor cells.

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

---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 56
---
# Classification of amino acids

### Classification Based on Structure 

[[Amino acids]] can be classified according to their chemical structure and the functional groups present in their side chains (R groups). 

*   **[[Aliphatic amino acids]] (Monoamino monocarboxylic acids):** Contain simple aliphatic side chains.
    *   *Simple:* [[Glycine]], [[Alanine]]
    *   *Branched-chain:* [[Valine]], [[Leucine]], [[Isoleucine]]
*   **Hydroxy amino acids:** Contain a hydroxyl (-OH) group in their side chain.
    *   [[Serine]], [[Threonine]], [[Tyrosine]] (also an aromatic amino acid).
*   **Sulfur-containing amino acids:** Contain sulfur atoms.
    *   [[Cysteine]] (contains a sulfhydryl group), [[Methionine]] (contains a thioether linkage).
*   **Acidic amino acids (Monoamino dicarboxylic acids):** Contain an extra carboxyl (-COOH) group.
    *   [[Aspartic acid]] (Aspartate), [[Glutamic acid]] (Glutamate).
*   **Amides of acidic amino acids:**
    *   [[Asparagine]] (amide of aspartate), [[Glutamine]] (amide of glutamate).
*   **Basic amino acids (Diamino monocarboxylic acids):** Contain an extra amino group, rendering them highly basic.
    *   [[Lysine]], [[Arginine]] (contains a guanidino group), [[Histidine]] (contains an imidazole ring).
*   **Aromatic amino acids:** Contain a benzene or aromatic ring.
    *   [[Phenylalanine]], Tyrosine (contains a phenol ring), [[Tryptophan]] (contains an indole ring).
*   **Imino acids (Heterocyclic):** The alpha-amino nitrogen forms a rigid pyrrolidine ring, forming a secondary amino group.
    *   [[Proline]].

> [!warning] Diagram Alert
> flowchart showing the structural classification of the 20 standard amino acids based on their side chain functional groups

### Classification Based on Side Chain Character (Polarity)

This classification evaluates the interaction of the amino acid side chains with water at physiological pH.

| Polarity Classification | Description & Interactions | Examples |
| :--- | :--- | :--- |
| **Non-polar (Hydrophobic) amino acids** | Have no charge on the 'R' group. Water-hating; usually cluster in the interior of globular proteins. | Alanine, Leucine, Isoleucine, Valine, Methionine, Phenylalanine, Tryptophan, Proline. |
| **Polar amino acids with no charge** | Uncharged at physiological pH but possess groups (hydroxyl, sulfhydryl, amide) that participate in hydrogen bonding. | Glycine, Serine, Threonine, Cysteine, Glutamine, Asparagine, Tyrosine. |
| **Polar amino acids with positive charge** | Highly hydrophilic. Have a net positive charge at physiological pH due to extra amino groups. | Lysine, Arginine, Histidine. |
| **Polar amino acids with negative charge** | Highly hydrophilic. Have a net negative charge at physiological pH due to extra carboxyl groups. | Aspartic acid, Glutamic acid. |

> **Mnemonic for Charged Amino Acids:** 
> **ABC** = **A**cidic and **B**asic amino acids are **C**harged. All others are uncharged (either polar or non-polar).

### Classification Based on Metabolic Fate

The carbon skeleton of amino acids can serve as a precursor for the synthesis of [[glucose]] (glycogenic) or fat/[[ketone bodies]] (ketogenic). 

| Metabolic Fate | Description | Amino Acids |
| :--- | :--- | :--- |
| **Purely Ketogenic** | Degraded to acetyl-CoA or acetoacetate; diverted for the formation of fat or ketone bodies. | Leucine, Lysine. |
| **Both Glucogenic and Ketogenic** | Precursors for both glucose and fat synthesis. | Phenylalanine, Isoleucine, Tyrosine, Tryptophan. |
| **Purely Glucogenic** | Carbon skeleton is degraded to pyruvate or TCA cycle intermediates (e.g., oxaloacetate) for gluconeogenesis. | Remaining 14 amino acids (e.g., Alanine, Aspartate, Glycine, Serine, Valine, etc.). |

> **Mnemonic for Metabolic Fate:**
> *   **Purely Ketogenic:** Start with **L** (**L**eucine, **L**ysine).
> *   **Both Glucogenic & Ketogenic:** **PITT** (**P**henylalanine, **I**soleucine, **T**yrosine, **T**ryptophan).
> *   *All the rest are purely glucogenic!*

### Classification Based on Nutritional Requirements

Amino acids are classified by whether the human body can synthesize them in sufficient quantities to support growth and maintenance. 

**1. Essential (Indispensable) Amino Acids**
These cannot be synthesized by the human body and *must* be supplied through the diet. A deficiency impairs protein synthesis and leads to negative nitrogen balance.
*   Methionine, Threonine, Tryptophan, Valine, Isoleucine, Leucine, Phenylalanine, Lysine.

**2. Semi-Essential Amino Acids**
These are synthesized in the body, but the rate of synthesis is inadequate to support rapid growth. They are essential in growing children, pregnancy, and lactating women.
*   Arginine, Histidine.

**3. Non-Essential (Dispensable) Amino Acids**
These can be synthesized by the body in adequate amounts from other metabolic intermediates and are not strictly required in the diet.
*   Alanine, Asparagine, Aspartic acid, Cysteine, Glutamine, Glutamic acid, Glycine, Proline, Serine, Tyrosine.

> **Mnemonic for Essential & Semi-Essential Amino Acids:**
> **PVT. TIM HALL** 
> **P**henylalanine, **V**aline, **T**hreonine, **T**ryptophan, **I**soleucine, **M**ethionine, **H**istidine*, **A**rginine*, **L**eucine, **L**ysine. 
> *(Note: **H**istidine and **A**rginine are the semi-essential ones).*
> 
> *Alternative Mnemonic:* **MeTT VIL PHLY** (Read as: "Met will fly" - **Me**thionine, **T**hreonine, **T**ryptophan, **V**aline, **I**soleucine, **L**eucine, **PH**enylalanine, **LY**sine).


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

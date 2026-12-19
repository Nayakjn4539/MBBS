---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 148
---
# Pepsin

### Pepsin Overview

Pepsin is a critical digestive protease and a classic example of a functioning hydrolase within human gastrointestinal physiology. Secreted initially in an inactive form to prevent autolysis of the gastric lining, it plays an essential role in the initial stages of protein digestion.

#### Biological Classification and Properties
*   **Enzyme Class:** Hydrolase (specifically an [[Digestion of Proteins|endopeptidase]]).
*   **Source:** Secreted by the [[chief cells]] (zymogenic cells) of the stomach.
*   **Proenzyme (Zymogen):** Synthesized and secreted as an inactive precursor called pepsinogen (or pepsinogen A).
*   **Optimum pH:** Highly acidic, around pH 2.0 (making it an acid-stable enzyme). It becomes inactive at a neutral or alkaline pH.
*   **Amino Acid Composition:** The enzyme structure is notably rich in acidic amino acids.

> [!warning] Diagram Alert
> Flowchart demonstrating the secretion of pepsinogen from gastric chief cells and its subsequent activation to pepsin in the presence of stomach HCl

#### Mechanism of Activation
Pepsinogen contains extra amino acid sequences that mask its [[active site]] and keep it catalytically inactive within the [[pancreas]] and gastric mucosa. 
1. **Initial Trigger:** When dietary proteins enter the stomach, the highly acidic environment created by [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] (HCl) initiates a conformational change in the zymogen.
2. **Autocatalysis:** This conformational change exposes the active site, allowing the pepsinogen to cleave its own masking peptide sequence. 
3. **Amplification:** Once active pepsin is formed, it rapidly acts on other pepsinogen molecules to convert them into active pepsin (a process known as autoactivation or autocatalysis). 

#### Catalytic Function and Substrate Specificity 
*   **Primary Role:** Pepsin begins the digestion of dietary proteins by hydrolyzing internal peptide bonds, releasing smaller polypeptides and a few free amino acids. 
*   **Digestion of Milk:** In adults, pepsin is the primary enzyme responsible for the digestion of milk protein (casein), whereas [[rennin]] serves this function in infants.
*   **Substrate Specificity:** It preferentially catalyzes the hydrolysis of peptide bonds formed by the carboxyl groups of specific bulky, hydrophobic, or aromatic amino acids. 
    *   *Target Amino Acids:* [[Phenylalanine]] (Phe), [[Tyrosine]] (Tyr), [[Tryptophan]] (Trp), [[Leucine]] (Leu), and [[Methionine]] (Met).

> **Mnemonic for Pepsin's Target Amino Acids:**
> **P**epsin **M**akes **L**ittle **T**hings **T**iny!
> **P**henylalanine, **M**ethionine, **L**eucine, **T**yrosine, **T**ryptophan.

#### Clinical and Diagnostic Significance

| Clinical Aspect | Description & Significance |
| :--- | :--- |
| **Therapeutic Enzyme Replacement** | Prepared pepsin (often combined with other enzymes like [[trypsin]], [[lipase]], and amylase) is used therapeutically in gastrointestinal tract disorders to aid digestion, particularly in conditions where native gastric secretions are impaired. |
| **Gastric Analysis** | Measurement of gastric acidity and pepsin/pepsinogen levels is used to evaluate gastric function. |
| **Achylia Gastrica** | A severe clinical condition characterized by the total absence of both free acidity (HCl) and pepsin in the gastric juice. |
| **Advanced Protein Malnutrition** | In states of advanced deficiency disease or starvation, the tissue synthesis of enzymes drops, leading to decreased pepsinogen levels in gastric secretions, further impairing nutrient absorption. |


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

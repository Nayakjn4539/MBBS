---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 77
---

# Cysteine

### Chemistry and Classification of Cysteine

Cysteine is a biologically crucial, sulfur-containing standard amino acid. 

*   **Nutritional Classification:** Non-essential amino acid (synthesized within the human body).
*   **Metabolic Classification:** Glucogenic amino acid (catabolized into [[Pyruvate]], which can act as a substrate for [[Gluconeogenesis]]).
*   **Structural Characteristics:** Contains a highly reactive sulfhydryl group (also known as a thiol or thioalcohol group, -SH). 
*   **Cysteine vs. Cystine:** When two Cysteine molecules undergo oxidation, they condense via a disulfide bond to form Cystine. This reaction is reversible via reduction. 

### Biosynthesis of Cysteine (Transsulfuration Pathway)
Cysteine is synthesized from two other amino acids: [[Methionine]] (which provides the sulfur atom) and [[Serine]] (which provides the carbon skeleton). 

> [!warning] Diagram Alert
> Flowchart showing the transsulfuration pathway from Methionine to Cysteine

**Steps of Synthesis:**
1.  **Activation of Methionine:** Methionine is converted to [[S-Adenosylmethionine]] (SAM), which then donates its methyl group to become S-Adenosylhomocysteine (SAH). SAH is hydrolyzed to form [[One-Carbon Metabolism|Homocysteine]].
2.  **Condensation:** Homocysteine condenses with Serine to form Cystathionine. 
    *   **Enzyme:** Cystathionine beta-synthase
    *   **Coenzyme:** Pyridoxal phosphate (PLP / Vitamin B6)
3.  **Cleavage:** Cystathionine is cleaved to form Cysteine and Homoserine.
    *   **Enzyme:** Cystathionase (also known as Cystathionine gamma-lyase)
    *   **Coenzyme:** Pyridoxal phosphate (PLP / Vitamin B6)

### Metabolic Fate and Degradation
*   **Catabolism:** Cysteine is primarily catabolized into Pyruvate, explaining its glucogenic nature. 
*   **Sulfur Fate:** The sulfur group is released as sulfate, which can be excreted in the urine or activated using [[Adenosine triphosphate]] (ATP) to form Phosphoadenosyl phosphosulfate (PAPS). PAPS is an active sulfate donor utilized in the synthesis of [[glycosaminoglycans]], [[glycolipids]], and in hepatic detoxification reactions.

### Specialized Products Derived from Cysteine
Cysteine is a vital precursor for various physiologically active compounds:

| Biologically Active Product | Role / Significance |
| :--- | :--- |
| **[[Glutathione]] (GSH)** | A tripeptide (gamma-glutamyl-cysteinyl-glycine). The sulfhydryl group of cysteine is the active "business" part of the molecule. Acts as a major intracellular antioxidant, maintains red blood cell membrane integrity, reduces methemoglobin, and participates in amino acid transport (Meister's cycle). |
| **[[Infant Feeding and Breastfeeding\|Taurine]]** | Formed by the oxidation and decarboxylation of Cysteine. Taurine conjugates with [[cholic acid]] in the liver to form taurocholic acid, a major bile salt essential for lipid digestion. |
| **Coenzyme A (CoA)** | Cysteine contributes the sulfhydryl functional group vital for the formation of Coenzyme A, which carries acyl groups in metabolism. |
| **Beta-mercaptoethanolamine** | Produced directly by the decarboxylation of Cysteine. |
| **Disulfide bonds in Proteins** | Readily forms interchain and intrachain disulfide bonds which stabilize the secondary, tertiary, and quaternary structures of proteins (e.g., [[Insulin]], [[Immunoglobulins]], and Keratin). |

> **Anti-Ageing Note:** Cysteine and Taurine are known to decrease cellular ageing due to their antioxidant properties. Severe ageing processes are sometimes colloquially referred to as "Cysteine deficiency syndrome".

### Metabolic Disorders Associated with Cysteine/Cystine

#### 1. Cystinuria (Cystine-lysinuria)
*   **Defect:** An autosomal recessive inherited defect in the dibasic amino acid transporter located in the renal tubules and [[intestinal mucosa]].
*   **Pathology:** The kidney tubules fail to reabsorb specific amino acids, leading to their massive excretion in the urine.
*   **Excreted Amino Acids:** **C**ystine, **O**rnithine, **L**ysine, **A**rginine. 
    *   *Mnemonic:* **COAL** (These four share the same renal transporter).
*   **Clinical Presentation:** Because Cystine is relatively insoluble, its high concentration in urine leads to precipitation, causing the formation of hexagonal Cystine stones in the kidneys and urinary tract (urolithiasis). 
*   **Diagnosis:** Identified via a positive Cyanide nitroprusside test and microscopic identification of flat, hexagonal crystals.
*   **Treatment:** High fluid intake, alkalinization of urine (improves solubility), and dietary restriction of Methionine and sodium. Severe cases may require Penicillamine (which forms a more soluble complex).

#### 2. Cystinosis (Cystine Storage Disease)
*   **Defect:** A rare lysosomal storage disorder caused by a mutation in the *CTNS* gene, which encodes Cystinosin (an H+-driven lysosomal cystine transporter).
*   **Pathology:** Defective transport leads to the accumulation of Cystine crystals within the lysosomes of cells across major organs (kidneys, eyes, liver, bone marrow, and brain).
*   **Clinical Presentation:** Causes Fanconi syndrome (generalized proximal tubular dysfunction resulting in severe loss of water, sodium, potassium, amino acids, and glucose), photophobia (corneal opacity), poor growth, and eventually end-stage [[Acute renal failure|renal failure]] by childhood.
*   **Diagnosis:** Measurement of white blood cell cystine levels.
*   **Treatment:** Specific targeted therapy with Cysteamine, which cleaves cystine to form cysteine and cysteamine-cysteine mixed disulfides that can exit the lysosome.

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

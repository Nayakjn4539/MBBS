---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 21
---

# Peroxisomes

### Structure and Origin of Peroxisomes
Peroxisomes, also known as microbodies, are membrane-bound intracellular organelles that are approximately 0.5 µm in diameter. They contain a dense peroxisomal matrix that houses more than 50 different enzymes involved in various metabolic reactions. 
*   **Protein Targeting:** Proteins destined for the [[Peroxisomes|peroxisome]] are directed by a unique signal sequence and are transported into the organelle with the help of specialized protein chaperones known as peroxins. 
*   **Origin:** Unlike [[lysosomes]] which bud from the [[Golgi apparatus]], peroxisomes are formed either through self-replication or by budding directly from the [[Cytoplasm and its organelles|smooth endoplasmic reticulum]]. 

> [!warning] Diagram Alert
> structural comparison and origin pathways of peroxisomes versus lysosomes within a eukaryotic cell

### Key Enzymes and Metabolic Functions
The peroxisomal matrix is essential for the metabolism of lipids, purines, amino acids, cholesterol, and bile acids. Their primary functional capabilities revolve around the generation and degradation of highly reactive oxygen species and specialized lipid synthesis.

**1. Regulation of Hydrogen Peroxide (H2O2)**
*   **[[Oxidases]]:** These enzymes combine oxygen with hydrogen ions derived from various intracellular chemicals to generate [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] ($H_2O_2$), a highly reactive and oxidizing free radical.
*   **[[Catalase]]:** This abundant enzyme functions to either degrade the generated $H_2O_2$ or utilize it to safely oxidize and neutralize other poisonous substances in the cell.

**2. Detoxification**
*   Peroxisomes play a massive role in cellular detoxification via the action of catalase. 
*   For example, approximately half of the ingested alcohol (ethanol) consumed by a person is detoxified and oxidized into acetaldehyde by the peroxisomes within liver cells (hepatocytes).

**3. Oxidation of Fatty Acids**
*   A major function of peroxisomes is the catabolism and oxidation of long-chain fatty acids and very long-chain fatty acids (VLCFAs) to generate energy and metabolic intermediates.

**4. Synthesis of Plasmalogens**
*   Peroxisomes are responsible for the synthesis of [[plasmalogens]]. 
*   Plasmalogens are critical phospholipid components that are abundantly found in the myelin sheath of nerve fibers, ensuring proper neuronal conduction. 

**5. Other functions**
*   They produce luciferase, an enzyme widely recognized for generating bioluminescence (e.g., the glow in fireflies).

> **Mnemonic for Peroxisome Functions: C-A-L-P**
> *   **C**atalase degrades $H_2O_2$
> *   **A**lcohol detoxification (to acetaldehyde)
> *   **L**ong-chain and Very-long-chain fatty acid oxidation
> *   **P**lasmalogen synthesis (for myelin)

### Peroxisomes vs. Lysosomes
Although physically similar, peroxisomes and lysosomes possess distinctly different origins and biochemical profiles.

| Feature | Peroxisomes | Lysosomes |
| :--- | :--- | :--- |
| **Origin** | Self-replication or budding from smooth endoplasmic reticulum | Budding from the Golgi apparatus |
| **Primary Enzymes** | Oxidases and catalase | Acid hydrolases (e.g., acid phosphatase) |
| **Core Function** | Oxidation of [[fatty acids]], detoxification, $H_2O_2$ metabolism, | Autophagy, phagocytosis, destruction of debris |

### Clinical Significance: Peroxisomal Disorders
Deficiencies in peroxisomal enzymes or transport proteins lead to the toxic accumulation of metabolites, most notably very long-chain fatty acids (VLCFAs), which can cause severe multi-organ dysfunction, especially in the [[central nervous system]] (CNS). 

*   **Zellweger Syndrome:** A severe disorder caused by a mutation in the *PEX* genes (which code for peroxins). This mutation halts peroxisome synthesis and prevents enzyme import, leading to a massive systemic accumulation of VLCFAs. Clinical features include severe neurological impairment, hepatomegaly, and early death.
*   **Adrenoleukodystrophy (ALD):** Caused by a genetic defect in specific peroxisomal transport proteins. It results in defective oxidation and subsequent accumulation of VLCFAs, leading to progressive neurological impairment and demyelination.
*   **Refsum's Disease:** Caused by a defect in the enzyme phytanyl CoA α-hydroxylase. It presents with defective oxidation and toxic accumulation of phytanic acid.
*   **Free Radical Disorders:** Conditions mediated by free radical damage, such as [[vitiligo]], can be therapeutically targeted using pseudocatalase (a commercial/drug form of catalase) to help neutralize excess oxidative stress.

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

---
status: pending
tags: []
subject: Biochemistry
topic: Medium Chain Fatty Acids
up: 436
---
# Very Long chain Fatty Acids

### Overview of Very Long Chain Fatty Acids (VLCFAs)

Very long chain fatty acids (VLCFAs) are highly specialized [[lipids]] characterized by hydrocarbon chains containing 20 or more carbon atoms. While standard long-chain fatty acids are primarily utilized for energy, VLCFAs play indispensable roles in the structural integrity of the [[central nervous system]] and the formation of [[sphingomyelin]]. 

#### Major Very Long Chain Fatty Acids in the Human Body
The synthesis, elongation, and structural incorporation of VLCFAs are tightly regulated. Some of the most clinically and structurally significant VLCFAs include:

| Fatty Acid Name | Structure/Carbon Count | Primary Location & Significance |
| :--- | :--- | :--- |
| **[[Docosahexaenoic acid]] (DHA)** | 22 carbons, 6 double bonds (PUFA) | Synthesized from [[linolenic acid]]; highly concentrated in the [[retina]] and brain. Crucial for visual and neurodevelopment. |
| **Eicosapentaenoic acid (EPA)** | 20 carbons, 5 double bonds (PUFA) | Present in fish oils; plays a major role in producing anti-inflammatory [[eicosanoids]]. |
| **Lignoceric acid** | 24 carbons, saturated | Major component of brain lipids and sphingomyelin. |
| **Nervonic acid** | 24 carbons, 1 double bond (MUFA) | Found in substantial quantities in white matter and myelin sheaths. |
| **Cerebronic acid** | 24 carbons, saturated hydroxy acid | Structurally important hydroxy fatty acid concentrated in the brain. |

---

### Metabolism and Oxidation of VLCFAs

Due to their extreme length, VLCFAs cannot be oxidized directly in the [[mitochondria]] like standard medium- or long-chain fatty acids. Instead, they require a specialized, multi-compartmental metabolic pathway. 

> [!warning] Diagram Alert
> Flowchart demonstrating the transport of VLCFAs into peroxisomes, initial shortening via beta oxidation yielding hydrogen peroxide, and subsequent transfer of shortened chain fatty acids to the mitochondria

#### 1. Peroxisomal Beta-Oxidation
*   **Initial Site:** The degradation of VLCFAs is initiated exclusively inside [[peroxisomes]].
*   **The Process:** They undergo a modified beta oxidation pathway. The fatty acid chain is progressively shortened two carbons at a time.
*   **Energy Yield Difference:** Unlike mitochondrial oxidation, the initial dehydrogenation step in the peroxisomes donates electrons directly to molecular oxygen ($O_2$) instead of the [[electron transport chain]]. This generates highly reactive [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]] ($H_2O_2$) rather than [[Adenosine Triphosphate|ATP]].

#### 2. Mitochondrial Transfer
*   Once the VLCFA is trimmed down to a shorter length (typically 18 carbons or octanoyl-CoA), the shortened fatty acyl-CoA molecules exit the peroxisomes.
*   These shortened chains are shuttled into the mitochondria where standard beta oxidation resumes to efficiently produce ATP.

---

### Clinical Pathology: Peroxisomal Disorders

Disorders in VLCFA metabolism are termed peroxisomal biogenesis disorders or peroxisomal oxidation defects. Because VLCFAs are essential for myelination, their pathological accumulation causes severe, often fatal, neurodegeneration.

#### Zellweger Syndrome (Cerebrohepatorenal Syndrome)
*   **Pathogenesis:** An autosomal recessive condition caused by a failure in the peroxisome targeting sequence. Proteins and enzymes are not correctly transported into the peroxisomes, leaving them "empty" or completely absent.
*   **Biochemical Result:** A massive accumulation of VLCFAs and phytanic acid in the brain, liver, and kidneys.
*   **Clinical Features:** 
    *   Severe [[Somatotropes|intellectual disability]] and neurological impairment.
    *   Distinctive dysmorphic facial features closely resembling [[Down syndrome]] (e.g., mongoloid facies, hypertelorism, frontal bossing, unslanting palpebral fissures).
    *   Fatal in early infancy/childhood.

#### Adrenoleukodystrophy (ALD)
*   **Pathogenesis:** A defect resulting in the insufficient oxidation of VLCFAs specifically, due to a deficiency in peroxisomal matrix proteins.
*   **Biochemical Result:** Progressive accumulation of VLCFAs, which aggressively destroys the myelin sheaths within the central nervous system.
*   **Clinical Features:** Rapid, progressive degeneration of the brain, kidneys, and liver.
*   **Management/Therapeutics:** Dietary restriction combined with Lorenzo's oil (a 4:1 mixture of glyceryl trioleate and glyceryl trierucate) is used therapeutically to competitively inhibit the elongation of fatty acids into VLCFAs.

> **Mnemonic for Peroxisomal Disorders:** 
> **ZAP** the VLCFAs!
> **Z** = Zellweger Syndrome
> **A** = Adrenoleukodystrophy
> **P** = Peroxisomes (Site of VLCFA oxidation)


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

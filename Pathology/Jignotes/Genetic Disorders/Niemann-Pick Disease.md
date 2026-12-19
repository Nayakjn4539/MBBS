---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 107
---

# Niemann-Pick Disease

Niemann-Pick disease is a group of autosomal recessive [[lysosomal storage diseases]] characterized by the abnormal accumulation of complex lipids (primarily [[sphingomyelin]] and [[cholesterol]]) within the [[lysosomes]] of cells, particularly those of the [[mononuclear phagocyte system]].

#### Classification and Etiopathogenesis
The disorder is broadly classified into three main types based on the underlying biochemical and genetic defects:

**1. Niemann-Pick Disease Type A (Classic Infantile Form)**
*   **Enzyme Deficiency:** Severe deficiency of acid sphingomyelinase.
*   **Genetics:** Missense mutation in the SMPD1 gene mapped to chromosome 11p15.4. It is an imprinted gene (preferentially expressed from the maternal chromosome). High prevalence in Ashkenazi Jews.
*   **Pathogenesis:** Almost complete lack of enzyme activity leads to massive accumulation of sphingomyelin in the reticuloendothelial system and the [[central nervous system]].

**2. Niemann-Pick Disease Type B (Visceral Form)**
*   **Enzyme Deficiency:** Partial or milder deficiency of acid sphingomyelinase.
*   **Genetics:** Also linked to mutations in the SMPD1 gene on chromosome 11p15.4.
*   **Pathogenesis:** Residual enzyme activity is sufficient to prevent neurological damage, but sphingomyelin still accumulates in the visceral organs. 

**3. Niemann-Pick Disease Type C**
*   **Defect:** Primary defect in non-enzymatic lipid transport (cholesterol trafficking), *not* an enzyme deficiency.
*   **Genetics:** Mutations in the NPC1 gene (95% of cases, codes for a membrane-bound protein) or NPC2 gene (codes for a soluble protein).
*   **Pathogenesis:** Defective transport of free cholesterol from lysosomes to the [[cytoplasm]] leads to the intracellular accumulation of cholesterol and [[glycosphingolipids]] in multiple organs.

> [!warning] Diagram Alert
> Flowchart illustrating the normal breakdown of sphingomyelin by sphingomyelinase versus the blocked pathway in Niemann-Pick Disease Types A and B, alongside the defective cholesterol transport mechanism in Type C

#### Clinical Features

| Feature | Type A | Type B | Type C |
| :--- | :--- | :--- | :--- |
| **Onset** | Early infancy | Later childhood / Adulthood | Variable (Neonatal to adult) |
| **Enzyme/Defect** | Acid sphingomyelinase (<1% activity) | Acid sphingomyelinase (mutant, partial activity) | NPC1 protein / NPC2 protein (Cholesterol transport) |
| **Neurological Signs** | Severe, progressive neurodegeneration, profound mental retardation, death by age 3. | Absent. Normal central nervous system function. | Progressive neurological damage (ataxia, vertical supranuclear gaze palsy, [[dystonia]], dysarthria, psychomotor regression). |
| **Visceral Signs** | Massive [[Chronic Liver Disease\|hepatosplenomegaly]], progressive wasting. | Massive hepatosplenomegaly, organomegaly, survival into adulthood. | Hydrops fetalis, neonatal hepatitis, mild to moderate hepatosplenomegaly. |
| **Eye Findings** | Cherry-red spot in the [[macula]] (in approx. 50% of cases). | Usually absent. | Vertical supranuclear gaze palsy is a hallmark. |

#### Morphological Features (Gross and Microscopic)

*   **Gross Pathology:**
    *   Massive enlargement of the [[spleen]] (up to 10 times normal weight), liver, and [[lymph nodes]].
    *   Affected organs appear pale, firm, and yellowish-white.
    *   *In Type A:* Brain exhibits marked atrophy, widened sulci, and narrowed gyri due to neuronal damage.
*   **Light Microscopy:**
    *   **Foam cells / Niemann-Pick cells:** The hallmark finding. Markedly enlarged [[macrophages]] (up to 90 µm in diameter) distended by innumerable small, uniform vacuoles containing sphingomyelin and cholesterol, imparting a bubbly or "foamy" appearance to the cytoplasm.
    *   Found abundantly in the bone marrow, spleen, liver ([[Kupffer cells]] and [[Bilirubin Metabolism|hepatocytes]]), and lymph nodes.
    *   *In Type A:* Neurons are ballooned with cytoplasmic vacuoles. 
*   **Electron Microscopy (EM):**
    *   Vacuoles are recognized as engorged secondary lysosomes.
    *   Pathognomonic **Zebra bodies**: Concentric, lamellated myelin figures composed of parallel lipid layers inside the lysosomes.

#### Diagnosis
*   **Biochemical Assays:** Measurement of sphingomyelinase activity in peripheral blood leukocytes, cultured [[Scleroderma|fibroblasts]], or bone marrow biopsy.
*   **Genetic Testing:** DNA analysis for specific mutations (identifies homozygotes and heterozygote carriers).
*   **Histopathology:** Demonstration of foamy macrophages and zebra bodies on EM.

> **Mnemonic for Niemann-Pick Disease:**
> **"No man picks his nose with his Sphinger"**
> *   **Niemann-Pick** disease 
> *   Deficiency of **Sphing**omyelinase
> 
> **"A B C of Niemann-Pick"**
> *   **A:** **A**cute / **A**ggressive / **A**shkenazi Jews (Severe CNS and visceral involvement).
> *   **B:** **B**enign (Visceral involvement only, brain is spared).
> *   **C:** **C**holesterol transport defect.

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

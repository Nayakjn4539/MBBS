---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 494
---

# Homocystinurias

Homocystinurias represent a group of autosomal recessive inborn errors of metabolism affecting sulfur-containing amino acids, specifically involving the metabolic pathways of [[methionine]] and [[One-Carbon Metabolism|homocysteine]]. These disorders are characterized by the toxic accumulation of homocysteine and its oxidized dimer, homocystine, in the blood, tissues, and urine. Normal blood homocysteine levels range from 5-15 Âµmol/L; in homocystinurias, this can elevate 50 to 100 times above normal.

> [!warning] Diagram Alert
> Metabolic pathway showing the conversion of Methionine to Homocysteine and subsequently to Cysteine, highlighting the specific enzymatic blocks responsible for the different types of Homocystinurias

#### Classification and Biochemical Defects

There are four primary types of homocystinurias, classified based on the specific enzymatic or transport defect in the metabolic pathway. 

| Type | Defective Enzyme / Mechanism | Biochemical Findings | Key Distinguishing Features |
| :--- | :--- | :--- | :--- |
| **Type I (Classical)** | Cystathionine beta-synthase (CBS) deficiency | Elevated methionine, elevated homocysteine, low [[cysteine]] | Most common type. Presents with classic skeletal and ocular symptoms. No [[megaloblastic anemia]]. |
| **Type II** | N5,N10-methylene tetrahydrofolate reductase (MTHFR) deficiency | Elevated homocysteine, low/normal methionine | Impaired remethylation of homocysteine. **No** megaloblastic anemia. |
| **Type III** | Defect in methylcobalamin formation / Methionine synthase deficiency | Elevated homocysteine, low/normal methionine | Due to an inability to utilize [[Vitamin B12\|vitamin B12]]. Presents with megaloblastic anemia. |
| **Type IV** | Defective intestinal absorption of vitamin B12 | Elevated homocysteine, low/normal methionine | Acquired or genetic absorption defect. |

#### Clinical Manifestations

The clinical presentation of classical [[Homocystinurias|homocystinuria]] shares several features with [[Marfan syndrome]], making clinical differentiation crucial. The multi-systemic damage is largely caused by homocysteine interfering with collagen cross-linking and causing endothelial dysfunction.

*   **Ocular:** [[Ectopia lentis]] (subluxation of the ocular lens), which typically displaces *downward and inward* (unlike Marfan syndrome where it is upward). Patients also suffer from severe myopia, cataracts, and optic atrophy. 
*   **Skeletal:** Marfanoid habitus (tall and thin stature with elongated limbs), arachnodactyly (spider-like fingers), pectus excavatum or carinatum, high-arched palate, and generalized [[osteoporosis]].
*   **Vascular:** Life-threatening thromboembolism (both arterial and venous). Homocysteine activates Hageman's factor and increases platelet adhesiveness, predisposing patients to premature [[Myocardial Infarction)|myocardial infarction]], [[Stroke and Rheumatic Heart Disease|stroke]], and deep vein thrombosis.
*   **Neurological:** Progressive mental retardation (intellectual disability), developmental delay, and psychiatric disturbances. (Note: Intelligence is usually normal in Marfan syndrome).
*   **Dermatological:** Fair complexion, blue eyes, and a peculiar malar flush. 

> **Mnemonic for Classic Homocystinuria Features: HOMOCYSTINE**
> **H**ypercoagulability (Thromboembolism)
> **O**steoporosis
> **M**ental retardation
> **O**cular signs (Ectopia lentis - downward displacement)
> **C**ardiovascular diseases
> **Y**ields marfanoid habitus 
> **S**pider fingers (Arachnodactyly)
> **T**hin and tall stature
> **I**nheritance (Autosomal Recessive)
> **N**itroprusside test positive
> **E**ssential amino acid becomes Cysteine

#### Laboratory Diagnosis

1.  **[[Cyanide-nitroprusside test]]:** A rapid screening test used on freshly voided urine. Sodium cyanide reduces homocystine to homocysteine, which then reacts with sodium nitroprusside to yield a characteristic **magenta-red color**. 
2.  **Amino Acid Screening:** High-performance liquid chromatography (HPLC) or tandem mass spectrometry (MS/MS) reveals elevated plasma and urinary homocysteine. In Type I, methionine is also elevated, while cystine levels are drastically reduced. 
3.  **Enzyme Assays:** Measurement of cystathionine beta-synthase activity in liver biopsy specimens or cultured skin fibroblasts. 
4.  **Genetic Testing:** DNA mutation analysis to confirm genetic defects in the *CBS* or *MTHFR* genes.

#### Treatment and Management 

The treatment strategy aims to reduce plasma homocysteine levels and prevent thromboembolic and neurological complications. 

1.  **Vitamin Supplementation:**
    *   **[[Vitamin B6|Pyridoxine]] (Vitamin B6):** Administered in high doses (200-1,000 mg/day). Pyridoxine is the essential cofactor for cystathionine beta-synthase. Nearly half of Type I patients respond dramatically to this therapy.
    *   **[[Folic Acid|Folic acid]] & Vitamin B12:** Given to enhance the alternative remethylation pathway, driving the conversion of homocysteine back into methionine.
2.  **Dietary Modifications:**
    *   **Methionine Restriction:** A specialized diet low in methionine is required, especially for pyridoxine-unresponsive patients.
    *   **Cysteine Supplementation:** Because the metabolic block prevents the synthesis of cysteine, it becomes a nutritionally essential amino acid for these patients and must be supplied in the diet.
3.  **Alternative Methyl Donors:**
    *   **Betaine (Trimethylglycine):** Administered to lower homocysteine levels by providing an alternative methyl group to remethylate homocysteine into methionine (independent of the folate/B12 pathway).
4.  **Endothelial Protection:**
    *   High doses of **[[Vitamin C]]** (1 g/day) may be administered to improve endothelial function and protect against oxidative damage caused by elevated homocysteine levels.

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

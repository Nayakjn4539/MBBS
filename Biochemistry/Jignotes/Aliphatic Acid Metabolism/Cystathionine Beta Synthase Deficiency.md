---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 495
---

# Cystathionine Beta Synthase Deficiency

### Cystathionine Beta Synthase Deficiency (Classical Homocystinuria)

#### Overview and Genetics
*   **Definition:** Cystathionine beta synthase deficiency is the most common inborn error of methionine metabolism. It represents the classical form of [[Homocystinurias|homocystinuria]]. 
*   **Inheritance:** Autosomal recessive.
*   **Incidence:** Approximately 1 in 200,000 births.

> [!warning] Diagram Alert
> Metabolic pathway showing the conversion of methionine to homocysteine, and the subsequent block at cystathionine beta synthase preventing the formation of cystathionine and cysteine

#### Biochemical Defect and Pathophysiology
*   **Enzyme Defect:** Deficiency or absence of the enzyme cystathionine beta synthase (CBS).
*   **Coenzyme:** The enzyme requires pyridoxal phosphate ([[Vitamin B6]]) as a critical cofactor.
*   **Metabolic Block:** The enzyme fails to catalyze the condensation of [[One-Carbon Metabolism|homocysteine]] with [[serine]] to form cystathionine (a crucial step in the trans-sulfuration pathway).
*   **Biochemical Consequences:**
    1.  **Accumulation:** Marked elevation of homocysteine and [[methionine]] in blood and tissues.
    2.  **Deficiency:** The synthesis of [[cysteine]] is completely blocked, making it an essential amino acid. Plasma cysteine and cystine levels are significantly reduced.
    3.  **Alternative Pathways:** The excess homocysteine is shunted toward remethylation back into methionine, leading to hypermethioninemia.
*   **Connective Tissue and Vascular Damage:**
    *   Elevated homocysteine forms highly reactive homocysteine thiolactone free radicals.
    *   These radicals interact with the lysyl residues of [[Alveolar-Capillary Membrane|collagen]], directly disrupting essential cross-linking.
    *   They also bind to the structural protein fibrillin, producing [[Pathogenesis of Atherosclerosis|endothelial dysfunction]] and causing the characteristic Marfanoid features.
    *   Excess homocysteine activates Hageman's factor (Factor XII), which increases platelet adhesiveness and severely heightens the risk of life-threatening intravascular thrombosis.

#### Clinical Features
Patients are typically normal at birth but progressively develop symptoms in early childhood.

**1. General & Physical Appearance**
*   Failure to thrive and significant developmental delay.
*   Fair complexion, blue eyes, and a peculiar malar flush.
*   Characteristic "Charley Chaplin gait".

**2. Ocular Manifestations**
*   [[Ectopia lentis]] (subluxation or dislocation of the ocular lens), usually occurring after 3 years of age.
*   Severe [[myopia]] (nearsightedness).
*   Iridodonesis (quivering of the iris).
*   Increased risk for [[glaucoma]], cataracts, [[optic atrophy]], and [[retinal detachment]].

**3. Skeletal Deformities (Resembling [[Marfan syndrome]])**
*   Tall, thin stature with elongated limbs and arachnodactyly (spider-like fingers).
*   Chest deformities: Pectus excavatum (sunken chest) or pectus carinatum (pigeon chest).
*   Spinal deformities such as scoliosis.
*   Knee and foot anomalies: Genu valgum (knock knees) and [[pes cavus]] (high-arched feet).
*   High-arched palate and severe crowding of the teeth.
*   Generalized [[osteoporosis]].

**4. Vascular Complications**
*   Life-threatening thromboembolic episodes affecting large and small vessels (especially in the brain). This is a major cause of morbidity and early mortality.
*   Serves as an independent risk factor for coronary artery disease, cerebrovascular diseases, and [[deep vein thrombosis]].

**5. Neurological Abnormalities**
*   Progressive [[Somatotropes|intellectual disability]] / mental retardation.
*   Behavioral changes and an abnormal [[electroencephalogram]] (EEG).

#### Laboratory Diagnosis

| Diagnostic Test | Findings in CBS Deficiency |
| :--- | :--- |
| **Amino Acid Screen (Blood/Urine)** | Elevated homocysteine, elevated methionine, low cystine. |
| **Screening Test** | Positive [[Cyanide-nitroprusside test]] in urine (detects excess sulfhydryl groups). |
| **Urinary Excretion** | Excretion of homocystine exceeding 300 mg/24 hours. |
| **Confirmatory Tests** | Enzyme assay from [[liver biopsy]] or cultured skin fibroblasts; definitive [[Molecular Diagnostics\|genetic testing]]. |
| **Imaging** | Skeletal X-rays to confirm generalized osteoporosis and bone deformities. |

#### Management & Treatment
The primary therapeutic goal is to lower plasma homocysteine levels and prevent the progression of thromboembolic and neurological complications.

1.  **Dietary Modification:**
    *   Strict restriction of dietary methionine.
    *   Supplementation with cysteine (which has now become an essential amino acid).
2.  **Vitamin Supplementation:**
    *   High doses of pyridoxine (Vitamin B6): Up to 50% of patients are "B6-responsive" and show drastically improved residual enzyme activity.
    *   Supplementation with [[Folic Acid|folic acid]] and [[Vitamin B12]] to maximize the alternative remethylation pathway (converting trapped homocysteine back to methionine).
    *   Administration of large doses of [[Vitamin C]] (1 g/day) to improve endothelial function.
3.  **Medical Therapy:**
    *   Betaine (trimethylglycine): Acts as an alternative methyl donor to remethylate homocysteine back to methionine, significantly lowering systemic homocysteine levels in body fluids.

#### Mnemonic: "HOMOCYSTINURIA"
*   **H** - **H**ypercoagulability (thromboembolic episodes) & **H**ypermethioninemia
*   **O** - **O**steoporosis
*   **M** - **M**arfanoid habitus / **M**alar flush / **M**ental retardation
*   **O** - **O**cular changes (ectopia lentis)
*   **C** - **C**ysteine becomes essential
*   **Y** - **Y**ields positive Cyanide-nitroprusside test
*   **S** - **S**keletal deformities (scoliosis, spider fingers)
*   **T** - **T**hrombosis / **T**hin and Tall stature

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

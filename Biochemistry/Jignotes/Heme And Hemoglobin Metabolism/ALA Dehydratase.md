---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 554
---

# ALA Dehydratase

### ALA Dehydratase Overview

ALA dehydratase (also known as porphobilinogen synthase) is a critical enzyme in the heme biosynthesis pathway. It is responsible for the second step of [[heme synthesis]], following the formation of delta-aminolevulinic acid (ALA) in the [[mitochondria]].

*   **Reaction Catalyzed:** It condenses two molecules of delta-aminolevulinic acid to form one molecule of [[porphobilinogen]] (PBG) and two molecules of water. This reaction forms the first monopyrrole precursor in the pathway.
*   **Intracellular Location:** [[Cytosol]].
*   **Cofactor/Metal Requirement:** It is a zinc-containing enzyme. 
*   **Inhibitors:** Highly sensitive to inhibition by heavy metals, most notably [[lead]].

> [!warning] Diagram Alert
> biochemical reaction showing the condensation of two molecules of delta-aminolevulinic acid into one molecule of porphobilinogen by ALA dehydratase

### Clinical Significance: [[Lead Poisoning]]

Lead poisoning (plumbism) heavily impacts heme metabolism by directly inhibiting key enzymes, making it a major cause of acquired [[porphyria]] and [[Definition and Classification of Anemia|anemia]]. 

*   **Mechanism:** Lead directly inhibits ALA dehydratase (in the cytosol) and ferrochelatase (in the mitochondria). 
*   **Biochemical Consequences:** The inhibition of ALA dehydratase leads to a massive buildup of delta-aminolevulinic acid in the blood and tissues, which is subsequently excreted in large amounts in the urine. Notably, because the block is *before* the formation of the porphyrin ring, porphobilinogen levels remain normal or low.
*   **Diagnostic Markers:** Elevated urinary [[Heme|ALA]], elevated urinary coproporphyrin, and increased erythrocyte protoporphyrin. Quantitative determination of urinary ALA is an excellent analytical tool to monitor the severity of lead toxicity.
*   **Clinical Presentation:** Patients present with [[Chronic abdominal pain|abdominal pain]], neurological symptoms (tingling, weakness), and microcytic hypochromic anemia due to the inability to synthesize sufficient [[hemoglobin]]. It is commonly seen in children exposed to lead-based paints. 

> **Mnemonic:** **LEAD** makes your blood **FAD**e!
> **F**errochelatase and **A**LA **D**ehydratase are the two enzymes inhibited by lead. 

### Clinical Significance: ALA Dehydratase-Deficient Porphyria (ADP)

Also known as Doss porphyria, this is a very rare genetic disorder of heme synthesis.

*   **Inheritance Pattern:** [[Autosomal recessive]]. (Note: Most other porphyrias are autosomal dominant).
*   **Enzyme Defect:** Severe genetic deficiency of ALA dehydratase.
*   **Clinical Presentation:** It is an acute hepatic porphyria characterized by neurovisceral symptoms such as acute abdominal pain, nausea, vomiting, and neuropsychiatric disturbances. 
*   **Photosensitivity:** Absent. Patients do *not* present with cutaneous photosensitivity because the metabolic block occurs prior to the formation of light-sensitive porphyrinogens.
*   **Laboratory Findings:** Elevated urinary ALA and coproporphyrin, closely resembling the biochemical profile of lead poisoning.

> [!warning] Diagram Alert
> flowchart showing the heme synthesis pathway with a specific block at ALA dehydratase highlighting the buildup of ALA and the absence of downstream porphyrins

### Differential Diagnosis involving ALA Dehydratase Inhibition

When a patient presents with elevated ALA and neurovisceral symptoms, the following conditions must be differentiated:

| Condition | Primary Defect/Cause | Distinguishing Features |
| :--- | :--- | :--- |
| **Lead Poisoning** | Environmental exposure to lead inhibiting ALA dehydratase | History of exposure, elevated blood lead levels, [[Hypochromic Microcytic Anemia\|microcytic anemia]] |
| **ALA Dehydratase-Deficient Porphyria** | Genetic mutation in the ALA dehydratase gene | Very rare, autosomal recessive inheritance, normal blood lead levels |
| **Hereditary Tyrosinemia Type I** | Deficiency of fumarylacetoacetate hydrolase | Accumulation of succinylacetone which structurally resembles ALA and potently inhibits ALA dehydratase, leading to secondary porphyria-like symptoms |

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

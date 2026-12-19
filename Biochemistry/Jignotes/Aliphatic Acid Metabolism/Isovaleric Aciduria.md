---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 509
---

# Isovaleric Aciduria

**Isovaleric aciduria** (also known as isovaleric acidemia) is a rare, inherited inborn error of metabolism specifically affecting the catabolic pathway of [[leucine]], which is a branched-chain amino acid. It is classified under the broader category of [[Organic Aciduria#Organic Acidurias|organic acidurias]]. 

#### Biochemical Defect and Pathogenesis
*   **Enzyme Deficiency:** The disorder is caused by a defect in the mitochondrial enzyme isovaleryl CoA dehydrogenase.
*   **Metabolic Block:** Normally, this enzyme catalyzes the conversion of isovaleryl CoA to beta-methylcrotonyl CoA during the breakdown of leucine.
*   **Accumulation:** The metabolic block leads to the massive accumulation of isovaleric acid (and its derivatives) in the blood, tissues, and urine.

> [!warning] Diagram Alert
> Flowchart of leucine catabolism highlighting the conversion of isovaleryl-CoA to beta-methylcrotonyl-CoA and indicating the enzymatic block at isovaleryl-CoA dehydrogenase

#### Clinical Features
The clinical presentation can range from acute neonatal toxicity to chronic intermittent episodes, often triggered by metabolic stress such as fasting or a high-protein diet.
*   **Characteristic Odor:** The most distinctive clinical sign is a highly offensive "sweaty feet" odor or acrid smell emanating from the patient's breath, body fluids, and urine.
*   **Neurological Manifestations:** Patients often present with lethargy, tremors, convulsions, coma, and progressive mental retardation.
*   **Gastrointestinal Symptoms:** Poor feeding and severe recurrent vomiting are common.
*   **Metabolic Disturbances:** Severe [[metabolic acidosis]], ketonuria, and sometimes [[Hypoglycemia in neonate|hypoglycemia]] or [[hyperammonemia]] can occur.
*   **Prognosis:** The condition can be fatal in early childhood if left unrecognized and untreated.

#### Diagnosis
*   **Urine Analysis:** Diagnosis is typically confirmed by demonstrating the presence of massive amounts of abnormal organic acids (specifically isovaleric acid and its conjugates) in the urine. 
*   **Chromatography:** Gas chromatography-mass spectrometry (GC-MS) or high-performance liquid chromatography (HPLC) is employed for the precise detection of these organic acids.

#### Management and Treatment
The primary goal of treatment is to reduce the accumulation of toxic metabolites and remove existing toxic compounds from the body.

| Treatment Strategy | Mechanism / Rationale |
| :--- | :--- |
| **Dietary Restriction** | Strict restriction of dietary leucine intake to prevent the generation of isovaleryl CoA. |
| **[[Glycine]] Supplementation** | Administration of glycine conjugates with the accumulated toxic acid to form isovaleryl glycine. This conjugate has a very high urinary clearance and is rapidly and safely excreted by the kidneys. |
| **L-Carnitine Supplementation** | Administration of L-carnitine binds the toxic metabolite to form isovaleryl carnitine, which is also highly soluble and safely excreted in the urine. |
| **Acute Crisis Management** | Reversal of the catabolic state by providing adequate calories (intravenous glucose) and correcting the metabolic acidosis by infusing [[sodium bicarbonate]]. |

> **Mnemonic for Isovaleric Aciduria:** 
> **"L-I-S-T-E-N to the SWEATY FEET"**
> *   **L** = **L**eucine catabolism defect
> *   **I** = **I**sovaleryl CoA dehydrogenase deficiency
> *   **S** = **S**weaty feet odor
> *   **T** = **T**reatment includes
> *   **E** = **E**liminating Leucine
> *   **N** = **N**eeds Glycine & Carnitine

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

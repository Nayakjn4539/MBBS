---
status: pending
tags: []
subject: Pediatrics
topic: Neuromuscular Diseases
up: 425
---

# Spinal Muscular Atrophy

Spinal Muscular Atrophy (SMA) is a progressive, inherited neuromuscular disorder characterized by the degeneration and loss of anterior horn cells in the spinal cord and brainstem. It is the most common genetic disorder affecting the lower motor neuron in children and is a leading genetic cause of infant mortality.

#### Etiology and Pathophysiology
*   **Inheritance:** It is an autosomal recessive disorder.
*   **Genetic Defect:** It is caused by a homozygous disruption (mutation or deletion) in the survival motor neuron 1 (`SMN1`) gene located on chromosome 5q13.2.
*   **Pathogenesis:** 
    *   The `SMN1` gene encodes the SMN protein, which is critical for the survival of anterior horn cells. 
    *   A nearly identical modifier gene, survival motor neuron 2 (`SMN2`), lies in the same region. However, `SMN2` mostly produces a non-functional truncated protein (lacking exon 7) and only 10–20% of the full-length, functional SMN protein. 
    *   In patients with SMA, `SMN1` is lost. They survive solely on the small amount of functional protein produced by `SMN2`. 
    *   The number of `SMN2` copies acts as the main disease modifier: a higher `SMN2` copy number correlates with a less severe clinical phenotype.

> [!warning] Diagram Alert
> pathophysiology of spinal muscular atrophy showing the genetic difference between smn1 and smn2 genes and the resulting mrna splicing products

#### Clinical Features
Patients generally present with a classic lower motor neuron phenotype. Because the disease is limited to motor neurons, sensation and intellect remain completely intact. The classical presentation includes:
*   **Hypotonia**: Profound flaccidity (one of the major causes of the floppy infant syndrome).
*   **Weakness**: Symmetrical, with proximal muscles being more severely affected than distal muscles. The lower limbs are generally weaker than the upper limbs.
*   **Reflexes**: Areflexia or severe hyporeflexia.
*   **Fasciculations**: Tongue fasciculations are characteristic in infants. Older children may demonstrate polyminimyoclonus (irregular, small amplitude jerky movements of the hands and fingers).
*   **Respiratory Involvement**: Weakness of intercostal muscles with relative sparing of the diaphragm, leading to a bell-shaped chest and paradoxical respiration.
*   **Bulbar Involvement**: Poor suck and swallow, weak cry, and recurrent [[aspiration pneumonia]].
*   **Facial and Ocular Muscles**: Typically spared, giving the infant a characteristically bright and alert expression.

*Mnemonic for Clinical Features of Severe SMA (Type 1):* **FLOPPY**
*   **F**asciculations (specifically of the tongue)
*   **L**oss of reflexes (areflexia)
*   **O**bvious alert expression (intellect and extraocular muscles spared)
*   **P**roximal and symmetrical weakness
*   **P**aradoxical breathing (due to intercostal weakness)
*   **Y**oung onset (typically <6 months)

#### Classification
SMA is classified into different clinical types based on the age of onset and the maximum motor milestones achieved. 

| Type | Eponym / Name | Age of Onset | Maximum Motor Milestone | Lifespan / Prognosis |
| :--- | :--- | :--- | :--- | :--- |
| **Type 0** | Prenatal SMA | Prenatal (decreased fetal movements) | None achieved | Death within a few weeks to <6 months |
| **Type 1** | Werdnig-Hoffman disease | <6 months | Head held unaided (Never sits) | Death usually <2 years (due to respiratory failure) |
| **Type 2** | Dubowitz disease | 6–18 months | Sits independently, but cannot stand | 2nd to 3rd decade; frequently develop severe kyphoscoliosis |
| **Type 3** | Kugelberg-Welander disease | >18 months | Stands and walks independently (may lose ambulation later) | Normal life expectancy |
| **Type 4** | Adult-onset SMA | Adolescence or adulthood | Ambulatory; complains of muscle pain and fatigue | Normal life expectancy |

**Functional Classification:**
Recently, a functional classification has been adopted which divides patients into:
1.  **Non-sitters** (Corresponds to SMA 1)
2.  **Sitters** (Corresponds to SMA 2 and SMA 3 patients who have lost ambulation)
3.  **Walkers** (Corresponds to Ambulatory SMA 3 and SMA 4)

#### Diagnosis and Investigations
1.  **Molecular Genetic Testing**: The gold standard and initial test of choice. It confirms the diagnosis by detecting the homozygous deletion or mutation of the `SMN1` gene on chromosome 5. It can also quantify `SMN2` copy numbers for prognostication.
2.  **Electromyography (EMG)**: Shows features of denervation, such as positive sharp waves, fibrillation potentials, and occasional fasciculations. Motor unit action potentials show high amplitude with decreased recruitment.
3.  **Muscle Biopsy**: Rarely required now due to genetic testing availability. If done, it shows classic neurogenic atrophy with groups of atrophic fibers alongside islands of group hypertrophy.
4.  **[[Creatine Kinase]] (CK)**: Typically normal or only mildly elevated (helps differentiate from [[muscular dystrophies]]).

> [!warning] Diagram Alert
> diagnostic algorithm for a floppy infant differentiating spinal muscular atrophy from central causes of hypotonia

#### Management
Management requires a comprehensive, multidisciplinary approach involving pediatric neurologists, pulmonologists, physical therapists, and nutritionists.

**1. Disease-Modifying Therapies (FDA Approved):**
Recent major advances target the underlying genetic defect to increase functional SMN protein levels.
*   **Zolgensma (Onasemnogene abeparvovec)**: An intravenous gene replacement therapy that delivers a functional copy of the `SMN1` gene using an adeno-associated virus vector. 
*   **Nusinersen (Spinraza)**: An antisense oligonucleotide administered via intrathecal injection. It alters the splicing of `SMN2` pre-mRNA to include exon 7, thereby producing more full-length, functional SMN protein.
*   **Risdiplam**: An orally administered small molecule that acts as an mRNA splicing modifier of `SMN2`, increasing the production of functional SMN protein.

**2. Supportive Care:**
*   **Respiratory Care**: Clearance of airway secretions, non-invasive ventilation (BiPAP), and prompt treatment of respiratory infections. This is the most critical aspect for survival in severe types.
*   **Nutritional and GI Support**: Enteral feeding via nasogastric tube or gastrostomy (PEG) for patients with severe bulbar dysfunction to prevent aspiration and ensure adequate caloric intake. Treatment for [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]].
*   **Orthopedic and Rehabilitation**: Physiotherapy and occupational therapy to prevent joint contractures. Bracing or surgical correction for kyphoscoliosis (very common in Type 2).
*   **Genetic Counseling**: Essential for the family, offering guidance on the [[autosomal recessive]] recurrence risk (25% for subsequent pregnancies) and prenatal diagnostic options.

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

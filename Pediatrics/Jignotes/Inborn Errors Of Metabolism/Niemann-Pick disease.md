---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Metabolism
up: 469
---

### Niemann-Pick Disease

**Niemann-Pick disease** is a rare autosomal recessive lysosomal storage disorder characterized by the abnormal intracellular accumulation of [[sphingomyelin]] and [[cholesterol]] within the [[lysosomes]] of cells, particularly in the reticuloendothelial system and the [[central nervous system]]. 

#### Etiology and Pathogenesis
*   **Enzyme Deficiency:** Under normal physiological conditions, sphingomyelin (a vital component of [[Signal Transmission in Myelinated Fibers|myelin]] and cell membranes) is catabolized by the enzyme acid sphingomyelinase. 
*   **Type A and B:** Result from a severe deficiency or absence of acid sphingomyelinase activity (usually about 7% of normal function). 
*   **Type C:** Caused by a complex molecular defect in cellular cholesterol trafficking, leading to the accumulation of unesterified cholesterol and sphingomyelin within the lysosomes and late endosomes.
*   The accumulation of these lipids leads to the formation of large, lipid-laden [[macrophages]] (foamy cells), causing progressive organ enlargement and cellular dysfunction. 

> [!warning] Diagram Alert
> Flowchart of the sphingomyelin degradation pathway highlighting the specific enzymatic block at acid sphingomyelinase leading to Niemann-Pick disease A and B, and the alternative cholesterol trafficking defect in type C

#### Clinical Classification and Features
The condition manifests in three distinct clinical phenotypes based on the underlying defect and age of onset.

**1. Type A (Acute Neuropathic Form)**
*   **Epidemiology:** The most common form of the disease.
*   **Onset:** Presents in early infancy (by 6 months of age).
*   **Gastrointestinal:** Severe feeding difficulties, failure to thrive, and a markedly protuberant abdomen secondary to massive [[Chronic Liver Disease|hepatosplenomegaly]].
*   **Neurological:** Early and severe deterioration in cerebral functions, progressive developmental delay, generalized muscular weakness, and severe wasting.
*   **Ophthalmic:** A characteristic cherry-red spot at the [[macula]] is seen on fundoscopy in about 50% of cases, often accompanied by corneal opacities. 
*   **Systemic:** Pulmonary infiltration is common. Severe [[Definition and Classification of Anemia|anemia]] occurs early, while [[Drug Induced Thrombocytopenia\|thrombocytopenia]] typically develops late in the disease course. 

**2. Type B (Chronic Non-Neuropathic Form)**
*   **Onset:** Slightly later onset than Type A.
*   **Visceral Involvement:** hepatosplenomegaly is prominent, but there is *no* central nervous system impairment.
*   **Respiratory:** Pulmonary infiltration is a significant feature, predisposing the child to recurrent respiratory infections.

**3. Type C (Chronic Neuropathic Form)**
*   **Onset:** Variable, typically presenting with a gradual onset after 18 months of age or into later childhood. 
*   **Neurological:** Cardinal features include progressive ataxia, loss of speech with dysarthria, convulsions, and extrapyramidal manifestations. 
*   **Ophthalmic:** vertical supranuclear gaze palsy is a highly characteristic and distinguishing clinical sign.
*   **Systemic/Psychiatric:** Organomegaly, liver disease, and psychiatric features may also manifest depending on the age of onset. 

#### Summary of Clinical Types
| Feature | Type A | Type B | Type C |
| :--- | :--- | :--- | :--- |
| **Pathology** | acid sphingomyelinase deficiency | acid sphingomyelinase deficiency | cholesterol trafficking defect |
| **Onset** | Early infancy (< 6 months) | Later infancy/childhood | Variable (usually > 18 months) |
| **Neurological Disease** | Severe, rapidly progressive | Absent | Slowly progressive |
| **hepatosplenomegaly** | Massive | Massive | Variable to moderate |
| **Key Clinical Signs** | cherry-red spot, severe wasting | Pulmonary infiltrates | vertical supranuclear gaze palsy, ataxia |
| **Prognosis** | Fatal in early childhood (usually < 3 years) | Variable survival | Fatal (most die before 15 years) |

#### Diagnosis
*   **Enzyme Assays:** Definitive diagnosis of Type A and B relies on the demonstration of decreased acid sphingomyelinase levels or specific sphingomyelinase deficiency in leukocytes, cultured skin fibroblasts, or visceral tissue specimens (liver or spleen). 
*   **Tissue Biomarkers:** Increased sphingomyelin levels can be demonstrated in tissue specimens.
*   **Ophthalmoscopy:** Fundus examination to detect the classical cherry-red spot at the macula. 
*   **Genetic Testing:** Mutation analysis can confirm the specific defect, aid in phenotype correlation, and is utilized for carrier screening and prenatal diagnosis.

#### Management and Treatment
Management is primarily supportive and palliative, as definitive cures are currently lacking. 
*   **Type A:** No specific therapy exists. liver transplantation and [[Bone Marrow Examination and Biopsy|bone marrow transplantation]] are not useful and do not alter the neurological progression.
*   **Type B:** Currently, no approved specific therapy is widely available, but [[Lysosomal storage disorders|enzyme replacement therapy]] utilizing recombinant acid sphingomyelinase is under active clinical trials. 
*   **Type C:** miglustat, a substrate reduction therapy agent, is approved in some regions (e.g., Europe) and has been shown to potentially prevent or slow down further neurological deterioration. 

***

**Mnemonic to remember Niemann-Pick Disease Features:**
**"No Man PICKS his nose with a Sphinger"**
*   **Niemann-Pick** 
*   **P**rotuberant abdomen (hepatosplenomegaly) / **P**ulmonary infiltrates
*   **I**ntellectual decline (Neurodegeneration)
*   **C**herry-red spot on macula
*   **K**inase / Sphingomyelinase deficiency
*   **Sphinger** = sphingomyelin accumulation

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

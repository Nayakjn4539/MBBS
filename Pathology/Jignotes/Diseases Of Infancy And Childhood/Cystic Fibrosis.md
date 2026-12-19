---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 346
---

# Cystic Fibrosis

**Etiology and Genetics**

- **Inheritance:** Inherited as an `autosomal recessive trait.
- **Gene:** Caused by mutations in the `CFTR gene (Cystic Fibrosis Transmembrane conductance Regulator).
- **Epidemiology:** It is one of the most common, potentially lethal `genetic diseases occurring predominantly in individuals of Caucasian descent.

**Pathophysiology**

- The primary defect lies in the abnormal function of the membrane `CFTR chloride channels, affecting exocrine gland secretions and mucosal linings.
- This results in the production of abnormally thick and viscid mucous secretions that obstruct the exocrine ducts and tracts of multiple organ systems.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of CFTR gene mutation leading to defective chloride transport, thick mucus production, and subsequent multi-organ obstruction and failure

**Organ-Specific Morphology and Clinical Features**
The clinical manifestations of `cystic fibrosis` are highly protean, appearing from birth to years later, and can involve single or multiple organ systems.

- **Pancreas:**
  - Almost invariably involved.
  - _Gross Morphology:_ Pancreatic lobules are ovoid rather than rhomboid. Grossly visible cysts and extensive `fatty replacement of the pancreas are seen.
  - _Microscopy:_ The lobular architecture of the `pancreatic parenchyma is maintained. There is increased `interlobular fibrosis. The acini are atrophic, and many of the acinar ducts contain laminated, eosinophilic concretions.
  - _Endocrine function:_ The `islet tissue (endocrine pancreas) generally remains intact.
  - _Clinical Impact:_ Atrophy of the [[exocrine pancreas]] causes `pancreatic insufficiency, leading to impaired fat absorption, `steatorrhoea, intestinal obstruction, and `avitaminosis A.

- **Lungs:**
  - _Morphology:_ Extensive `mucus plugging and massive dilation of the [[tracheobronchial tree]] ([[bronchiectasis]]).
  - _Microscopy & Gross:_ The `pulmonary parenchyma is consolidated by a combination of viscid secretions and [[pneumonia]]. A characteristic green color in the lung tissue is strongly associated with superimposed Pseudomonas infection.
  - _Clinical Impact:_ Severe lung disease and recurrent sinopulmonary infections.

- **Gastrointestinal Tract:**
  - _Neonates:_ Approximately 5% to 10% of cases come to clinical attention at birth or shortly after due to `meconium ileus.
  - _Older Individuals:_ Can present with distal intestinal obstruction syndrome, manifesting as recurrent episodes of right lower quadrant pain, sometimes with a palpable mass of meconium or associated [[intussusception]] in the right iliac fossa.

- **Male Genital Tract:**
  - Characterized by bilateral absence of the vas deferens, leading to `obstructive azoospermia and male infertility.

- **Upper Respiratory Tract:**
  - Patients exhibit a high rate of [[chronic sinusitis]].

- **Sweat Glands:**
  - Produce sweat with an abnormally high `sweat chloride content.

**Genotype-Phenotype Correlation**
The severity of the disease is heavily dictated by the specific `CFTR mutations inherited.

| Level of CFTR function | Pancreas                   | Lungs                          | Intestines                               | Vas Deferens                            | Sinuses                             |
| :--------------------- | :------------------------- | :----------------------------- | :--------------------------------------- | :-------------------------------------- | :---------------------------------- |
| **<5% (Severe)**       | `Pancreatic insufficiency` | Severe lung disease            | `Meconium ileus`                         | `Absent vas deferens                    | Severe chronic sinusitis            |
| **<10%**               | `Pancreatic insufficiency` | Variable lung disease          | `Distal intestinal obstruction syndrome` | `Absent vas deferens`                   | Moderate chronic sinusitis          |
| **<20%**               | `Pancreatic sufficiency    | Increased rate of lung disease | Normal                                   | Increased risk of `absent vas deferens` | Increased rate of chronic sinusitis |

- **Classic Cystic Fibrosis:** Individuals harboring two "severe" mutations with virtual absence of membrane CFTR function exhibit the classic phenotype (`pancreatic insufficiency`, `sinopulmonary infections`, and GI symptoms).
- **Nonclassic or Atypical Cystic Fibrosis:** The presence of a "mild" mutation on one or both alleles provides some CFTR activity, which is usually enough to prevent `pancreatic insufficiency`. These patients may present only with isolated symptoms such as idiopathic chronic pancreatitis, late-onset chronic pulmonary disease, `idiopathic bronchiectasis, or isolated `obstructive azoospermia`.

**Laboratory Diagnosis**

- **Sweat Testing:** Finding of intermediate or high `sweat chloride` levels.
- **Genetic Testing:** Detection of pathogenic `CFTR` mutations.
  - Standard `multiplex PCR panels are used, but they may miss certain genetic lesions (like kilobase-scale deletions) which vary in frequency among different ethnic groups.

_Mnemonic to remember the core clinical manifestations:_
**C-F-T-R**

- **C**hloride high in sweat
- **F**atty replacement of pancreas / Failure of exocrine glands
- **T**racheobronchial dilation and mucus plugging
- **R**eproductive failure (absent vas deferens)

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

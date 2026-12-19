---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Metabolism
up: 468
---

### Tay-Sachs Disease

Tay-Sachs disease is a severe, progressively fatal neurodegenerative disorder belonging to a group of inborn errors of lipid metabolism known as the sphingolipidoses. Specifically, it is classified as a GM2 gangliosidosis. 

#### Etiology and Pathogenesis
*   **Genetic Inheritance:** It is inherited as an autosomal recessive trait. 
*   **Enzyme Defect:** The disease is caused by a severe deficiency or absence of the lysosomal enzyme hexosaminidase A. 
*   **Pathology:** This enzymatic defect leads to the abnormal accumulation of GM2 ganglioside. Unlike some other storage disorders, the deposition of this complex lipid is confined to the [[central nervous system]] (CNS) and the [[retina]], specifically within the ganglion cells of the nervous system.
*   **Epidemiology:** The classical infantile form (Type 1) is most commonly seen in Ashkenazi Jews, where the carrier rate is notably high at approximately 1 in 27.

> [!warning] Diagram Alert
> Flowchart depicting the sphingolipid degradation pathway, highlighting the blockage at GM2 ganglioside due to deficient hexosaminidase A

#### Clinical Features
Because the lipid deposition is restricted to the CNS, the clinical manifestations are exclusively neurological, without visceral organomegaly (which differentiates it from Sandhoff disease).

*   **Age of Onset:** Symptoms typically appear in early infancy, between 4 and 6 months of age.
*   **Early Signs:**
    *   Delay in psychomotor development.
    *   Loss of acquired motor skills (e.g., loss of head control, inability to sit).
    *   Irritability and a characteristic hyperacusis (an exaggerated startle response to sudden noises).
*   **Progressive Neurological Deterioration:**
    *   Generalized muscular weakness, wasting, and pronounced spasticity.
    *   Exaggerated deep tendon reflexes initially, with extensor plantar responses.
    *   Development of [[seizures]] or convulsions.
    *   [[Dysphagia]] and progressive [[Vascular Dementia|dementia]].
*   **Physical Findings:**
    *   The head becomes disproportionately large (macrocephaly).
    *   Increased susceptibility to recurrent respiratory infections due to mucus accumulation.
*   **Ocular Manifestations:**
    *   Progressive loss of vision culminating in complete blindness.
    *   Ophthalmoscopy reveals primary [[optic atrophy]].
    *   A pathognomonic **macular cherry-red spot** is seen on the retina, surrounded by a greyish-white halo (caused by lipid-laden ganglion cells surrounding the relatively lipid-free fovea).
*   **Prognosis:** The disease course is relentlessly progressive and fatal. Death usually occurs before the age of 3 to 5 years.

*Note: Extremely rare juvenile and adult forms exist with later onset and partial enzyme activity (10-12% of normal), but the classic infantile form is the most clinically significant.*

#### Diagnosis
*   **Clinical Suspicion:** Based on the characteristic neurological regression, hyperacusis, and the presence of a macular cherry-red spot on fundoscopy.
*   **Enzyme Assay:** The definitive diagnosis is confirmed by demonstrating deficient hexosaminidase A activity. This can be measured in leucocytes from a blood sample or in cultured skin fibroblasts.
*   **Molecular Genetics:** DNA analysis can identify specific mutations in the *HEXA* gene, aiding in confirmation and facilitating genetic counseling.

#### Management and Prevention
*   **Treatment:** There is currently no specific curative treatment or enzyme replacement therapy available for Tay-Sachs disease. Management is entirely supportive and palliative, focusing on seizure control, airway clearance, and adequate nutrition.
*   **Prevention:** 
    *   **Heterozygote screening:** Population screening for carriers is highly effective, especially in high-risk populations like Ashkenazi Jews, significantly reducing disease incidence.
    *   **Genetic Counseling:** Essential for at-risk families.
    *   **Prenatal Diagnosis:** Available for at-risk pregnancies via enzyme assays or molecular testing on samples obtained from chorionic villus sampling (at 11–13 weeks) or amniocentesis (at 16–18 weeks).

#### Mnemonic for Tay-Sachs Disease
**TAY-SACHS**
**T** - **T**esting confirms low Hexosaminidase A
**A** - **A**utosomal recessive / **A**shkenazi Jewish descent
**Y** - **Y**oung onset (4 to 6 months of age)
**S** - **S**tartle reflex exaggerated (hyperacusis) / **S**pot on macula (cherry-red)
**A** - **A**ccumulation of GM2 ganglioside
**C** - **C**NS involvement exclusively (no hepatosplenomegaly)
**H** - **H**ead enlargement (macrocephaly)
**S** - **S**pasticity, **S**eizures, and **S**ight loss (blindness)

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

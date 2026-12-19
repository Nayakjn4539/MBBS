---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 484
---

# Thalassemia

Thalassemia is a heterogeneous group of genetic disorders characterized by a reduction or complete absence in the synthesis of one or more hemoglobin polypeptide chains (globin chains). This defect leads to an imbalance in the production of globin chains, ultimately resulting in tissue hypoxia, ineffective erythropoiesis, and red cell hemolysis. 

Normal adult hemoglobin (HbA) comprises two alpha (α) chains and two beta (β) chains. Thus, the disease is broadly classified based on the specific chain that is underproduced.

### Genetic Basis and Classification

The synthesis of globin chains is controlled by highly specific genetic loci, and mutations at these sites dictate the type of Thalassemia.

*   **[[Thalassemia#Alpha-Thalassemia|Alpha-Thalassemia]]:** Caused by deficient synthesis of α-chains. It is controlled by two pairs of genes (four genes in total) located on chromosome 16. The defect is almost always due to gene deletion.
*   **[[Beta Thalassemia|Beta-Thalassemia]]:** Caused by deficient synthesis of β-chains. It is controlled by a single pair of genes (two genes in total) located on chromosome 11. The defect is primarily due to point mutations affecting the promoter region, chain terminator, or splicing junctions rather than deletions.

### Pathophysiology

> [!warning] Diagram Alert
> Pathophysiology of Beta Thalassemia showing reduced beta chain synthesis, excess alpha chains, ineffective erythropoiesis, hemolysis, and secondary iron overload

The pathogenesis of Beta-Thalassemia is the prototype for understanding the systemic consequences of the disease:
1.  **Chain Imbalance:** Reduced β-globin synthesis leaves a relative excess of free α-globin chains.
2.  **Ineffective Erythropoiesis:** Unpaired α-chains precipitate and form insoluble aggregates that severely damage the cell membranes of developing erythroid precursors. This leads to massive premature death of erythroblasts directly within the bone marrow.
3.  **Extravascular Hemolysis:** The few abnormal red cells that manage to leave the marrow contain aggregates that are recognized and destroyed by macrophages in the spleen.
4.  **Marrow Expansion:** The resulting severe anemia and tissue hypoxia trigger a compensatory increase in [[erythropoietin]] production. This drives massive marrow expansion and extramedullary hematopoiesis, causing classic skeletal deformities (e.g., prominent cheekbones, frontal bossing) and [[Chronic Liver Disease|hepatosplenomegaly]].
5.  **Iron Overload:** Hypoxia and ineffective erythropoiesis suppress the production of hepcidin, leading to unchecked dietary iron absorption. Combined with the necessity of multiple blood transfusions, patients develop severe systemic iron overload (secondary hemochromatosis), which damages the heart, liver, and pancreas.

### Clinical Syndromes

#### Alpha-Thalassemia
The clinical severity correlates directly with the number of deleted α-genes:
*   **Silent Carrier (1 gene deleted, αα/α-):** Completely asymptomatic with normal red cell indices.
*   **Alpha-Thalassemia Trait (2 genes deleted, α-/α- or αα/--):** Patients are asymptomatic but have mild microcytic hypochromic anemia.
*   **HbH Disease (3 genes deleted, α-/--):** Severe anemia. Excess β-chains form tetramers known as HbH.
*   **Hydrops Fetalis / Hb Barts (4 genes deleted, --/--):** Fatal in utero. Excess γ-chains form tetramers known as Hb Barts.

#### Beta-Thalassemia
Based on the severity of anemia and genetic zygosity, it is classified into three main types:

| Clinical Syndrome | Genotype | Clinical Features |
| :--- | :--- | :--- |
| **Beta-Thalassemia Major** ([[Beta Thalassemia\|Cooley's anemia]]) | Homozygous (β0/β0 or β+/β+) | Severe, transfusion-dependent anemia. Manifests at 6-9 months of age when fetal hemoglobin declines. Untreated patients show massive hepatosplenomegaly and "chipmunk facies". |
| **Beta-Thalassemia Intermedia** | Variable (e.g., β0/β+, β+/β+) | Severe anemia, but regular blood transfusions are generally not required. |
| **Beta-Thalassemia Minor** (Trait) | Heterozygous (β0/β or β+/β) | Asymptomatic carrier state with mild or absent anemia. Diagnosed incidentally. |

### Laboratory Diagnosis

#### 1. General Blood Parameters
*   Hemoglobin (Hb), Packed Cell Volume (PCV), MCV, MCH, and MCHC are severely decreased, indicating microcytic hypochromic anemia.
*   **RBC count is normal or increased**, which is a crucial differentiating factor from [[iron deficiency anemia]] where RBC count is low.
*   **Mentzer Index** (MCV / RBC count) is typically < 13 in Thalassemia (whereas it is > 13 in Iron Deficiency Anemia). 

#### 2. Peripheral Blood Smear
*   Demonstrates marked anisopoikilocytosis, microcytosis, and hypochromia.
*   Pathognomonic features include the presence of numerous target cells (codocytes), basophilic stippling, and nucleated red blood cells (normoblasts). 

#### 3. Bone Marrow Examination
*   Markedly hypercellular marrow due to normoblastic erythroid hyperplasia.
*   Myeloid to Erythroid (M:E) ratio is reversed (e.g., 1:1 to 1:5).

#### 4. Special Tests
*   **Osmotic Fragility Test:** Characteristically shows *decreased* osmotic fragility (increased resistance to saline hemolysis) because target cells have a large surface area-to-volume ratio.
*   **Hemoglobin Electrophoresis / HPLC:** Essential for definitive diagnosis.
    *   *β-thalassemia major:* HbF is markedly elevated (up to 95-98%), HbA is severely reduced or completely absent (0-30%), and HbA2 is normal or slightly elevated (2-5%).
    *   *β-thalassemia minor:* HbA2 is characteristically increased (3.5-7.0%), which is diagnostic.

> **Mnemonic to remember causes of Microcytic Hypochromic Anemia: SITA**
> **S**ideroblastic anemia, **I**ron deficiency anemia, **T**halassemia, **A**nemia of chronic disease.

### Treatment and Prognosis
*   **Supportive Care:** Management of β-thalassemia major relies on regular blood transfusions to correct anemia and suppress ineffective erythropoiesis.
*   **Iron Chelation Therapy:** Essential to prevent mortality from cardiac disease and organ damage caused by transfusion-related iron overload.
*   **Definitive Cure:** Bone marrow transplantation from an HLA-identical sibling is the only curative therapy.
*   **Evolutionary Advantage:** Heterozygous carriers of thalassemia traits possess a selective survival advantage against [[Malaria|Plasmodium falciparum]] malaria.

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

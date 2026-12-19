---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 485
---

# Alpha Thalassemia

Alpha Thalassemia is a heterogeneous group of genetic disorders characterized by a reduced or absent synthesis of alpha-globin chains, leading to an imbalance in globin chain production, red cell destruction, and tissue hypoxia. 

#### Molecular Pathogenesis
Normally, the adult hemoglobin (HbA) molecule comprises two alpha chains and two beta chains. 
*   The alpha chains are encoded by a pair of identical alpha globin genes located on the short arm of Chromosome 16 (genotype: αα/αα, meaning four genes in total).
*   Unlike [[Beta Thalassemia]] (which is primarily caused by point mutations), Alpha Thalassemia is predominantly caused by gene deletion.
*   Since alpha chains are required for the formation of both [[Types of Hemoglobin|fetal hemoglobin]] (HbF, α2γ2) and adult hemoglobin (HbA, α2β2), the clinical manifestations of Alpha Thalassemia can appear in both fetal and adult life.
*   The severity of the disease is directly proportional to the number of deleted alpha globin genes. 
*   The absence of alpha chains leads to a relative excess of other chains (gamma chains in the fetus, and beta chains in adults) which polymerize to form unstable tetramers.

> [!warning] Diagram Alert
> Flowchart illustrating the 4 levels of alpha globin gene deletions on Chromosome 16 and their corresponding clinical severity, from Silent Carrier to Hydrops Fetalis

#### Classification and Clinical Syndromes
Based on the number of missing genes, Alpha Thalassemia is classified into four distinct clinical types:

| Classification | Genotype / Gene Deletions | Clinical Features & Pathology |
| :--- | :--- | :--- |
| **Silent Carrier** | **-α/αα** (1 gene deleted) | Completely asymptomatic. Normal red blood cell count. Usually identified only by finding 1-2% Hemoglobin Barts at birth. |
| **Alpha Thalassemia Trait (Minor)** | **--/αα** (cis deletion) OR <br>**-α/-α** (trans deletion) (2 genes deleted) | Asymptomatic or mild microcytic hypochromic anemia. Associated with 5-15% Hemoglobin Barts at birth. Trans deletion is more common in African populations, while cis deletion is common in Asians. |
| **Hemoglobin H disease** | **--/-α** (3 genes deleted) | Moderate hemolytic anemia (Hb 8-9 g/dL). Excess beta chains form unstable β4 tetramers called Hemoglobin H (HbH). These tetramers precipitate and damage the RBC membrane, causing extravascular hemolysis. |
| **Hydrops Fetalis (Hb Bart's)** | **--/--** (4 genes deleted) | Fatal condition (incompatible with life). Complete absence of alpha chains. Excess gamma chains form γ4 tetramers called Hemoglobin Barts (Hb Barts). Causes severe intrauterine tissue hypoxia, massive edema (hydrops), and fetal demise. |

#### Laboratory Diagnosis
The diagnosis of Alpha Thalassemia is established through a combination of blood parameters, microscopic evaluation, and specific hemoglobin tests:

1. **Complete Blood Count (CBC) & Red Cell Indices:**
   *   Shows mild to severe microcytic hypochromic anemia depending on the subtype.
   *   Low Mean Corpuscular Volume (MCV) and low Mean Corpuscular Hemoglobin (MCH).
   *   Normal or slightly elevated [[Red Cell Count#Red Blood Cell Count|red blood cell count]] with mild reticulocytosis in symptomatic patients.

2. **Peripheral Blood Smear:**
   *   Demonstrates microcytosis, hypochromia, anisopoikilocytosis, and prominent target cells (codocytes).
   *   Basophilic stippling may be observed.
   *   Presence of nucleated red blood cells (normoblasts) in severe cases.

3. **Special Staining (Supravital Stain):**
   *   Utilizing a supravital stain (like brilliant cresyl blue or new methylene blue), precipitated tetramers of β-globin chains (HbH inclusions) can be visualized in mature red cells.
   *   These Heinz bodies typically present as multiple, small, ragged inclusions widely known as **golf ball inclusions**.

4. **Hemoglobin Electrophoresis / High Performance Liquid Chromatography (HPLC):**
   *   *Trait/Minor:* Electrophoresis is mostly normal in adults, requiring genetic analysis for definitive diagnosis.
   *   *HbH Disease:* Demonstrates 5-30% HbH in adults, alongside traces of HbA, HbA2, and HbF.
   *   *Hydrops Fetalis:* Shows predominantly (>80%) Hb Barts with complete absence of HbA, HbF, and HbA2.

5. **Molecular Genetic Testing:**
   *   Confirmation via DNA analysis (e.g., [[PCR]]) for gene deletions is the gold standard for exact diagnosis, particularly for genetic counseling and prenatal diagnosis.

> **Mnemonic for Thalassemia Chromosomes!** 🧠
> *“At **16**, you're the **Alpha** of the teenagers. At **11**, you're just a **Beta** kid.”*
> *   **Alpha** globin gene = Chromosome **16**
> *   **Beta** globin gene = Chromosome **11**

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

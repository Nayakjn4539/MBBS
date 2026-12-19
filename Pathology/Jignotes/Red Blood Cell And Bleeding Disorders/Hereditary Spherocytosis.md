---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 481
---

# Hereditary Spherocytosis

Hereditary Spherocytosis (HS) is an inherited disorder characterized by an intrinsic defect in the red cell membrane that results in the formation of less deformable, spheroidal red blood cells. These abnormal cells are highly vulnerable to splenic sequestration and premature destruction, leading to chronic hemolytic anemia.

#### Genetics and Molecular Pathology
*   **Inheritance:** The mode of inheritance is [[autosomal dominant]] in approximately 75% of cases, while the remaining 25% follow an [[autosomal recessive]] pattern.
*   **Molecular Defect:** The primary defect lies in the proteins of the red cell cytoskeleton, which normally anchor the lipid bilayer to maintain the biconcave shape of the red cell.
*   **Defective Proteins:** Mutations can affect several structural proteins, including:
    *   **Ankyrin**: The most common defect in typical Hereditary Spherocytosis.
    *   **[[Red Cell Fragility and Membrane Specialties|Spectrin]]** (alpha or beta): Associated with the most severe forms of the disease.
    *   **Band 3**. 
    *   **Protein 4.2**.

> **Mnemonic for Defective Proteins in HS:**
> **A** **S**pherocyte **B**leeds **P**rotein
> **A** = Ankyrin (Most common)
> **S** = Spectrin (Most severe)
> **B** = Band 3
> **P** = Protein 4.2

#### Pathogenesis
> [!warning] Diagram Alert
> Flowchart detailing the pathophysiology of Hereditary Spherocytosis from primary membrane skeletal defect to extravascular hemolysis
*   The inherited skeletal defect leads to membrane instability and the continuous loss of membrane fragments in the circulation.
*   This loss reduces the surface area-to-volume ratio, forcing the red blood cells to assume a spherical shape (spherocytes).
*   Unlike normal biconcave red cells, spherocytes are rigid, inflexible, and possess decreased deformability.
*   As these rigid cells pass through the narrow splenic cords, they undergo splenic trapping and are phagocytosed by [[macrophages]], resulting in premature [[Fate of Destroyed Red Cells#Extravascular Hemolysis|extravascular hemolysis]].

#### Clinical Features
The clinical presentation is highly variable but classically presents with a diagnostic triad.
*   **The Classic Triad**: 
    1.  **[[Definition and Classification of Anemia|Anemia]]**: Usually mild to moderate, though it can be severe.
    2.  **[[Jaundice]]**: Intermittent, resulting from increased [[Bilirubin Metabolism|unconjugated bilirubin]].
    3.  **[[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]]**: The spleen is commonly enlarged and can become massive due to chronic congestion and extravascular hemolysis.
*   **Complications:** Patients have a high tendency to form pigment gallstones due to the chronic increase in bilirubin excretion.

#### Laboratory Diagnosis
The diagnosis is established through a combination of complete blood counts, peripheral smear review, and specialized membrane fragility tests.

**1. Complete Blood Count (CBC) and Red Cell Indices**
*   **[[Hemoglobin]]**: Decreased, depending on the degree of hemolysis.
*   **Mean Cell Volume (MCV)**: Typically reduced or normal (82-98 fL).
*   **Mean Cell Hemoglobin Concentration (MCHC)**: Characteristically increased (>35-36 g/dL) due to cellular dehydration and membrane loss.
*   **Reticulocyte Count**: Markedly increased, reflecting compensatory erythroid hyperplasia in the bone marrow.

**2. Peripheral Blood Smear**
*   **Microspherocytes**: Small, dense, dark-staining red blood cells that completely lack the normal central area of pallor.
*   **Polychromasia**: Gray-blue tint in larger red cells, indicating increased reticulocytes.
*   **Pincer cells** (mushroom-shaped cells): May specifically be seen in cases caused by a Band 3 deficiency.
*   White blood cells and platelets are typically normal.

**3. Bone Marrow Examination**
*   Markedly hypercellular marrow with prominent erythroid hyperplasia.
*   Normal myelopoiesis and megakaryopoiesis.

**4. Specialized Tests**
| Test Name | Findings in Hereditary Spherocytosis |
| :--- | :--- |
| **Osmotic Fragility Test (OF Test)** | Shows increased osmotic fragility (a rightward shift on the curve) as spherocytes rupture easily in hypotonic saline; lysis of 10-15% of RBCs compared to <4% in normal individuals. |
| **Autohemolysis Test** | Shows markedly increased hemolysis that is partially corrected by the addition of glucose. |
| **Direct Antiglobulin Test (DAT / Coombs Test)** | **Negative**. This is a crucial step to differentiate HS from acquired Autoimmune Hemolytic Anemia, which also presents with spherocytes but has a positive DAT. |
| **Eosin-5-maleimide binding test (EMA)** | A rapid flow cytometry screening test specifically used for the diagnosis of HS. |
| **Electrophoretic Analysis** | Analysis of red cell membrane proteins quantifies the exact deficiency (e.g., spectrin) and serves as a confirmatory test. |

#### Treatment and Management
*   **[[Splenectomy]]**: The primary and most effective treatment. 
*   **Post-Splenectomy Effects**: While surgical removal of the spleen corrects the anemia and normalizes the red cell lifespan, the underlying membrane defect remains, meaning morphological spherocytes will still persist in the blood. 
*   Following splenectomy, nuclear remnants known as Howell-Jolly bodies will classically appear inside the red blood cells on the peripheral smear.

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

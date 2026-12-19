---
status: pending
tags: []
subject: Physiology
topic: Anemias
up: 436
---
# Definition of [[Definition and Classification of Anemia|Anemia]]

Anemia is fundamentally a condition characterized by a decrease in the red blood cell (RBC) count, a reduction in the [[hemoglobin]] concentration of the blood, or a decrease in the packed cell volume (PCV). This reduction leads to a compromised oxygen-carrying capacity of the [[blood]], resulting in inadequate oxygen delivery to the tissues. 

### Classification of Anemia

Anemias are best approached and classified through two main systems: **Morphological Classification** (based on the physical appearance and indices of the red blood cells) and **Etiological Classification** (based on the underlying cause of the condition).

#### 1. Morphological Classification
This system categorizes anemia based on the size of the red blood cells, indicated by the mean corpuscular volume (MCV), and their hemoglobin content or color, indicated by the mean corpuscular hemoglobin concentration (MCHC).

| Classification Type | MCV & MCHC Status | Characteristic Features | Classic Examples |
| :--- | :--- | :--- | :--- |
| **Microcytic Hypochromic Anemia** | Decreased MCV, Decreased MCHC | Red cells are smaller than normal and pale due to a lack of hemoglobin. | Iron-deficiency anemia (IDA), [[Thalassemia]] |
| **[[Macrocytic Normochromic Anemia]]** | Increased MCV, Normal MCHC | Red cells are abnormally large (macrocytosis); typically accompanied by hypersegmented neutrophils. | [[Megaloblastic anemia]] (due to [[Vitamin B12 deficiency]] or [[Anemia of Folate Deficiency\|Folic acid deficiency]]) |
| **Normocytic Normochromic Anemia** | Normal MCV, Normal MCHC | Size and hemoglobin concentration of the red cells are within the normal range. | Acute blood loss anemia, [[Auto-immune hemolytic anemia\|Hemolytic anemia]], [[Aplastic anemia]] |

> [!warning] Diagram Alert
> Flowchart demonstrating the morphological classification of anemias branching into microcytic, normocytic, and macrocytic types with their respective examples

#### 2. Etiological Classification
The etiological classification categorizes anemia based on the pathophysiological mechanism causing the red blood cell deficit. It is divided into three major groups: decreased red cell production, increased red cell destruction, and blood loss.

**A. Decreased Red Cell Production**
*   **Nutritional Deficiencies:** An inadequate dietary supply or poor absorption of essential nutrients required for erythropoiesis.
    *   *Iron:* Leads to Iron-deficiency anemia.
    *   *Vitamins:* Deficiency in [[Vitamin B12]] (e.g., [[Pernicious anemia]] due to lack of [[Vitamin B12\|intrinsic factor]]) or [[Folic Acid|Folic acid]] causes Megaloblastic anemia.
    *   *Proteins:* General malnutrition.
*   **Bone Marrow Aplasia:** A lack of functioning bone marrow leading to impaired hematopoiesis (known as Aplastic anemia). This can be triggered by high-dose radiation, chemotherapy, exposure to toxic chemicals like benzene, or immune system abnormalities (e.g., autoimmune disorders like lupus erythematosus) attacking healthy stem cells.
*   **Secondary to Other Illnesses:** 
    *   Anemia of chronic diseases.
    *   Anemia associated with renal failure, primarily due to the failure of the kidneys to produce adequate [[erythropoietin]].

**B. Increased Red Cell Destruction (Hemolytic Anemia)**
Occurs when the destruction of red cells outpaces the bone marrow's ability to produce them. 
*   **Hereditary Conditions:** 
    *   *Membrane defects:* Such as [[Hereditary spherocytosis]], where the red cells are spherical and easily trapped/destroyed in the [[spleen]].
    *   *Hemoglobinopathies:* Defects in globin chain synthesis, such as [[Sickle cell anemia]] or Thalassemia.
*   **Acquired Conditions:** Hemolysis induced by drugs, burns, or specific infectious organisms (e.g., Malaria).

**C. Blood Loss**
*   **Acute Hemorrhage:** Rapid loss of blood volume (e.g., major surgery or trauma). Initially, the total blood volume is reduced but the hemoglobin content of the residual blood appears normal; subsequent fluid shifts into the vasculature lead to hemodilution and clinically evident anemia.
*   **Chronic Hemorrhage:** Slow, sustained blood loss commonly originating from the respiratory, genitourinary, or gastrointestinal tracts. Examples include a bleeding [[Peptic Ulcer Disease|peptic ulcer]], [[hemorrhoids]] (piles), heavy menstruation, or worm infestations.

> **Mnemonic for the Etiological Causes of Anemia: A B C D E**
> *   **A**plasia of bone marrow
> *   **B**lood loss (acute or chronic)
> *   **C**hronic diseases / Chronic renal failure
> *   **D**eficiency of nutrients (Iron, B12, Folate)
> *   **E**xtra destruction (Hemolysis)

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

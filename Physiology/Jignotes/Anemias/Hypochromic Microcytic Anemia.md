---
status: pending
tags: []
subject: Physiology
topic: Anemias
up: 437
---

# Hypochromic Microcytic Anemia

Hypochromic microcytic anemia is a morphological category of [[Definition and Classification of Anemia|anemia]] characterized by the presence of abnormally small and pale red blood cells. This pattern is the direct result of a significant impairment in hemoglobin synthesis, leading to defective red cell formation. 

#### Core Characteristics
*   **Blood Indices**: Patients present with subnormal [[Red Cells#Red Cell Indices|red cell indices]], including a reduction in mean corpuscular volume (MCV), mean corpuscular hemoglobin ([[Demography And Family Planning\|MCH]]), and mean corpuscular hemoglobin concentration (MCHC).
    *   An MCV of less than 80 fL indicates microcytosis.
    *   An MCHC of less than 25 g/dL indicates hypochromia.
*   **Blood Film**: The peripheral smear prominently displays microcytosis and hypochromia of the red blood cells.
*   **Bone Marrow**: Examination typically reveals the presence of micronormoblasts.

#### Major Etiologies
The two most common clinical examples of this anemia reflect distinct defects in the components of [[hemoglobin]] (which requires both [[heme]] and globin):
1.  **Iron-deficiency anemia**: Occurs due to inadequate [[iron]] supply, disrupting the formation of the heme component.
2.  **[[Thalassemia]]**: A genetic defect resulting in the impaired formation of the globin component.

> [!warning] Diagram Alert
> illustration of normal red blood cells compared to microcytic hypochromic red cells and bone marrow micronormoblasts

---

### Iron-Deficiency Anemia (IDA)

Iron-deficiency anemia is the most prevalent nutritional deficiency and the most common cause of anemia worldwide, particularly prevalent in developing countries and the Indian subcontinent. 

#### Pathogenesis and Etiology
The development of iron-deficiency anemia primarily revolves around three major pathogenetic factors:

1.  **Increased Physiological Demand**
    *   Certain life stages require a higher baseline availability of iron to support expanded [[Blood Volume Measurement|blood volume]] and tissue growth.
    *   Common in: pregnancy, [[Physiology of Lactation|lactation]], and in growing children.
2.  **Inadequate Iron Intake**
    *   Results directly from an iron-deficient diet.
    *   Absorption can also be heavily impaired by other dietary factors. For instance, phytic acid (found in cereals), phosphates, and oxalates react with dietary iron in the intestine to form insoluble, unabsorbable compounds. 
3.  **Pathological Blood Loss**
    *   Chronic hemorrhage relentlessly depletes the body's iron stores.
    *   Common underlying sources include: bleeding [[Peptic Ulcer Disease\|peptic ulcer]], piles (hemorrhoids), worm infestations, [[Vitamin K|epistaxis]] (nosebleeds), and [[Common Respiratory symptoms#Hemoptysis|hemoptysis]].

> **Mnemonic to remember the causes of Iron-Deficiency Anemia:**
> **BID** your iron farewell!
> **B** – **B**lood loss (ulcers, piles, worms)
> **I** – **I**ncreased demand (pregnancy, lactation, growth)
> **D** – **D**ietary deficiency or poor absorption

#### Laboratory Findings and Diagnosis
The diagnosis of iron-deficiency anemia hinges on blood parameters and assessment of iron stores:

| Diagnostic Test | Typical Findings in IDA |
| :--- | :--- |
| **Red Blood Cell Indices** | Decreased MCV, MCH, and MCHC. |
| **[[Myelophthisic Anemia#Peripheral Blood Smear\|Peripheral Blood Smear]]** | Demonstrates characteristic microcytic hypochromic red cells. |
| **[[Acute Lymphoblastic Leukemia#Bone Marrow Examination\|Bone Marrow Examination]]** | Reveals micronormoblasts and a profound decrease in marrow iron stores. |

#### Brief Overview of Iron Metabolism in IDA
In a healthy adult, iron losses are usually minimal, and total body iron stores are strictly regulated by adjusting intestinal absorption rates. Typically, only about 3–6% of ingested iron is absorbed to match daily losses. In states of chronic hemorrhage, the body often cannot absorb adequate iron fast enough from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] to compensate for the blood lost. When the physiological reserves are completely exhausted, the bone marrow is forced to produce red blood cells that are abnormally small and severely lacking in hemoglobin, thereby generating the classic microcytic hypochromic anemia.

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

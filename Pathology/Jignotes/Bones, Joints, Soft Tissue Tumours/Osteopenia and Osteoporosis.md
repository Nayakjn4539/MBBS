---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 948
---

# Osteopenia and Osteoporosis

## Definition
- **Osteopenia**: Refers to a decrease in bone mass that is not severe enough to be classified as osteoporosis. It is considered a precursor to osteoporosis.
- **[[Osteoporosis]]**: A common clinical syndrome involving multiple bones, characterized by a quantitative reduction of bone tissue mass, even though the remaining bone tissue is otherwise normal. This overall reduction results in a **fragile skeleton**, which is highly susceptible to an increased risk of pathologic fractures, pain, and deformity.

## Epidemiology
- It is a widespread condition, particularly common in **elderly individuals**.
- It is significantly more frequent in **postmenopausal women** due to the sudden decline in protective hormonal levels.

## Classification and Etiology
Osteoporosis can be broadly classified into **primary** and **secondary** types based on the underlying etiology.

### 1. Primary Osteoporosis
This is the most common form and occurs without an obvious underlying disease. It is further subdivided into:
*   **Idiopathic type**: Occurs uncommonly in children and young adults.
*   **Senile type**: Occurs in older individuals due to physiological age-related decline in bone mass.
*   **Post-menopausal type**: Occurs in women following menopause due to estrogen deficiency.

### 2. Secondary Osteoporosis
This type develops secondary to various underlying medical conditions or prolonged medication use. 

*Mnemonic to remember secondary causes: **SHATTERED***
*   **S** - Steroids (long-term use of [[Topical and Systemic Corticosteroids|corticosteroids]] or hypercortisonism)
*   **H** - [[Hyperparathyroidism]] / [[Heparin]] (large doses)
*   **A** - [[Acromegaly]] / Anticonvulsant drugs
*   **T** - [[Thyrotoxicosis]]
*   **T** - Thin (representing [[starvation]] and [[Immunization during illness#Malnutrition|malnutrition]])
*   **E** - Estrogen deficiency (associated with [[Erectile Dysfunction|hypogonadism]])
*   **R** - Renal conditions
*   **E** - Erythrocyte disorders (chronic [[Definition and Classification of Anemia|anaemia]])
*   **D** - Disuse (immobilisation) / Liver Disease (chronic hepatic disease)

## Pathogenesis
The pathogenesis involves a critical imbalance between **osteoblastic bone formation** and **osteoclastic bone resorption**. Several factors influence this delicate balance:
1.  **Age-related changes**: With advancing age, there is a decreased proliferative and biosynthetic potential of [[osteoblasts]], leading to reduced new bone formation.
2.  **Hormonal factors**: Decreased estrogen levels following menopause lead to an increased secretion of inflammatory cytokines (like IL-1, IL-6, TNF) by [[monocytes]] and bone marrow cells. These cytokines potently stimulate osteoclast activity, escalating bone breakdown.
3.  **Physical activity**: Mechanical forces normally stimulate bone remodelling. Reduced physical activity or prolonged immobilization significantly accelerates bone loss.
4.  **Genetic factors**: Variants in specific genes, such as the vitamin D receptor gene, confer genetic susceptibility to lower peak bone mass.
5.  **Nutritional state**: Deficient dietary intake of [[calcium]] and [[vitamin D]] impairs proper bone mineralization and maintenance.

> [!warning] Diagram Alert
> Flowchart depicting the multifactorial pathogenesis of osteoporosis including aging, estrogen deficiency, mechanical factors, and genetics leading to an imbalance between osteoblasts and osteoclasts

## Clinical Features
*   The condition may remain completely **asymptomatic** in early stages or manifest merely as an unspecific backache.
*   With more extensive involvement, the patient typically presents with **pathologic fractures** after minimal trauma.
*   The most commonly encountered osteoporotic fractures include:
    *   **Vertebral crush fracture**: Often leads to a loss of height and progressive spinal deformity (kyphosis).
    *   **[[Femoral neck fracture]]**.
    *   **Wrist fracture** (such as Colles' fracture).

## Morphologic Features
The morphologic changes in osteoporosis have a systemic skeletal distribution (except in localized disuse osteoporosis where it is restricted to the immobilized limb).

### Gross Examination
*   There is visible enlargement of the **medullary cavity**.
*   Noticeable thinning of the **bony cortex**.

### Microscopic Examination (Histopathology)
*   **Osteoporotic trabeculae** are markedly thinned out with a prominent loss of their interconnecting network.
*   The cortex is thinned out as a result of increased **subperiosteal resorption** and **endosteal resorption**.
*   The **Haversian system** is significantly widened. Sometimes, the widening is so extensive that the compact cortical bone ends up mimicking the appearance of spongy **cancellous bone**.

### Summary of Pathological Changes
| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | Enlarged medullary cavity, thinned cortex, presence of fractures in vulnerable bones |
| **Bone Trabeculae** | Thin, widely separated, and loss of structural interconnections |
| **Cortex** | Thinned out due to excessive endosteal resorption and subperiosteal resorption |
| **Haversian Systems** | Widened extensively, making the cortex mimic cancellous bone |

## Laboratory Diagnosis and Investigations
*   **Radiological Examination**: Standard radiologic evidence (like X-rays) typically becomes apparent only after more than 30% of the bone mass has already been lost.
*   **Biochemical Findings**: 
    *   Levels of **serum calcium** are usually within normal limits.
    *   Levels of **inorganic phosphorus** are normal.
    *   Levels of **[[alkaline phosphatase]]** are typically normal (unless there is a concurrent healing fracture, which would elevate the enzyme).
*   **Differential Diagnosis**: Due to identical radiological appearances of generalized bone rarefaction, it may be difficult to distinguish osteoporosis from other forms of osteopenia such as [[osteomalacia]], [[osteogenesis imperfecta]], osteitis fibrosa cystica of hyperparathyroidism, [[renal osteodystrophy]], and [[multiple myeloma]].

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

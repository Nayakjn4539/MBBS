---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 546
---

# Porphyria

**Porphyrias** are a group of metabolic diseases characterized by genetic or acquired enzyme deficiencies in the pathway of [[heme synthesis]]. These enzymatic defects result in the abnormal accumulation of heme precursors, specifically 5-aminolaevulinic acid (ALA), [[porphobilinogen]], and various [[porphyrins]] in the body. 

#### Classification
Based on the primary site of excess porphyrin production, porphyrias are broadly classified into two major categories:
1. **Erythropoietic porphyrias**: 
   * [[Congenital erythropoietic porphyria]] (CEP)
   * Erythropoietic protoporphyria (EPP)
2. **Hepatic porphyrias**: 
   * [[Porphyria cutanea tarda]] (PCT)
   * Variegate porphyria (VP)
   * [[Acute intermittent porphyria]] (AIP) - *Note: The skin is not affected in patients with acute intermittent porphyria.*

#### General Clinical Features 
The cutaneous manifestations of porphyrias are primarily triggered by exposure to sunlight (UV and visible light). The accumulated porphyrins in the skin absorb light energy, leading to reactive oxygen species generation and subsequent tissue damage.
*   **Extreme photosensitivity** 
*   **Blistering (vesiculobullous lesions)** on photo-exposed areas.
*   **Scarring and mutilation** of affected skin.
*   **[[Hypertrichosis]]** (excessive hair growth) over the face and sun-exposed areas.

#### Specific Types of Porphyria with Cutaneous Manifestations

| Feature | Congenital erythropoietic porphyria (CEP) | Erythropoietic protoporphyria (EPP) | Porphyria cutanea tarda (PCT) | Variegate porphyria (VP) |
| :--- | :--- | :--- | :--- | :--- |
| **Enzyme Defect** | Uroporphyrinogen synthase III | Ferrochelatase | Uroporphyrinogen decarboxylase | Protoporphyrinogen oxidase |
| **Inheritance** | Autosomal recessive | Autosomal dominant | Autosomal dominant (if early onset) or acquired | Autosomal dominant |
| **Onset** | Soon after birth | Infancy or early childhood | Childhood | Post-pubertal |
| **Cutaneous Manifestations** | Severe photosensitivity; blisters on photoexposed areas leading to mutilation; conspicuous hypertrichosis. | Burning, edema, and [[urticaria]] upon sun exposure; subsequent thickening of skin and superficial scarring. | Blisters and fragility of skin on photoexposed areas; skin becomes thickened, sclerodermoid, and scarred; conspicuous hypertrichosis. | Some patients are asymptomatic, others have only cutaneous manifestations similar to PCT, while some have both cutaneous and systemic symptoms. |
| **Associated Features** | Brown teeth (show fluorescence under Wood's lamp); hemolytic anemia. | [[Cholelithiasis\|Gallstones]]; liver disease (which can sometimes be fatal). | Often associated with underlying liver disease or triggers. | Abdominal pain; neuropsychiatric symptoms. |
| **Urine Characteristics** | Red-colored urine (fluorescent). | Normal color. | Pink-colored urine (fluorescent). | Red-colored urine during acute attacks. |
| **Specific Treatment** | Bone marrow transplantation. | Beta carotene. | Phlebotomy (bloodletting) and low-dose [[chloroquine]]. | Avoidance of specific triggers. |

#### Diagnosis
*   **Clinical Suspicion**: Based on extreme photosensitivity, blistering, and scarring on sun-exposed skin, especially if accompanied by red or pink urine.
*   **Biochemical Evaluation**: Confirmed by the estimation of porphyrins and their precursors (5-aminolaevulinic acid and porphobilinogen) in the **blood, urine, and stool**. 
*   **Fluorescence**: Urine, feces, and teeth (in CEP) may fluoresce pink/red under a Wood's lamp.

> [!warning] Diagram Alert
> Flowchart detailing the heme biosynthetic pathway, highlighting the specific enzymes deficient in each type of porphyria and the corresponding accumulated intermediate metabolites.

#### Treatment and Management
Management of porphyrias requires a multi-disciplinary approach focusing on prevention and symptomatic relief:
*   **Genetic counseling**: Essential for families with inherited forms of the disease.
*   **Strict Photoprotection**: Avoidance of sun exposure using protective clothing, broad-brimmed hats, and opaque sunscreens containing zinc oxide or titanium dioxide (since chemical sunscreens are often ineffective against the visible light spectrum that triggers porphyria).
*   **Specific Measures**: As outlined in the table above (e.g., bone marrow transplantation for CEP, phlebotomy for PCT).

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

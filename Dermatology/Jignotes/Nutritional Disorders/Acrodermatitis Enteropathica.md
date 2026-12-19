---
status: pending
tags: []
subject: Dermatology
topic: Nutritional Disorders
up: 239
---

# Acrodermatitis Enteropathica

#### Etiology and Pathogenesis
*   **Definition:** An uncommon nutritional disorder characterized by profound zinc deficiency, presenting with highly distinct mucocutaneous manifestations.
*   **Genetics and Inheritance:** The classic form is an autosomal recessive disorder.
*   **Classification:**
    *   **Type I (Classical AE):** Typically manifests at the time of weaning.
    *   **Type II (Breastfed AE):** Manifests early in infants who are exclusively breastfed. The mother's serum zinc is usually normal (60–120 µg/dL), but the breast milk zinc level is abnormally low. The physiological defect likely lies in the zinc binding ligand in the breast milk, leading to decreased infant serum zinc absorption.
    *   **Acquired AE:** Arises secondary to poor diet, malabsorption syndromes, long-term tube feeding without proper supplementation, or common medications.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of type 1 and type 2 acrodermatitis enteropathica differentiating between infant intestinal absorption defects and maternal breast milk ligand defects

#### Clinical Features
Both classical and breastfed variants share identical morphological expressions. The hallmark is an eruption localized to specific anatomic zones, especially the acral areas and periorificial areas.

*   **Primary Lesions:** Lesions typically present as a pustular dermatitis or bullous dermatitis.
*   **Distribution:** Heavily favors the face, groin, flexors, and acral surfaces.
*   **Skin Findings:** The affected skin exhibits patchy, red, dry scaling accompanied by exudation and crusting. In chronic or long-standing cases, the lesions may become increasingly thickened and evolve into a psoriasiform dermatitis.
*   **Mucosal and Oral Findings:** Patients frequently develop angular cheilitis and stomatitis.
*   **Nail and Hair Findings:** Erythematous, scaling periungual areas often exhibit superficial flaccid pustules, and generalized alopecia may occur as the condition progresses.

> **Mnemonic for Clinical Features of Acrodermatitis Enteropathica:**
> Remember **AEIOU**
> **A**cral and periorificial distribution
> **E**rythema, exudation, and crusting
> **I**nherited (autosomal recessive disorder) or Infant weaning onset
> **O**ral findings (angular cheilitis, stomatitis)
> **U**ngual involvement (periungual pustules and scaling)

#### Treatment and Management
Prompt diagnosis and replacement of zinc yield rapid and dramatic clinical improvement.
*   **Inherited AE:** Requires lifelong oral zinc therapy at a dose of 3 mg/kg/day.
*   **Acquired Zinc Deficiency:** Managed by correcting the underlying dietary or malabsorptive condition and providing transient [[National Diarrhoeal Disease Control Programme#Zinc Supplementation|zinc supplementation]].
*   **Precautions:** Overzealous zinc supplementation must be carefully avoided, as it can competitively inhibit copper absorption and result in critically low serum copper levels.

#### Summary 

| Feature | Description |
| :--- | :--- |
| **Inheritance** | autosomal recessive disorder |
| **Onset Timing** | Usually at weaning (Type I) or early in exclusively breastfed infants (Type II) |
| **Key Trigger in Type II** | Defective zinc binding ligand in maternal breast milk |
| **Morphology** | pustular dermatitis and bullous dermatitis with crusting and scaling |
| **Distribution** | acral areas, periorificial areas, and flexors |
| **Associated Signs** | generalized alopecia, angular cheilitis, periungual pustules |
| **Treatment** | 3 mg/kg/day of zinc supplementation; requires lifelong therapy in genetic forms |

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

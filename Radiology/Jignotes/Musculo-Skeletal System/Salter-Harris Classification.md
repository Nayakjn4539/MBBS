---
status: pending
tags: []
subject: Radiology
topic: Musculo-Skeletal System
up: 182
---

# Salter-Harris Classification
## Overview and Pathophysiology
Salter-Harris fractures are injuries involving the epiphyseal plate (growth plate or physis).
*   **Demographics:** They occur exclusively in pediatric patients (children and adolescents) before complete skeletal maturation.
*   **Pathomechanics:** The physis is a naturally occurring weak area of the growing bone, making it highly susceptible to shearing, avulsion, and crushing forces. Because children's bones have a higher capacity for remodeling but the physeal cartilage is the biomechanically weakest point, ligaments frequently remain intact while the growth plate fails.
*   **Clinical Significance:** Accurate classification is critical because fractures involving the growth plate can disrupt normal bone growth, leading to premature epiphyseal fusion, limb length discrepancies, or angular deformities.

## Memory Mnemonic: S.A.L.T.E.R.
To easily recall the relationship of the fracture line to the growth plate, use the classic **SALTER** mnemonic:
*   **S** - **S**traight across (Type I)
*   **A** - **A**bove (Type II: fracture exits through the metaphysis, structurally "above" the physis)
*   **L** - **L**ower (Type III: fracture exits through the epiphysis, "lower" or distal to the physis)
*   **T** - **T**hrough or **T**wo (Type IV: fracture propagates through *both* the metaphysis and epiphysis)
*   **ER** - **ER**asure of the growth plate or c**R**ush (Type V)

## Detailed Classification

### Salter-Harris Type I (Straight Across)
*   **Mechanism and Pathology:** The fracture line extends horizontally straight across the entire physis, completely separating the epiphysis from the metaphysis without fracturing the adjacent bone.
*   **Radiographic Features:** Manifests as either widening of the physis or displacement of the epiphysis. It can appear entirely normal on initial radiographs if the fracture is non-displaced.
*   **Classic Example:** Slipped capital femoral epiphysis (SCFE).
*   **Prognosis:** Generally excellent, as the reproductive germinal layer of the growth plate is typically preserved.

### Salter-Harris Type II (Above)
*   **Mechanism and Pathology:** The fracture extends along the growth plate and then turns diagonally to exit through the metaphysis.
*   **Epidemiology:** This is the most common type of Salter-Harris fracture.
*   **Radiographic Features:** Produces a characteristic triangular metaphyseal fragment that remains attached to the epiphysis. This classic metaphyseal fragment is known as the **Thurston Holland sign**.
*   **Classic Example:** Distal femoral epiphyseal separation carrying a large metaphyseal fragment.
*   **Prognosis:** Excellent. Remodeling potential is high, and growth disturbance is rare.

### Salter-Harris Type III (Lower)
*   **Mechanism and Pathology:** The fracture starts within the growth plate and exits vertically or obliquely downwards through the epiphysis, entering the joint space.
*   **Radiographic Features:** A vertical fracture through the epiphysis intersecting a horizontal fracture through the growth plate.
*   **Classic Example:** Tillaux fracture of the distal tibia.
*   **Prognosis:** Guarded. Because it is an intra-articular fracture and disrupts the epiphyseal cartilage, it generally requires exact anatomic reduction (often open reduction and internal fixation) to prevent joint incongruity and secondary osteoarthritis.

### Salter-Harris Type IV (Through / Two)
*   **Mechanism and Pathology:** The fracture line propagates vertically or obliquely through the metaphysis, completely across the epiphyseal plate, and through the epiphysis, entering the joint space.
*   **Radiographic Features:** Distinct fracture lines are visible traversing all three zones (metaphysis, physis, epiphysis).
*   **Classic Example:** Triplane fractures of the distal tibia. These are adolescent fractures occurring during partial physeal fusion, manifesting simultaneously as a coronal metaphyseal fracture, a horizontal physeal fracture, and a sagittal epiphyseal fracture.
*   **Prognosis:** High risk of premature growth plate fusion and joint incongruity. Open anatomic reduction is usually mandated.

### Salter-Harris Type V (Erasure / Crush)
*   **Mechanism and Pathology:** A severe axial loading or compression injury that completely crushes the epiphyseal plate.
*   **Radiographic Features:** Often radiographically occult at the time of initial injury. May present simply as joint effusion or subtle narrowing of the physeal radiolucency. It is usually diagnosed retrospectively when premature epiphyseal fusion and bone shortening become evident during follow-up.
*   **Prognosis:** The worst prognosis of all the types. There is a very high incidence of complete growth arrest and subsequent severe bone deformity or shortening.

## Imaging Modalities
*   **Plain Radiography (X-ray):** The initial modality of choice. Look for widening of the physis, epiphyseal displacement, or cortical breaks in the metaphysis/epiphysis. *Caution:* In a small child with an uncalcified epiphysis, complex injuries (Types III-V) might mimic simpler injuries (Types I-II).
*   **Magnetic Resonance Imaging (MRI):** Highly sensitive and heavily relied upon for determining occult injuries, specifically Salter-Harris I fractures which can be radiographically normal. MRI is also the modality of choice for evaluating cartilaginous disruption and assessing complications like avascular necrosis.

## Potential Complications
*   **Growth Arrest:** Damage to the germinal layer or vascular supply of the physis leads to early closure. Types IV and V have the greatest potential for growth arrest.
*   **Angular Deformity:** If only part of the growth plate undergoes premature fusion (partial growth arrest), asymmetrical growth causes the bone to bow or angle abnormally.
*   **Avascular Necrosis:** Disruption of epiphyseal vessels, particularly in high-energy intra-articular fractures (Types III and IV), can lead to ischemia and necrosis of the epiphyseal fragment.

## Summary Table of Salter-Harris Fractures

| Classification | Fracture Anatomy | Key Radiographic Features & Signs | Prognosis |
|---|---|---|---|
| **Type I** | Straight across the physis | <br> • Normal or widened physis <br> • Slipped Capital Femoral Epiphysis (SCFE) <br> • MRI best for occult cases | Excellent |
| **Type II** | Physis and Metaphysis (Above) | <br> • Most common type <br> • **Thurston Holland sign** (metaphyseal fragment) | Excellent |
| **Type III** | Physis and Epiphysis (Lower) | <br> • Intra-articular fracture <br> • Common in distal tibia (Tillaux fracture) <br> • Requires precise anatomic reduction | Guarded |
| **Type IV** | Metaphysis, Physis, Epiphysis (Through) | <br> • Traverses all 3 zones <br> • Triplane fracture <br> • Intra-articular | Poor (High risk of growth arrest) |
| **Type V** | Crush injury to the Physis (Erasure) | <br> • Axial compression force <br> • Often radiographically occult initially <br> • Diagnosed retrospectively | Worst (Highest rate of growth arrest) |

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

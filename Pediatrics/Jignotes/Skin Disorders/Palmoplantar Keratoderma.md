---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 501
---

# Palmoplantar Keratoderma

### Palmoplantar Keratoderma (PPKD)

Palmoplantar Keratoderma (PPKD) encompasses a diverse group of skin conditions characterized by abnormal thickening of the stratum corneum on the palms and soles. 

#### Etiology and Classification
PPKD is broadly classified into two main categories: **Inherited (Hereditary)** and **Acquired**.

**1. Hereditary Keratodermas**
These are a heterogeneous group of single-gene disorders. They can occur in isolation or as part of a complex genetic syndrome.

| Type of PPKD | Inheritance Pattern | Key Characteristics |
| :--- | :--- | :--- |
| **Diffuse PPKD** | Autosomal dominant inheritance | Uniform involvement of the entire palm and sole. |
| **Focal PPKD** | Autosomal dominant inheritance | Localized areas of hyperkeratosis, primarily over pressure points. |
| **Mutilating PPKD** | Autosomal recessive inheritance | Severe thickening leading to deformity and strangulation of digits. |
| **Transgradiens PPKD**| Autosomal recessive inheritance | Keratoderma spills over onto the dorsum of hands and feet. |

*Mnemonic to remember inheritance patterns:*
**D**iffuse and **F**ocal are **D**ominant (**DFD**)
**M**utilating and **T**ransgradiens are **R**ecessive (**MTR** -> MutaTion Recessive)

**2. Acquired Keratodermas**
These develop later in life due to environmental factors or underlying systemic conditions.
*   **Friction-induced:** Such as corns and callosities.
*   **Inflammatory dermatoses:** Can be a manifestation of conditions like [[psoriasis]].

#### Clinical Features
The primary manifestation is marked hyperkeratosis of the glabrous skin of the palms and soles.
*   **Onset:** In hereditary types, the thickening typically manifests at birth or within the first few months of life.
*   **Severity:** Ranges from mild to moderate thickening to severe, restricting, and mutilating forms.
*   **Distribution:**
    *   Restricted purely to the palmar and plantar surfaces.
    *   **Keratoderma transgradiens:** The hyperkeratosis extends beyond the palmar and plantar skin to involve the dorsal surfaces of the hands and feet.

> [!warning] Diagram Alert
> Photographs showing normal palms next to palms with varying severities of PPKD, highlighting diffuse thickening, mutilating bands around digits, and transgradiens spilling over to the dorsum of the hands.

#### Management and Treatment
The treatment approach focuses on symptomatic relief, softening the hyperkeratotic skin, and preventing complications like fissures or infections.
*   **Pre-treatment:** Soaking the affected areas in water prior to the application of topical therapies is recommended to enhance penetration and efficacy.
*   **Topical Therapies:**
    *   **[[Emollients]]:** To maintain hydration and skin flexibility.
    *   **[[Keratolytics]]:** Agents such as salicylic acid (6%) or urea (30–40%) to break down the thickened stratum corneum.
    *   **Topical retinoids:** To normalize keratinocyte proliferation and differentiation.
    *   **Vitamin D analogues:** Such as topical [[calcipotriol]].
*   **Systemic Therapies:**
    *   **Oral acitretin:** A systemic retinoid warranted for severe or mutilating variants of PPKD to reduce gross hyperkeratosis and prevent digit strangulation.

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

---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 521
---

# Lichen Planus

### Etiology
The exact cause of Lichen Planus remains unknown. However, specific triggers and associations have been identified:
*   **Drug-induced**: A lichenoid eruption can be triggered by certain medications, notably [[chloroquine]].
*   **Immunological**: It can present as a cutaneous manifestation of graft versus host disease.

### Clinical Features
The clinical presentation of Lichen Planus is highly characteristic, affecting the skin, mucous membranes, and occasionally the scalp and nails. 

**Mnemonic for Cutaneous Features: The "6 Ps" of Lichen Planus**
*   **P**lanar (flat-topped)
*   **P**urple (violaceous)
*   **P**olygonal
*   **P**ruritic
*   **P**apules (and **P**laques)

#### Cutaneous Manifestations
*   **Primary Lesion**: Presents as highly pruritic, polygonal, purple (violaceous) plane (flat) topped papules.
*   **Surface Characteristics**: The surface of the papules often features characteristic white streaks known as Wickham striae.
*   **Sites of Predilection**: Most commonly observed on the wrists and around the ankles.
*   **Trauma Response**: Exhibits the [[Psoriasis|Koebner phenomenon]] (also known as isomorphic response), where new lesions appear at sites of minor skin trauma or scratching.
*   **Genital Involvement**: Can present as annular lesions on the genitalia.

#### Extracutaneous Manifestations
*   **Mucosal Involvement**: Occurs in approximately 25% of patients. 
    *   Typically presents as a reticulate lacey pattern on the buccal mucosa and gingiva.
    *   Can also present as superficial erosions on the [[tongue]] and buccal mucosa.
*   **Scalp**: Rarely, it may cause scarring alopecia.
*   **Nails**: Nail changes are infrequent in the pediatric population.

> [!warning] Diagram Alert
> visual representation of the 6 Ps of lichen planus showing polygonal purple papules with Wickham striae on the flexoral wrist

### Treatment and Management
Therapy is tailored based on the severity, extent, and location of the disease. Symptomatic relief is paramount, and oral antihistamines should be added to any regimen if the lesions are significantly itchy.

**Table: Treatment Modalities for Lichen Planus in Children**

| Type of Disease | Recommended Therapy |
| :--- | :--- |
| **Localized** | • [[Corticosteroids\|Topical corticosteroids]] |
| **Extensive** | • Narrowband UVB phototherapy <br> • Oral corticosteroids <br> • Acitretin |
| **Scalp Lichen Planus** | • Oral corticosteroids |
| **Mucosal Lichen Planus** | • [[Dapsone]] combined with topical corticosteroids <br> • Oral corticosteroids <br> • Acitretin |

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

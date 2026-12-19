---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 514
---

# Pityriasis Alba

### Overview
Pityriasis alba is a common, benign, self-limiting skin condition primarily affecting children and adolescents. It is considered a form of postinflammatory hypopigmentation and is strongly associated with the atopic diathesis, often serving as a minor diagnostic criterion for [[atopic dermatitis]].

### Clinical Features
*   **Lesion Morphology:** Presents as asymptomatic, ill-defined, hypopigmented macules or patches.
*   **Surface Characteristics:** Lesions typically exhibit fine scales.
*   **Site of Predilection:** The patches are most commonly observed on the face, particularly the cheeks.
*   **Seasonal Variation:** The pale patches become significantly more evident during the summer months because sun exposure darkens the surrounding normal skin, increasing the contrast. They usually fade or become less noticeable over the winter.
*   **Age of Onset:** Most frequently seen in children aged 2–6 years.
*   **Duration:** The condition is self-limiting and usually clears spontaneously over a period ranging from a few months to a couple of years.

> [!warning] Diagram Alert
> photograph of a child's face showing ill-defined hypopigmented macules with fine scales characteristic of pityriasis alba

### Pathophysiology and Associations
*   Considered a mild, often subclinical, inflammatory process that resolves and leaves behind a transient defect in [[melanin]] transfer or production, resulting in postinflammatory hypopigmentation.
*   Frequently found in children with a personal or family history of atopy, serving as one of the minor features in the diagnostic criteria for atopic dermatitis.

### Differential Diagnosis
The most critical differential diagnosis to communicate to anxious parents is [[vitiligo]]. Parents frequently mistake the hypopigmentation of pityriasis alba for the early stages of vitiligo, causing significant psychological distress.

| Feature | Pityriasis Alba | Vitiligo |
| :--- | :--- | :--- |
| **Color** | Pale, off-white (hypopigmentation) | Chalk-white, total loss of pigment (depigmentation) |
| **Borders** | Ill-defined, indistinct margins | Sharply defined, scalloped borders |
| **Surface** | Mild, fine scaling | Smooth, normal skin texture |
| **Course** | Transient, self-limiting | Progressive, chronic |

### Management and Treatment
Management is primarily conservative, focusing on symptomatic relief and parental reassurance.
*   **Reassurance:** The cornerstone of management is reassuring the family regarding the benign, self-limiting nature of the illness and explicitly confirming that it is not vitiligo.
*   **Skin Hydration:** Generous use of [[emollients]] or moisturizers is prescribed to treat the underlying dry skin and reduce scaling.
*   **Pharmacotherapy:** Medical therapy is often unnecessary. However, if any mild inflammation is evident, a short course (1 to 2 weeks) of a mild topical corticosteroid can be prescribed. 

### Mnemonic for Pityriasis Alba
Remember the acronym **ALBA** to recall its key features:
*   **A**symptomatic / **A**topic dermatitis minor feature
*   **L**ight, ill-defined patches
*   **B**enign and self-limiting (clears in months to years)
*   **A**ge 2-6 years primarily on the face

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

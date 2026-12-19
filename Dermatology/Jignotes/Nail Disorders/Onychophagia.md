---
status: pending
tags: []
subject: Dermatology
topic: Nail Disorders
up: 214
---

# Onychophagia

**Overview and Definition**
Onychophagia, commonly referred to as nail biting, is a frequent compulsive behavior and self-biting neurosis characterized by the habitual, chronic chewing of the nails. It is a challenging habit to break and often requires highly motivated patients to achieve a successful cure.

**Clinical Features and Complications**
The continuous physical trauma and friction exerted on the affected digits can result in distinct and sometimes permanent structural damages to the nail unit:
*   **Nail Bed Shortening:** Habitual biting significantly wears down the nail plate and greatly shortens the nail bed over time.
*   **Nail Matrix Damage:** Deep or aggressive biting can inflict direct trauma on the underlying nail matrix, leading to distorted or abnormal nail growth.
*   **Longitudinal Melanonychia:** The chronic friction and injury can stimulate melanocytes, resulting in the development of dark vertical pigment bands within the nail plate.
*   **[[Pterygium]] Formation:** Severe trauma may result in the fusion of the proximal nail fold to the nail matrix and nail bed, forming a scarring pterygium. 

*Important diagnostic clue:* Unlike other nail conditions such as [[psoriasis]] or [[alopecia areata]], **no pits are present** in the nails of patients with onychophagia.

> [!warning] Diagram Alert
> close up illustration of a finger showing a shortened nail bed damaged nail matrix longitudinal melanonychia and pterygium formation due to onychophagia

**Associated Conditions**
*   **[[Trichotillomania]] (Neuromechanical Alopecia):** Onychophagia is frequently observed in patients who also suffer from trichotillomania, an abnormal urge to pull out one's own hair.

**Management and Treatment**
Curing onychophagia is notoriously difficult and requires a highly motivated patient. The therapeutic approach is multi-modal, heavily relying on behavioral modifications and, in refractory cases, psychiatric medications. 

| Treatment Category | Specific Interventions |
| :--- | :--- |
| **Behavioral & Psychological Therapies** | - Habit reversal training <br> - Awareness training <br> - Competing response training <br> - Establishing strong social support systems <br> - Hypnosis |
| **Pharmacological Therapies** | - Psychopharmacologic intervention using serotonin reuptake inhibitors |

> **Mnemonic for the Complications of Onychophagia:**
> **"BITE"**
> **B** - **B**ed shortening (habit greatly shortens the nail bed)
> **I** - **I**njury to the nail matrix
> **T** - **T**rack marks of pigment (longitudinal melanonychia)
> **E** - **E**xtension of the skinfold (pterygium formation)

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

---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 523
---

### Lichen Striatus

**Definition and Characteristics**
*   Lichen striatus is a benign and self-limiting skin disorder primarily seen in the pediatric population.
*   It is classically characterized by the presence of hypopigmented papular lesions or erythematous papular lesions. 

**Clinical Presentation**
*   **Morphology**: The active eruption initially presents as papular lesions that may be erythematous or hypopigmented. 
*   **Distribution**: These lesions are arranged in a highly characteristic linear configuration, which most commonly affects the limbs (arms or legs). These are called blaschko's lined
*   **Evolution and Sequelae**: The active lesions subside spontaneously over time. As they resolve, they leave behind atrophic macules and post-inflammatory hypopigmentation.

> [!warning] Diagram Alert
> linear arrangement of hypopigmented and erythematous papules extending along the length of a child's arm or leg

**Differential Diagnosis**
Because the condition leaves behind marked hypopigmentation, it frequently causes parental anxiety and is commonly confused with [[vitiligo]]. 

| Clinical Feature | Lichen Striatus | Vitiligo |
| :--- | :--- | :--- |
| **Morphology** | Papular lesions progressing to atrophic macules | Flat, completely depigmented macules |
| **Configuration** | Configured linearly | Often generalized or symmetric |
| **Resolution** | Self-limiting; subsides spontaneously | Typically progressive or persistent |

*(Note: The specific clinical features of vitiligo provided in the table for comparison are not from the sources, and you may want to independently verify that information.)*

**Management and Counseling**
*   **Medical Therapy**: Active pharmacological intervention is usually not required due to the self-limiting nature of the condition.
*   **Reassurance**: The mainstay of management is adequate parental counseling. 
    *   Counsel caretakers about the benign and **self-limiting nature** of the disease.
    *   Explicitly confirm that the condition is **not vitiligo** to alleviate anxiety.

**Mnemonic**
To remember the key features of Lichen striatus, use the mnemonic **LINEAR**:
*   **L** - Limbs are the most common site involved.
*   **I** - Inflammatory papules (erythematous) initially.
*   **N** - Not vitiligo (crucial for counseling).
*   **E** - Evolves into post-inflammatory hypopigmentation.
*   **A** - Atrophic macules are left behind after resolution.
*   **R** - Resolves spontaneously (self-limiting).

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

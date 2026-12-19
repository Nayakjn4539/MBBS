---
status: pending
tags: []
subject: Dermatology
topic: Nail Disorders
up: 215
---

# Onychotillomania

**Overview and Definition**
Onychotillomania is a recognized nail picking disorder. It belongs to a spectrum of compulsive, body-focused repetitive behaviors that also includes [[onychophagia]] (nail biting) and [[trichotillomania]] (the abnormal urge to pull out hair). Because these conditions share a similar psychiatric profile and mechanism of physical self-trauma, they are often grouped together in clinical management.

> [!warning] Diagram Alert
> flowchart illustrating the clinical overlap and shared management pathways between onychotillomania, onychophagia, and trichotillomania

**Clinical Manifestations and Complications**
While onychotillomania specifically refers to picking at the nails, the mechanical trauma inflicted on the nail unit yields consequences similar to severe nail biting. Continual and repetitive manipulation of the nails can result in the following clinical complications:
*   **Anatomic Alterations:** The behavior can greatly shorten the nail bed and cause direct, sometimes permanent, damage to the nail matrix.
*   **Secondary Dystrophies:**
    *   **Longitudinal melanonychia:** Repeated physical trauma to the nail structures can stimulate melanocytes, leading to the formation of dark, longitudinal pigmented bands within the nail plate. 
    *   **[[Pterygium]]:** Recurrent damage and subsequent scarring can lead to pterygium formation, where the proximal nail fold fuses with the underlying nail bed or matrix.

**Management and Therapeutic Strategies**
Curing compulsive habits directed at the nail unit is notoriously difficult and relies heavily on the patient possessing strong personal motivation. Management requires a multidisciplinary approach combining behavioral and psychiatric interventions. 

| Therapeutic Category | Specific Interventions |
| :--- | :--- |
| **Behavioral Modifications** | **Habit reversal training**: A primary modality that includes **awareness training** (recognizing the trigger and the act) and **competing response training** (substituting the picking action with a harmless physical movement). |
| **Pharmacotherapy** | Psychopharmacologic intervention is a viable option, particularly the use of **serotonin reuptake inhibitors**, which help mitigate the underlying compulsive urges. |
| **Alternative & Supportive** | Adequate **social support** is vital for long-term success. **Hypnosis** is also documented as an alternative therapeutic option. |

*Mnemonic for the Management of Compulsive Nail Disorders:*
Remember to pay **CASH** to stop the habit:
*   **C** - Competing response training
*   **A** - Awareness training
*   **S** - Serotonin reuptake inhibitors / Social support
*   **H** - Hypnosis / Habit reversal training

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

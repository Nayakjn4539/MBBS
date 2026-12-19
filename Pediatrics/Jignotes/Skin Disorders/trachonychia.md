---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 518
---

# trachonychia

### Definition
Trachyonychia, widely known in clinical practice as 20-nail dystrophy, is a benign disorder affecting the nail plates. 

### Clinical Features
The diagnosis is primarily clinical and is based on the distinct morphological changes seen on the nails:
*   **Surface Texture:** The condition is characterized by a distinctive **gray rough surface** across the affected nails.
*   **Morphology:** The hallmark clinical finding is the presence of **multiple, longitudinal, linear striations** extending over the fingernails and toenails. 
*   **Distribution:** As the alternative name 20-nail dystrophy implies, the condition typically affects all the nail plates simultaneously.

> [!warning] Diagram Alert
> illustration showing multiple longitudinal linear striations and a gray rough surface on all fingernails characteristic of trachyonychia

### Associated Conditions
While trachyonychia can occur as an isolated finding, it is very commonly associated with underlying immune-mediated or inflammatory skin disorders. The most common associations include:

| Associated Disorder | Relationship to Trachyonychia |
| :--- | :--- |
| **[[Alopecia areata]]** | One of the most common underlying dermatological associations. |
| **[[Psoriasis]]** | Frequently linked with this form of nail dystrophy. |
| **[[Lichen planus]]** | A common papulosquamous disorder associated with these nail changes. |

*Mnemonic to Remember Associations:*
To easily remember the common skin disorders associated with Trachyonychia, remember your **PAL**:
*   **P** - Psoriasis
*   **A** - Alopecia areata
*   **L** - Lichen planus

### Prognosis and Course
*   In the pediatric population, trachyonychia is predominantly a **self-limiting condition**. 
*   Because it tends to resolve spontaneously over time in children, extensive medical or invasive interventions are generally not required, and management primarily involves observation and parental reassurance.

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

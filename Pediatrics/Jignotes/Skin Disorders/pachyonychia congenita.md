---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 519
---

# Pachyonychia Congenita

**Pachyonychia congenita** is a rare autosomal dominant disorder with distinct dermatological and mucosal manifestations. 

### Clinical Features
The hallmark features of this condition include:
*   **Nail Manifestations**: Gross thickening of the nail plates, which is clinically described as "tenting" of the nails.
*   **Oral Manifestations**: Oral lesions that typically present in the form of [[leukoplakia]] (e.g., affecting the [[tongue]]).
*   **Cutaneous Manifestations**: The presence of keratoderma involving both the palms and soles.

> [!warning] Diagram Alert
> Clinical images showing massive thickening and tenting of the nail plates and leukoplakia of the tongue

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

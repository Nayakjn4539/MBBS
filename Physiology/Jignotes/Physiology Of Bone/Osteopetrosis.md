---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Bone
up: 955
---

# Osteopetrosis

**Definition**
Osteopetrosis is a rare and often severe metabolic bone disease characterized by defective [[osteoclasts]] that are unable to properly resorb bone in their usual fashion. 

**Pathophysiology**
The normal balance of bone remodeling is disrupted due to the failure of osteoclasts to break down and resorb bone matrix. 
*   **Defective Resorption:** Because of the impaired osteoclast function, the process of [[bone resorption]] is significantly diminished or absent.
*   **Unopposed Bone Formation:** As a result of the lack of resorption, the action of [[osteoblasts]] (the cells responsible for [[bone formation]]) goes unopposed. This leads to an unusual, continuous, and excessive increase in bone formation and mass.

**Clinical Features**
The excessive bone deposition without appropriate remodeling leads to several clinical manifestations:
*   **Skeletal Changes:** Patients exhibit significantly increased bone density and the bones become abnormally thick and deformed.
*   **Neurologic Deficits:** As the bones thicken and overgrow, they can narrow the foramina (openings) through which cranial and spinal nerves pass. This bone overgrowth compresses the nerves, leading to various neurologic deficits.
*   **Hematologic Abnormalities:** The overgrowth of cortical and trabecular bone progressively obliterates the marrow cavity. This reduction in bone marrow space impairs normal hematopoiesis, leading to severe hematologic abnormalities (such as [[Definition and Classification of Anemia|anemia]] or pancytopenia).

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

---
status: pending
tags: []
subject: Dermatology
topic: Panniculitis
up: 229
---

# Cold Panniculitis

**Definition and Classification**
*   Cold panniculitis is a secondary, physical form of panniculitis characterized by localized inflammation of the subcutaneous fat following exposure to cold temperatures. 
*   It falls under the category of **lobular panniculitides** because the inflammatory process primarily affects the fat lobules rather than the fibrous septa.

**Etiology and Triggers**
The condition is induced directly by physical injury to the adipose tissue from cold temperatures. Common scenarios include:
*   **Ice Application:** Direct contact with cold objects, often termed *ice-pack dermatosis*.
*   **Medical Interventions:** Therapeutic total body cooling (e.g., for cardiac arrhythmias).
*   **Environmental Exposure:** Winter outdoor activities, such as horseback riding in cold climates, which can lead to *equestrian perniosis*.

**Clinical Features**
*   Presents clinically as firm, erythematous, and sometimes tender subcutaneous nodules or plaques at the site of cold exposure.
*   The lesions are strictly localized to the anatomic areas directly exposed to low temperatures.

> [!warning] Diagram Alert
> Illustration showing an ice pack applied to the skin, followed by the development of an erythematous subcutaneous nodule, demonstrating the pathogenesis and clinical presentation of cold panniculitis

**Histopathology**
A deep incisional biopsy (or excisional biopsy) reaching the deep subcutaneous fat is optimal for evaluating any panniculitis. In cold panniculitis, microscopic examination reveals:
*   **Pattern:** Lobular panniculitis pattern.
*   **Cellular Death:** Necrosis of adipocytes within the lobules of the upper subcutaneous fat, located just adjacent to the lower dermis.
*   **Inflammatory Infiltrate:** A mixed inflammatory infiltrate comprising [[lymphocytes]], [[Leukocyte Classification#Neutrophils|neutrophils]], and foam cells.
*   **Additional features:** The formation of microcysts can sometimes be observed within the damaged fat.

*Mnemonic for Histology & Diagnosis of Cold Panniculitis:* **COLD**
*   **C**linical history is essential (histology alone is nonspecific).
*   **O**uter/Upper subcutaneous fat is primarily affected.
*   **L**obular pattern with lymphocytes.
*   **D**estruction (necrosis of adipocytes).

**Diagnosis**
*   Because the histological findings are not completely specific to this disease, clinical correlation is absolutely critical.
*   The definitive diagnosis relies heavily on eliciting a clear **history of cold exposure** that correlates with the affected anatomic sites.

| Diagnostic Feature | Description |
| :--- | :--- |
| **Primary Lesion** | Subcutaneous nodules or plaques |
| **Key Historical Finding** | Recent history of cold exposure (e.g., ice packs, winter sports) |
| **Histological Pattern** | Lobular panniculitis |
| **Infiltrate Type** | Mixed (lymphocytes, neutrophils, foam cells) |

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

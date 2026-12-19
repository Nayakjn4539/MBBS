---
status: pending
tags: []
subject: Dermatology
topic: Cysts
up: 273
---

# Bronchogenic Cyst

**Overview**
A bronchogenic cyst is a rare, congenital form of a cutaneous columnar cyst. These lesions are embryologic remnants of the developing respiratory tract that become sequestered in the skin and subcutaneous tissue.

**Epidemiology**
*   **Gender Predilection:** There is a strong male predominance. Boys are affected four times more often than girls (4:1 ratio).
*   **Age:** Typically present at birth or noticed in early childhood. 

**Clinical Features**
*   **Morphology:** Usually presents as small, solitary subcutaneous cysts or draining sinuses. 
*   **Depth:** They are typically localized to the subcutaneous tissue and rarely connect to deeper, underlying structures.
*   **Common Locations:** 
    *   Most frequently found in the region of the suprasternal notch or directly over the manubrium sterni.
    *   Less commonly found on the chin, neck, and abdominal wall.
    *   Rarely, they can present in a scapular location.

> [!warning] Diagram Alert
> Anatomical diagram of the anterior chest and neck highlighting the suprasternal notch, manubrium sterni, chin, and abdominal wall to show the typical distribution of bronchogenic cysts

**Histopathology**
The diagnosis is typically confirmed via microscopic examination, which reveals structures mirroring the respiratory tract. 
*   **Cyst Lining:** The wall is characteristically lined by respiratory epithelium (ciliated, pseudostratified columnar epithelium).
*   **Wall Components:** The tissue surrounding the cyst often contains:
    *   Seromucinous glands
    *   Underlying fibromuscular connective tissue
    *   Cartilage (a key distinguishing feature)
*   **Ectopic Tissue:** Occasionally, gastric mucosa may also be identified within the cyst. 

**Complications and Management**
*   **Complications:** The primary complication is a secondary bacterial infection of the cyst or sinus tract. 
*   **Treatment:** Definitive management is complete surgical resection. In cases of an infected bronchogenic cyst, initial drainage is performed to clear the infection, followed later by complete excision to prevent recurrence.

### Summary Table

| Clinical Feature | Description |
| :--- | :--- |
| **Cyst Classification** | Cutaneous columnar cyst |
| **Gender Bias** | Males predominantly (4:1) |
| **Classic Locations** | Suprasternal notch, manubrium sterni |
| **Diagnostic Histology** | Respiratory epithelium, cartilage, seromucinous glands |
| **Definitive Treatment** | Surgical excision |

### Mnemonics for Bronchogenic Cysts

*To easily remember the classic locations, think **MASC**:*
*   **M** - Manubrium sterni
*   **A** - Abdominal wall
*   **S** - Suprasternal notch (most common)
*   **C** - Chin / Cervical (neck)

*To remember the key clinical and histologic features, think **BRONCH**:*
*   **B** - **Boys** (affected 4x more than girls)
*   **R** - **Respiratory epithelium** (lines the cyst)
*   **O** - **Over manubrium** (classic site)
*   **N** - **Nodule/Cyst** (subcutaneous)
*   **C** - **Cartilage** (found in the cyst wall)
*   **H** - **Hole** (can present as draining sinuses)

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

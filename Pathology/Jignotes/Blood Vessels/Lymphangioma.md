---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 386
---

# Lymphangioma

A lymphangioma is a benign tumour or hamartoma of the lymphatic system, representing the lymphatic counterpart of a haemangioma. 

### Classification
Lymphangiomas are primarily classified into two main clinicopathologic types:
1. **Simple (Capillary) Lymphangioma**
2. **Cavernous Lymphangioma** (also known as cystic lymphangioma or cystic hygroma)

---

### 1. Simple (Capillary) Lymphangioma
This is the less extensive variant that typically involves superficial structures.

*   **Common Sites:** They are most commonly found in the subcutaneous tissue and skin of the head, neck, and axilla. They frequently develop in the [[oral cavity]], particularly on the tongue (producing [[macroglossia]]), on the lips (producing macrocheilia), or on the cheeks. 
*   **Gross Features:** They present as slightly elevated or pedunculated lesions that are typically small, measuring about 1 to 2 cm in diameter.
*   **Microscopic Features:** 
    *   Characterized by a network of small, capillary-sized lymphatic spaces.
    *   The spaces are lined by a normal-appearing flattened [[Mechanisms maintining Fluidity of Blood|endothelium]].
    *   The lumina contain clear fluid ([[lymph]]) and lack red blood cells, which helps differentiate them histologically from haemangiomas.
    *   The vascular spaces are separated by a supportive connective tissue stroma.

---

### 2. Cavernous Lymphangioma (Cystic Hygroma)
This is a more extensive and clinically significant variant that often involves deeper anatomical structures.

*   **Common Sites:** Predominantly involves deeper structures such as the lateral side of the neck, axilla, mediastinum, and retroperitoneum. Rare giant forms can affect large subcutaneous areas of the face or extremities.
*   **Clinical Features:** Often presents in children and can produce gross deformity. Unlike some haemangiomas, cavernous lymphangiomas show no tendency to regress spontaneously. 
*   **Gross Features:** They appear as red-blue, soft, spongy masses. They are typically unencapsulated with poorly defined margins. Because of their infiltrative growth into adjacent tissues, they are notoriously difficult to completely remove surgically.
*   **Microscopic Features:**
    *   Composed of markedly dilated, large cavernous vascular spaces.
    *   The cystic spaces are lined by flattened endothelial cells and are filled with lymph.
    *   The intervening connective tissue stroma is generally scant but characteristically contains scattered lymphoid aggregates.

> [!warning] Diagram Alert
> Microscopic structure of a cavernous lymphangioma showing large, dilated, cystic lymphatic spaces lined by flat endothelial cells, containing pale lymph fluid, with intervening connective tissue stroma containing prominent lymphoid aggregates.

---

### Mnemonic for Cavernous Lymphangioma Features
To remember the key characteristics of Cavernous Lymphangioma, use the mnemonic **C L E A R**:
*   **C**avernous/Cystic spaces filled with lymph
*   **L**ymphoid aggregates present in the stroma
*   **E**xtensive involvement (neck, axilla, deep structures)
*   **A**bsent capsule (unencapsulated, margins not well-defined, difficult to excise)
*   **R**egress? No (shows no tendency to spontaneously regress)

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

---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 968
---

# Fibrous Dysplasia

### Definition and Aetiology
*   Fibrous dysplasia is a benign, tumour-like lesion of the bone.
*   It is considered a developmental condition rather than a true neoplasm.
*   The pathogenesis is characterized by the localized replacement of normal bone marrow and cancellous bone by a proliferation of fibrous tissue and haphazardly arranged woven bone.

### Morphological Features
> [!warning] Diagram Alert
> microscopic view of fibrous dysplasia showing irregularly shaped woven bone trabeculae resembling chinese letters within a fibrous stroma without osteoblastic rimming

**Gross Pathology:**
*   The normal bone is replaced by a localized, solid, and fibrous mass that expands the affected area. 

**Microscopic Pathology:**
*   **Bony Architecture:** The lesion is characterized by disorganized, irregularly shaped bony trabeculae composed of immature woven bone.
*   **Classic Shapes:** The trabeculae classically exhibit a **fish-hook appearance** or **Chinese-letter appearance**.
*   **Stromal Background:** The abnormal bone is embedded within and completely surrounded by a cellular background of fibrous tissue.
*   **Key Diagnostic Feature:** There is a characteristic absence of **osteoblastic rimming** around the bony trabeculae. (Unlike normal active bone formation which is lined by plump osteoblasts, this lining is missing in fibrous dysplasia).

### Summary of Pathological Features
| Feature | Finding in Fibrous Dysplasia |
| :--- | :--- |
| **Nature of Lesion** | Benign tumour-like lesion |
| **Bone Type** | Immature woven bone |
| **Trabecular Shape** | Chinese-letter appearance or fish-hook appearance |
| **Surrounding Stroma** | Fibrous tissue |
| **Osteoblastic rimming** | Characteristically absent |

### Complications
*   **Malignant Transformation:** While benign in nature, fibrous dysplasia can occasionally act as a precursor lesion. It is a recognized cause for the development of secondary **[[Osteosarcoma]]** (alongside other conditions like [[Paget's Disease of Bone|Paget's disease]]).

*(Note: Clinical medicine often further classifies this disease into monostotic, polyostotic, and McCune-Albright syndrome based on skeletal involvement and endocrine abnormalities. This supplementary clinical classification extends beyond the provided text and should be independently verified).*

### Mnemonic for Microscopic Features
**"FISH"**
*   **F**ibrous tissue stroma replacing normal bone
*   **I**rregular woven bone
*   **S**hapes like a Chinese-letter appearance or fish-hook appearance
*   **H**ardly any osteoblastic rimming (characteristically absent!)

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

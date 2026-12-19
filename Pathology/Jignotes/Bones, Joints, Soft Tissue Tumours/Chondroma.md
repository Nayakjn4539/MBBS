---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 961
---

# Chondroma

#### Overview and Histogenesis
*   **Definition:** A chondroma is a benign tumor composed of mature cartilage. 
*   **Tissue of Origin:** It arises from mesenchymal cells (connective tissue) that undergo cartilaginous differentiation. 
*   **Nomenclature:** In neoplastic nomenclature, benign mesenchymal tumors are designated by adding the suffix *-oma* to the cell or tissue of origin (e.g., cartilage becomes chondroma).
*   **Classification:** It is formally classified under the category of cartilage forming tumors of the bone.

#### Anatomical Distribution
Unlike many other bone tumors that prefer the long bones of the leg or arm, the chondroma has a very specific predilection:
*   **Compartment:** It typically arises centrally within the medulla (medullary cavity) of the bone.
*   **Specific Bones:** It most frequently involves the small bones of the appendicular skeleton, classically localizing to the hands and feet.

> [!warning] Diagram Alert
> diagram illustrating a cross-section of a small tubular bone (e.g., phalanx of the hand) showing a well-circumscribed, lobulated cartilaginous lesion growing within the central medullary cavity

#### Associated Syndromes
While many chondromas occur sporadically as solitary lesions, they can also present as multiple lesions in specific syndromic settings:
*   **Maffucci syndrome:** A rare genetic disorder characterized by the presence of multiple cartilage-forming tumors (enchondromatosis). 

#### Differential Diagnosis: Benign vs. Malignant
It is a crucial diagnostic step to differentiate a benign chondroma from its malignant counterpart, the [[chondrosarcoma]]. The table below highlights their contrasting clinicopathological features based on the source text:

| Feature | Chondroma | Chondrosarcoma |
| :--- | :--- | :--- |
| **Biological Behavior** | Benign tumor | Malignant tumor |
| **Cellular Origin** | Mesenchymal cells forming cartilage | Mesenchymal cells forming cartilage |
| **Classic Location** | Medulla of small bones (hands and feet) | Medulla of the pelvis or central skeleton |

*Note: Always remember that while both tumors arise in the medulla, their skeletal distribution (appendicular small bones vs. axial/central skeleton) provides a massive clue in diagnosis.*

#### Mnemonic for Quick Recall
To remember the high-yield exam facts about Chondromas, use the mnemonic **C-H-A-M-P**:
*   **C** – **Cartilage forming tumor**
*   **H** – **Hands** (and feet) are the classic locations
*   **A** – Arises centrally in the **medulla**
*   **M** – **Mesenchymal origin** and associated with **Maffucci syndrome**
*   **P** – **Phalanges** (small bones) are predominantly affected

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

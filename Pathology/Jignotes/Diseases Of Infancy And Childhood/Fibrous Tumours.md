---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 349
---

# Fibrous Tumours

### Fibrous Tumours of Infancy and Childhood

#### General Characteristics of Pediatric Soft Tissue Neoplasms
*   Virtually any tumor may be encountered in children, but the most common neoplasms of childhood are soft-tissue tumors of mesenchymal derivation.
*   Within this wide array of pediatric growths, [[Vascular Anomalies|hemangiomas]], fibrous lesions, and [[teratomas]] are considered highly significant and deserve special clinical and pathological mention.
*   Malignant variations, broadly categorized as soft tissue sarcomas, are noted across various pediatric age groups ranging from infants (0-4 years) to older children (10-14 years).

#### Congenital-Infantile Fibrosarcoma
A highly significant malignant fibrous tumor presenting in early life is the congenital-infantile fibrosarcoma. 

*   **Molecular Pathology:** A defining feature of these pediatric fibrous tumors is the presence of a specific fusion transcript resulting from chromosomal aberrations.
*   **Diagnostic Utility:** The identification of this specific fusion transcript is most commonly found in congenital-infantile fibrosarcomas, serving as a highly reliable and useful diagnostic marker for pathologists to distinguish it from other pediatric spindle cell lesions.
*   **Morphological Features of Fibrosarcoma:** 
    *   *Macroscopic:* Generally presents as a grey-white, firm, lobulated, and characteristically circumscribed mass. The cut surface is soft and "fishflesh-like", often demonstrating foci of [[Tissue Necrosis|necrosis]] and haemorrhages.
    *   *Microscopic:* Composed of uniform, spindle-shaped [[Scleroderma|fibroblasts]] arranged in intersecting fascicles. Well-differentiated tumors characteristically display a classic **"herring-bone pattern"**. Poorly-differentiated forms exhibit a highly pleomorphic appearance with frequent mitoses and bizarre cells.

#### Fibromatosis Colli (Congenital Torticollis)
While not a true malignancy, this is a notable pediatric fibrous lesion that mimics a tumor.
*   **Definition:** Also known as wry neck, this is a specialized form of fibromatosis presenting as a distinct structural deformity.
*   **Clinical Presentation:** It manifests as a deformity in which the head is bent to one side while the chin points to the opposite side.
*   **Onset:** It frequently occurs as [[congenital torticollis]] directly in infants, fitting the spectrum of early-life fibrous lesions.

> [!warning] Diagram Alert
> Flowchart illustrating the diagnostic workup for pediatric soft tissue tumors, highlighting the branching path from mesenchymal derivation to specific molecular testing for fusion transcripts in congenital-infantile fibrosarcoma

#### Summary Table of Notable Childhood Mesenchymal Lesions

| Lesion Type | Key Characteristics | Key Pathological / Molecular Marker |
| :--- | :--- | :--- |
| **Hemangiomas** | Most common benign soft-tissue tumors of infancy | Endothelial cell proliferation |
| **Teratomas** | Tumors containing recognizable tissues from multiple germ cell layers | Variable mature or immature tissue elements |
| **Congenital-infantile fibrosarcoma** | Malignant fibrous tumor of early childhood | Specific fusion transcript |
| **Fibromatosis colli** | Fibrous condition causing neck deformity | Fibrous tissue proliferation in neck muscles |

#### Easy Mnemonic
To remember the three most specially mentioned soft-tissue/mesenchymal growths in childhood, use **HFT** (High Frequency Tumors):
*   **H** – Hemangiomas
*   **F** – Fibrous lesions (e.g., congenital-infantile fibrosarcoma)
*   **T** – Teratomas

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

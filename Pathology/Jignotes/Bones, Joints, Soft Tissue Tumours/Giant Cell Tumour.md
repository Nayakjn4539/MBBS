---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 964
---


# Giant Cell Tumour of Bone (Osteoclastoma)

**Definition and Overview**
Giant Cell Tumour (GCT) of bone, also commonly referred to as Osteoclastoma, is a locally aggressive bone neoplasm. It is fundamentally composed of a network of proliferating neoplastic mononuclear stromal cells interspersed with a profuse, uniform distribution of reactive multinucleated giant cells.

**Epidemiology**
*   **Age:** Predominantly affects young adults, typically arising between **20 to 50 years** of age.
*   **Gender:** Exhibits a slight female predominance (F>M).

**Anatomic Location**
*   **Primary Site:** Arises almost exclusively in the epiphysis of long bones.
*   **Common Bones:** The vast majority of these tumours occur in the region of the knee, specifically targeting the distal femur and proximal tibia.

> [!warning] Diagram Alert
> Illustration of a long bone showing an expansile, lytic lesion located precisely at the epiphysis, demonstrating the classic location of a Giant Cell Tumour.

**Pathogenesis and Genetics**
*   The true neoplastic driving force in GCT is not the giant cells themselves, but the background **mononuclear stromal cells**.
*   These stromal cells recruit and stimulate the fusion of monocytes to form the numerous, large, osteoclast-like **multinucleated giant cells** that heavily populate the tumour and cause extensive, destructive bone resorption.

**Clinical Features**
*   **Pain and Swelling:** Patients typically present with progressive bone pain and localized swelling over the affected joint.
*   **Complications:** Because of the destructive nature of the lesion, it frequently presents as a sudden pathologic fracture.

**Radiological Findings**
*   Radiographically, GCT presents as a massive, eccentric, destructive lytic lesion situated in the epiphysis.
*   The expanding mass commonly thins and lifts the periosteum, creating a characteristic **soap bubble appearance** on imaging.
*   The lesion typically lacks a sclerotic margin and appears "punched-out".

**Gross Morphology**
*   The involved end of the long bone is notably expanded by the tumour.
*   On sectioning, the tumour mass is typically circumscribed, soft, and dark tan or red-brown.
*   Extensive areas of [[haemorrhage]] and prominent [[Tissue Necrosis|necrosis]] are classic macroscopic features.

**Microscopic Pathology**
*   **Mononuclear Stromal Cells:** Plump, uniformly appearing mononuclear cells form the neoplastic stromal background of the tumour.
*   **Multinucleated Giant Cells:** Immense, osteoclast-like giant cells are regularly and uniformly distributed throughout the mononuclear stroma.
*   The nuclei within the giant cells generally mirror the morphologic features of the nuclei within the surrounding stromal cells.

> [!warning] Diagram Alert
> Microscopic view showing numerous large, pink multinucleated giant cells evenly dispersed among a sea of uniform, plump mononuclear stromal cells.

**Differential Diagnosis**
Other bone lesions containing giant cells must be differentiated from GCT based on distinct microscopic and clinical features:

| Disease Entity | Key Differentiating Features |
| :--- | :--- |
| **[[Aneurysmal Bone Cyst]]** | Consists of blood-filled cystic spaces separated by connective tissue septae containing osteoid and osteoclast-like giant cells. |
| **Brown Tumour of [[Hyperparathyroidism]]** | Seen in the setting of hyperparathyroidism; giant cells are usually grouped around areas of haemorrhage, bone rarefaction, and fibrosis. |
| **Chondroblastoma** | Epiphyseal lesion occurring mostly in individuals under 20; composed of uniform cells with "coffee bean" nuclei and islands of hyaline cartilage. |

**Treatment and Prognosis**
*   **Management:** Treatment usually involves aggressive surgical curettage. 
*   **Prognosis:** Despite being a histologically benign entity, GCT is a locally aggressive tumour with a notable tendency for local recurrence after excision. Rarely, it can produce "benign" pulmonary metastases.

**Mnemonic for Giant Cell Tumour:**
**SOAP**
*   **S**tromal cells are the actual neoplastic cells.
*   **O**steoclastoma (alternative name) / **O**ver 20 years old (typically 20-50 years).
*   **A**rticular ends of long bones (Epiphysis).
*   **P**roximal tibia & distal femur / **P**athologic fractures / **P**ictures show "Soap bubble" appearance.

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

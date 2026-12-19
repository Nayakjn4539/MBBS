---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 982
---

# Tenosynovial Giant Cell Tumour

#### Introduction and Synonyms
*   Commonly referred to as **Giant cell tumour of tendon sheath** or **Nodular tenosynovitis**.
*   It is a localized, benign, proliferative tumour-like lesion arising from synovial tissues.
*   It shares histological similarities with its diffuse counterpart, pigmented villonodular synovitis, but presents as a discrete mass.

#### Clinical Presentation and Site
*   Most frequently arises in the **tendons of fingers**.
*   The tumour nodule is intimately attached to the underlying [[tendon]], which may even be grooved by the pressure of the expanding mass.

#### Gross Pathology
*   **Size:** Typically small, usually measuring **less than 2 cm** in diameter.
*   **External Appearance:** Forms a solitary, circumscribed, pedunculated, and lobulated nodule.
*   **Cut Section:** The sectioned surface characteristically displays a **yellowish-brown** colour (due to the accumulation of lipid and iron).

#### Microscopic Pathology (Histology)
The lesion is classically well-encapsulated and presents a highly distinctive, mixed cellular proliferation:
*   **Mononuclear Stromal Cells:** The bulk of the tumour consists of sheets of small, oval to spindle-shaped cells.
*   **Giant Cells:** Dispersed throughout the stroma are osteoclast-like **multinucleate giant cells**.
*   **Lipid-laden Cells:** A prominent feature is the presence of foamy **xanthoma cells** (lipid-containing histiocytes).
*   **Pigmentation:** Many of the mononuclear spindle-shaped cells contain iron pigment, presenting as **haemosiderin-laden cells**.
*   **Stroma:** Interspersed with irregular bundles of **[[Alveolar-Capillary Membrane|collagen]]**.

> [!warning] Diagram Alert
> Gross and microscopic features of Giant cell tumour of tendon sheath illustrating a lobulated nodule, spindle cells, multinucleate giant cells, foamy xanthoma cells, and haemosiderin pigment

#### Summary Table: Pathological Features

| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | Solitary, lobulated, pedunculated nodule (< 2 cm); closely attached to the tendon. |
| **Cut Surface** | Yellowish-brown. |
| **Cellular Components** | Oval/spindle-shaped cells, multinucleate giant cells, and foamy xanthoma cells. |
| **Stroma and Pigment** | Irregular collagen bundles; prominent haemosiderin deposition. |

#### Mnemonic for Histological Features
To easily remember the microscopic triad/tetrad of this lesion, use the mnemonic **FISH**:
*   **F** – **F**oamy xanthoma cells
*   **I** – **I**rregular collagen bundles
*   **S** – **S**pindle to oval-shaped mononuclear cells
*   **H** – **H**aemosiderin pigment & **H**uge multinucleate giant cells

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

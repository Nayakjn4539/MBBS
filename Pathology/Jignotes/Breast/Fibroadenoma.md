---
status: pending
tags: []
  [Fibroadenoma, BreastPathology, PhyllodesTumour, BenignBreastDisease, FNAC]
subject: Pathology
topic: Breast
up: 848
---

# [[Pathology/Jignotes/Breast/Fibroadenoma|Fibroadenoma]] of the Breast

### Definition and Clinical Presentation

- **Fibroadenoma** is a common benign tumor of the female breast.
- Patients typically present clinically with a small, mobile mass that exhibits smooth margins.
- The mass is distinctly encapsulated and sharply demarcated from the surrounding normal breast tissue.

### Morphological Features

#### Gross Pathology

- **Size & Color:** Appears as a small, tan-colored tumor upon gross examination.
- **Capsule:** Characterized by a well-defined fibrous capsule that cleanly delimits the tumor mass from the adjacent normal breast parenchyma.

#### Microscopic Pathology

The microscopic evaluation of a fibroadenoma reveals a classic biphasic proliferation involving both the glandular epithelium and the stroma:

- **Epithelial Component:** The ductal epithelial cells are compressed by the surrounding connective tissue, creating characteristic slit-like spaces and a distinct staghorn appearance.
- **Stromal Component:** The background exhibits marked stromal hyperplasia. The connective tissue comprising the stroma may also undergo secondary changes, classically presenting with mucoid degeneration or myxoid degeneration.

> [!warning] Diagram Alert
> microscopic features of fibroadenoma showing compressed slit like spaces and staghorn epithelial cells surrounded by proliferating stroma

### Diagnosis and Cytopathology

- **Fine needle aspiration cytology (FNAC):** This technique is highly useful in the preoperative diagnosis of palpable breast lumps.
- FNAC findings are utilized to confidently distinguish a benign fibroadenoma from an infiltrating [[breast carcinoma]].

### Differential Diagnosis

The primary differential diagnosis for a fibroadenoma is the **[[Phyllodes Tumor]]** (also known as Cystosarcoma phyllodes). Both are fibroepithelial lesions, but they exhibit distinct microscopic and clinical differences.

| Feature                 | Fibroadenoma                                                 | Phyllodes tumour                                    |
| :---------------------- | :----------------------------------------------------------- | :-------------------------------------------------- |
| **Stromal Cellularity** | Displays normal to mildly increased stroma.                  | Demonstrates markedly enhanced stromal cellularity. |
| **Architecture**        | Characterized by a staghorn appearance and slit-like spaces. | Characterized by a prominent leaf-like pattern.     |

### Mnemonic for Fibroadenoma

Remember the key features of a Fibroadenoma with the mnemonic **MACS**:

- **M** – **M**obile mass with smooth margins.
- **A** – **A**ppearance is staghorn (for ductal epithelial cells).
- **C** – **C**apsulated, tan-colored, and sharply demarcated.
- **S** – **S**tromal hyperplasia and slit-like spaces.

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

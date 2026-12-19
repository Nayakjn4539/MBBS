---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 218
---
# Development of Salivary Glands

### General Principles of Salivary Gland Development

The [[salivary glands]] develop as solid outgrowths or buds from the buccal epithelium of the primitive oral cavity. The process is highly dependent on epithelial-mesenchymal interactions between the surface epithelium and the underlying neural crest-derived mesenchyme. 

*   **Initial Outgrowth:** Development begins with the formation of a solid mass or epithelial bud that grows downwards into the underlying mesoderm or [[mesenchyme]]. 
*   **Branching and Canalization:** These solid outgrowths branch repeatedly to establish the complex network of the duct system. Eventually, the solid epithelial cords undergo canalization (hollowing out) to form tubular ducts.
*   **Formation of Acini:** The blind, distal terminal ends of these branching ducts expand and differentiate into secretory acini.
*   **Connective Tissue Framework:** The surrounding mesenchyme condenses to form the capsule and the connective tissue septa that divide the glands into lobes and lobules.

Because the salivary glands originate near the junction of the ectoderm of the stomatodeum and the endoderm of the foregut, they have a mixed embryological derivation. 

> [!warning] Diagram Alert
> flowchart showing the solid epithelial bud branching into underlying mesenchyme and undergoing canalization to form ducts and terminal secretory acini

---

### Development of the Parotid Gland

The [[parotid gland]] is the first of the major salivary glands to appear during embryogenesis.

*   **Time of Appearance:** Early 6th week of intrauterine life.
*   **Embryological Origin:** It is derived from the oral ectoderm. 
*   **Morphogenesis:** It arises as an epithelial cord near the angle of the stomatodeum. These cords grow outward, extending between the maxillary process and the mandibular arch.
*   **Duct Formation:** The proximal portion of this cord canalizes to form the [[parotid duct]]. Following the fusion of the maxillary process and mandibular arch, the opening of the duct shifts into the vestibule of mouth, ultimately resting opposite the upper second molar. 
*   **Acinar Development:** The distal part of the cord extends deeply into the cheek mesenchyme, reaching the region of the developing ear, where it branches extensively to form the secretory [[alveoli]].

### Development of the Submandibular Gland

The [[submandibular gland]] develops shortly after the parotid gland.

*   **Time of Appearance:** Late 6th week of intrauterine life.
*   **Embryological Origin:** It is derived from the endoderm.
*   **Morphogenesis:** It begins as a single endodermal bud originating in the floor of the stomatodeum specifically at the linguogingival sulcus. 
*   **Duct Formation:** The outgrowth canalizes to form the submandibular duct, which ultimately opens onto the sublingual papilla in the floor of the mouth. 
*   **Acinar Development:** The distal end of the cord undergoes extensive branching morphogenesis to form both serous acini and mucous acini.

### Development of the Sublingual Gland

The [[sublingual gland]] is the last of the major salivary glands to develop.

*   **Time of Appearance:** 8th week of intrauterine life.
*   **Embryological Origin:** It is derived from the endoderm.
*   **Morphogenesis:** Unlike the parotid and submandibular glands which arise from a single bud, the sublingual gland arises from multiple endodermal buds located in the linguogingival sulcus. 
*   **Duct Formation:** Because it arises from multiple buds, it maintains multiple individual ducts (10-12 ducts) that open independently into the floor of the mouth along the sublingual fold.

---

### Summary of Major Salivary Gland Development

| **Gland** | **Time of Appearance** | **Embryological Origin** | **Site of Origin** | **Duct Opening** |
| :--- | :--- | :--- | :--- | :--- |
| **Parotid Gland** | Early 6th week | Ectoderm | Angle of stomatodeum | Vestibule (opposite upper 2nd molar) |
| **Submandibular Gland** | Late 6th week | Endoderm | Linguogingival sulcus | Sublingual papilla |
| **Sublingual Gland** | 8th week | Endoderm | Multiple buds in linguogingival sulcus | Sublingual fold (multiple ducts) |

> **Mnemonic for Salivary Gland Origins:**
> **"P.E.S.E."** 
> **P**arotid = **E**ctoderm 
> **S**ubmandibular & **S**ublingual = **E**ndoderm 
> *(Alternatively: "Parotid is Prime and starts Outside (Ectoderm). Submandibular is Second, Sublingual is SLow (8th wk) and they start Inside (Endoderm).")*

---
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

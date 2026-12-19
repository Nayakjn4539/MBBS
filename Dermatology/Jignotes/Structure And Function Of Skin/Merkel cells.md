---
status: Done
tags: []
subject: Dermatology
topic: Structure And Function Of Skin
up: 1.2
Date: 2026-03-05
Time: 09:50
video link:
---
### Origin and Anatomical Location
Merkel cells are specialized [[dendritic cells]] that originate from the ectoderm of the neural crest. They are located in the stratum basale (the basal layer of the [[epidermis]]), positioned directly above the basement membrane zone. Anatomically, they are predominantly found in the palms and soles, oral mucosa, genital mucosa, nail bed, and follicular infundibula.

>[!Warning] Diagram alert: 
Ultrastructure of a Merkel cell situated in the basal epidermis, detailing its lobulated nucleus, dense-core neurosecretory granules, paranuclear whorl of keratin filaments, desmosomal attachments to adjacent keratinocytes, and the synaptic junction with an unmyelinated sensory axon terminal

### Structural Characteristics and Innervation
- **Cellular Connections:** Unlike melanocytes, they establish direct connections with adjacent [[keratinocytes]] via desmosomes.
- **Intracellular Components:** Their cytoplasm contains a distinctive paranuclear whorl of intermediate keratin filaments and intracytoplasmic dense-core neurosecretory granules.
- **Neural Supply:** They are supplied by myelinated nerves that lose their myelin sheaths as they approach the epidermis. These nerves continue onward as unmyelinated axons that are surrounded by the cytoplasm and basement membranes of [[Leprosy|Schwann cells]].
- **Synaptic Junction:** The apposition between the cell and the axon terminals exhibits structural features characteristic of synapses.

### Physiologic Function
Functionally, they act as slow-adapting [[mechanoreceptors]] with a low light threshold, specialized for the sensation of fine touch.

### Immunohistochemical Markers
Identification of these cells relies heavily on specific immunohistochemical stains that highlight their dual epithelial and neuroendocrine features.

| Marker Category    | Specific Markers                                         | Diagnostic Significance                                                                                                      |
| :----------------- | :------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------- |
| **Epithelial**     | <font color="#00b0f0">Cytokeratin 20 (CK20)</font>       | Displays a highly characteristic "paranuclear dot pattern" that corresponds to the intracellular whorl of keratin filaments. |
| **Neuroendocrine** | <font color="#00b0f0">Chromogranin, Synaptophysin</font> | Confirm the neuroendocrine differentiation and presence of neurosecretory granules.                                          |

### Clinical Correlation: Merkel Cell Carcinoma (MCC)
![[Merkel Cell Carcinoma]]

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

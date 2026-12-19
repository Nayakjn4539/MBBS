---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1153
---
# Gingiva

### Definition and Core Features
The **gingivae** (gums) are soft tissues that envelop the alveolar processes of the upper and lower jaws and surround the necks of the teeth. 
*   **Gross Appearance:** Normal, healthy gingivae appear pale pink and stippled, which contrasts with the adjacent red, shiny, and smooth alveolar mucosa.
*   **Histological Structure:** They are composed of dense fibrous connective tissue covered by a protective layer of [[stratified squamous epithelium]]. 

### Parts of the Gingiva
Each gum is anatomically divided into two distinct regions:
1.  **Free part (Marginal Gingiva):** The unattached coronal portion that surrounds the neck of the tooth like a collar.
2.  **Attached part:** The portion firmly fixed to the underlying alveolar arch of the jaw. The fibrous connective tissue of the attached gum is directly continuous with the periosteum lining the tooth alveoli (the periodontal membrane).

> [!warning] Diagram Alert
> cross-section of a tooth and surrounding gingiva showing the free gingiva, attached gingiva, alveolar bone, and periodontal membrane

### Nerve Supply
The sensory innervation of the gingivae is provided by the maxillary (V2) and mandibular (V3) divisions of the trigeminal nerve. 

| Jaw Area | Anatomical Aspect | Sensory Innervation |
| :--- | :--- | :--- |
| **Upper Gums** | Labial/Buccal side | Anterior, middle, and posterior superior alveolar nerves (V2) |
| | Lingual/Palatal side | Greater palatine and nasopalatine nerves (V2) |
| **Lower Gums** | Labial/Buccal side | Buccal branch of mandibular nerve and incisive branch of mental nerve (V3) |
| | Lingual side | Lingual nerve (V3) |

### Lymphatic Drainage
The lymphatic vessels of the gingivae follow regional drainage pathways:
*   **Upper Gums:** Drain primarily into the submandibular nodes.
*   **Lower Gums:** 
    *   *Anterior portion:* Drains into the submental nodes.
    *   *Posterior portion:* Drains into the submandibular nodes.

*Mnemonic for Lower Gum Drainage:* **A**nterior to **M**ental, **P**osterior to **M**andibular (**AM-PM**).

### Articulation
*   The specialized fibrous joint between the root of the tooth and the alveolar socket (which the gums help protect and cover) is classified as a gomphosis (a peg-and-socket joint).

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

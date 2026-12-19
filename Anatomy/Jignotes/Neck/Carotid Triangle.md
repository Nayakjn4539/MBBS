---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1097
---
# Carotid Triangle

### Boundaries

The Carotid Triangle is a major subdivision of the anterior triangle of the neck, known for housing a high density of major blood vessels. 

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Anterosuperiorly** | Posterior belly of the digastric muscle and the stylohyoid muscle. |
| **Anteroinferiorly** | Superior belly of the omohyoid muscle. |
| **Posteriorly** | Anterior border of the sternocleidomastoid muscle. |

> [!warning] Diagram Alert
> boundaries and contents of the carotid triangle of the neck

### Roof
The roof covering the carotid triangle is formed by the following layers, from superficial to deep:
1. **Skin**.
2. **Superficial Fascia**, which contains:
    *   The platysma muscle.
    *   The cervical branch of the facial nerve.
    *   The transverse cutaneous nerve of the neck.
3. **Investing layer** of deep cervical fascia.

### Floor
The floor of the triangle is muscular and membranous, formed by parts of the following structures:
*   Middle constrictor of the pharynx.
*   Inferior constrictor of the pharynx.
*   Thyrohyoid membrane.

### Contents
The carotid triangle is surgically significant because it contains vital neurovascular structures. The key contents include:

#### 1. Arteries
*   **Common carotid artery**: Found with the carotid sinus and the carotid body at its termination. 
*   **Internal carotid artery**.
*   **External carotid artery** and its initial five branches:
    *   *Superior thyroid artery* 
    *   *Ascending pharyngeal artery* 
    *   *Lingual artery* 
    *   *Facial artery* 
    *   *Occipital artery* 

> **Mnemonic for External Carotid Artery Branches:**
> **S**ome **A**natomists **L**ike **F**reaking **O**ut **P**oor **M**edical **S**tudents
> (*Superior thyroid, Ascending pharyngeal, Lingual, Facial, Occipital, Posterior auricular, Maxillary, Superficial temporal*). *Note: Only the first five branches are typically found within the carotid triangle itself.*

#### 2. Veins
*   **[[Internal jugular vein]]**.
*   Tributaries draining into the internal jugular vein corresponding to the branches of the external carotid artery (e.g., common facial vein, lingual vein, superior thyroid vein, middle thyroid vein).

#### 3. Nerves
*   **Vagus nerve (Cranial Nerve X)**: Runs vertically within the [[Carotid sheath]].
*   **Spinal part of the Accessory nerve (Cranial Nerve XI)**.
*   **Hypoglossal nerve (Cranial Nerve XII)**: Crosses the triangle.
*   **Glossopharyngeal nerve (Cranial Nerve IX)**: Located deeply in the upper part of the triangle.
*   **Ansa Cervicalis**: The superior root, the loop, and the inferior root are located in relation to the anterior aspect of the carotid sheath.
*   **Sympathetic Trunk**: Situated posteromedial to the carotid sheath.
*   **Laryngeal Nerves**: Internal laryngeal nerve in the thyrohyoid interval, and the external laryngeal nerve which supplies the cricothyroid muscle.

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

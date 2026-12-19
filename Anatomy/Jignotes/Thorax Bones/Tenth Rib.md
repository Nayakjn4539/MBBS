---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 430
---

# Tenth Rib

### Classification and Identification
* The tenth rib is classified as an **atypical rib** of the thoracic cage.
* It belongs to the category of **false ribs** (specifically, [[vertebrochondral ribs]]) because it does not articulate directly with the [[sternum]]. 
* *Variant Presentation:* While the tenth rib usually connects to the costal cartilage above it, it can occasionally present as a floating rib. The incidence of this variation ranges from 35% to 70%, depending heavily on genetic ancestry.

### Anatomical Features and Articulations
* **Posterior (Vertebral) End:** Typical ribs articulate with two adjacent vertebral bodies. In contrast, the head of the tenth rib features a **single articular facet**. This facet articulates exclusively with the body of the 10th thoracic vertebra (T10) to form its [[costovertebral joint]].
* **Anterior (Sternal) End:** The anterior end is continuous with the 10th costal cartilage. This cartilage unites with the 9th costal cartilage via **fibrous tissue**, which differentiates it from the 8th and 9th cartilages that connect via synovial joints.
* **Costal margin:** The costal cartilages of the 7th, 8th, 9th, and 10th ribs merge to form the sloping costal margin. The tip of the 10th costal cartilage marks the lowest palpable point of this margin.

> [!warning] Diagram Alert
> Posterior and anterior articulations of the tenth rib detailing the single facet on the head and fibrous connection at the costal margin

### Topographical Anatomy and Clinical Landmarks
The tenth rib serves as a critical bony landmark for identifying the location of several deeper viscera:
* **[[Pleura]]:** The inferior margin (costodiaphragmatic line of reflection) of the parietal pleura crosses the tenth rib in the midaxillary line. Posteriorly, it ends approximately 2 cm lateral to the tenth thoracic spine. 
* **[[Spleen]]:** The spleen is situated deep within the left hypochondrium and is directly related to the 9th, 10th, and 11th ribs. 

### Atypical Features Comparison Table

| Feature | Typical Ribs (3rd - 9th) | Tenth Rib (Atypical) |
| :--- | :--- | :--- |
| **Head Articulation** | Two articular facets (for its own vertebra and the vertebra above) | Single articular facet (for the T10 vertebra only) |
| **Costal Cartilage Joint** | Synovial joints (for 8th and 9th) connecting to the cartilage above | Fibrous tissue connection to the 9th cartilage |
| **Classification** | True (3-7) or False (8-9) | False (vertebrochondral) or sometimes floating |

### Mnemonics for Clinical Correlation
To easily remember the surface markings for the lower limits of the parietal pleura in relation to the ribs:
*Mnemonic: "Even Ribs Route: 2, 4, 6, 8, 10, 12"*.
* **Rib 8:** Midclavicular line.
* **Rib 10:** Midaxillary line.
* **Rib 12:** The back (posteriorly).

To remember the basic dimensions and rib relationships of the spleen:
*Mnemonic: "1, 3, 5, 7, 9, 11"*.
* 1 inch thick, 3 inches wide, 5 inches long, 7 ounces in weight, and it underlies the **9th to 11th ribs** (with the 10th rib being centrally related).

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

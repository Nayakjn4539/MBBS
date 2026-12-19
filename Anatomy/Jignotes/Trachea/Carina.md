---
status: pending
tags: []
subject: Anatomy
topic: Trachea
up: 489
---

# Carina

### Carina of the Trachea

The carina is a prominent, hook-shaped cartilaginous spur that projects backwards from the lower margin of the lowest tracheal ring. It acts as a critical anatomical divider, marking the point where the trachea bifurcates into the right and left primary bronchi.

#### Anatomical Location and Landmarks
*   **Vertebral Level:** The carina is situated at the level of the sternal angle (also known as the Angle of Louis). This corresponds anatomically to the level of the [[intervertebral disc]] between the T4 vertebra and T5 vertebra.
*   **Radiological Landmark:** On a standard posteroanterior (PA) chest radiograph, the tracheal bifurcation is a key landmark used to assess airway patency and midline positioning. 

> [!warning] Diagram Alert
> structural anatomy of the tracheal bifurcation showing the carina and the angles of the right and left primary bronchi

#### Bronchial Angles at the Carina
The carina divides the airway asymmetrically. This morphological difference is highly significant in clinical practice.

| Feature | Right principal bronchus | Left principal bronchus |
| :--- | :--- | :--- |
| **Angle of Bifurcation** | 25° (more vertical) | 45° (more horizontal) |
| **Morphology** | Wider and shorter | Narrower and longer |
| **Clinical Implication** | Path of least resistance for inhaled objects | Less prone to object impaction |

#### Clinical Significance 

*   **Foreign body aspiration:** Because the right principal bronchus is wider, shorter, and more vertically aligned (25° angle) with the trachea, inhaled foreign bodies (such as coins, pins, or food particles) predominantly descend into the right side. They frequently lodge in the posterior basal segments of the lower lobe of the [[right lung]].
*   **[[Bronchoscopy]]:** The carina serves as a major navigational landmark during bronchoscopy. It normally appears as a sharp, well-defined, midline ridge covered by [[respiratory mucosa]]. 
*   **Pathological Distortion:** The subcarinal space houses the [[tracheobronchial lymph nodes]]. Enlargement of these [[lymph nodes]]—most commonly due to metastasis from bronchogenic carcinoma or infections like tuberculosis—can exert pressure on the carina. This pressure causes the normally sharp carinal ridge to become widened, flattened, or distorted, which is a critical bronchoscopic sign of disease spread.

**Mnemonic to remember the bronchial angles:**
*   ***Right* is *Rapid* and *Rectilinear***: The right bronchus is wider and more vertical (only 25 degrees), making it a rapid, straight drop for foreign bodies.
*   ***Left* is *Lateral***: The left bronchus branches off more laterally (45 degrees).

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

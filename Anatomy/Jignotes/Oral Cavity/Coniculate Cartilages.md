---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1169
---
# Coniculate Cartilages

### Corniculate Cartilages

The corniculate cartilages are paired, small, conical nodules of cartilage located in the posterior part of the larynx. Although prompted under the oral cavity, they are functionally and anatomically structural components of the laryngeal framework.

#### Anatomical Location and Relations
*   **Position:** They are situated on top of the apices of the paired [[Arytenoid cartilage]].
*   **Surface Landmarks:** They lie enclosed within the mucous membrane of the Ary-epiglottic fold. 
*   **Laryngoscopic View:** When viewed from above during a laryngoscopy, they create distinct mucosal elevations known as the **corniculate tubercles**, which lie just posteromedial to the cuneiform tubercles.

> [!warning] Diagram Alert
> posterior view of the larynx showing the corniculate cartilages sitting on top of the arytenoid cartilages

#### Histological Features
*   **Cartilage Type:** Unlike the larger cartilages of the larynx (like the thyroid and cricoid) which are made of hyaline cartilage, the corniculate cartilages are composed of [[Elastic cartilage]].
*   **Properties:** The elastic fibers within the matrix provide pliability, extreme flexibility, and resilience, allowing the structure to regain its shape after deformation.
*   **Aging:** Because they are composed of elastic cartilage, the corniculate cartilages do not calcify or ossify with advancing age.

#### Embryological Development
*   **Origin:** The cartilaginous framework of the larynx, including the corniculate cartilages, is derived from the mesoderm of the fourth and sixth [[Pharyngeal arches]].

#### Summary of the Corniculate Cartilages

| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | Small, horn-like paired nodules |
| **Articulation** | Apices of the arytenoid cartilages |
| **Mucosal fold** | Ary-epiglottic folds |
| **Visible landmark** | Corniculate tubercle |
| **Tissue type** | Elastic cartilage |
| **Embryonic origin** | 4th and 6th pharyngeal arches |

> **Mnemonic for Elastic Cartilages in the Body:**
> To remember where elastic cartilage is found (including the corniculate cartilages), use the mnemonic **"3 Es and 2 Cs"**:
> *   **E**ar (Pinna and external acoustic meatus)
> *   **E**piglottis
> *   **E**ustachian tube (Auditory tube)
> *   **C**orniculate cartilages of the larynx
> *   **C**uneiform cartilages of the larynx.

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

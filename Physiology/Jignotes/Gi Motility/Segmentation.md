---
status: pending
tags: []
subject: Physiology
topic: Gi Motility
up: 672
---

# Segmentation

### Segmentation in Gastrointestinal Motility

Segmentation is a fundamental pattern of gastrointestinal motility that occurs primarily in the small intestine and large intestine. Unlike propulsive movements that drive food forward, segmentation is specialized for churning and mixing the intestinal contents.

#### Core Functions and Importance
*   **Primary Mixing Movement:** Segmentation is universally recognized as the major mixing movement of the GI tract.
*   **Facilitates Digestion:** By continuously dividing and churning the contents, it adequately mixes the chyme with intestinal juice and [[pancreatic juice]] containing vital digestive enzymes.
*   **Enhances Absorption:** The back-and-forth movement constantly brings fresh layers of chyme into direct contact with the mucosal absorptive surface of the intestinal epithelium.

> [!warning] Diagram Alert
> sequence of segmental contractions in the small intestine showing localized ring like constrictions separating and mixing chyme

#### Mechanism of Action
1.  **Localized Contractions:** Triggered by distention from chyme, closely spaced, localized contractions of the circular smooth muscle occur. 
2.  **Division of Chyme:** These contractions pinch the intestine into small, divided segments (resembling a chain of sausages).
3.  **Alternating Pattern:** As one set of contractions relaxes, a new set of contractions begins in the previously relaxed areas. 
4.  **Churning Effect:** This alternating pattern continuously chops, mixes, and rolls the chyme back and forth, blending it thoroughly with digestive secretions.

#### Segmentation vs. [[Peristalsis]]

| Feature | Segmentation | Peristalsis |
| :--- | :--- | :--- |
| **Primary Function** | Mixing and churning | Propulsion (moving contents forward) |
| **Direction of Flow** | Back and forth (bidirectional mixing) | Aboral direction (away from oral cavity) |
| **Primary Location** | Most prominent in the small intestine | Throughout the entire [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]] |
| **Overall Goal** | Digestion and absorption optimization | Transit and eventual excretion |

*Note: While segmentation is primarily for mixing, the slight variation in contraction frequency from the proximal to distal intestine does contribute to a very slow, net forward movement of contents.*

#### Clinical Assessment
*   **Radiographic Imaging:** Segmentation can be directly visualized clinically by administering a barium contrast medium. Under fluoroscopy or X-ray, the active division and segmentation of the small intestine can be clearly observed to evaluate normal intestinal motility. 

**Mnemonic to remember GI Motility types:**
*   **S**egmentation = **S**washing & **S**haking (Mixing)
*   **P**eristalsis = **P**ropulsion (Moving forward)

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

---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 613
---

# Superior Hypogastric Plexus

### Anatomical Location and Relations

The superior hypogastric plexus is a major autonomic nerve plexus situated in the abdominopelvic region. Although historically and clinically often referred to as the "presacral nerve," this is a misnomer; it is typically neither a single nerve nor strictly presacral in position, but rather an interconnected network of nerve fibers and scattered ganglion cells.

**Position and Extent**
*   It lies exactly in the midline, though it tends to extend slightly toward the left side.
*   It is located within the extraperitoneal connective tissue.
*   Inferiorly, it divides into the right and left hypogastric nerves, which descend to join the right and left inferior hypogastric plexus.

| Relation | Associated Structures |
| :--- | :--- |
| **Anterior** | Medial attachment of the sigmoid mesocolon, superior limit of the mesorectum (separated by a thin layer of loose connective tissue). |
| **Posterior** | Bifurcation of the [[abdominal aorta]], left common iliac vein, median sacral vessels, body of the fifth lumbar (L5) vertebra, and the sacral promontory. |
| **Lateral** | Lies situated between the two common iliac arteries. |

> [!warning] Diagram Alert
> anatomical location and relations of the superior hypogastric plexus relative to the aortic bifurcation and sacral promontory

### Formation and Composition

The breadth and morphology of the superior hypogastric plexus are highly variable; it can appear as a reticular network, a broad band-like structure, or distinct parallel nerve trunks. It is a mixed plexus containing sympathetic, parasympathetic, and visceral sensory fibers.

The plexus is formed by the convergence of fibers from three main sources:
1.  **Sympathetic Contributions:**
    *   **Aortic Plexus:** Descending fibers continuing directly from the lower abdominal aortic plexus.
    *   **Lumbar Splanchnic Nerves:** Direct branches arising from the third and fourth lumbar sympathetic ganglia. 
2.  **Parasympathetic Contributions:**
    *   **Pelvic Splanchnic Nerves:** Ascending fibers from the pelvic splanchnic nerves that travel upwards from the inferior hypogastric plexus via the hypogastric nerves.
3.  **Sensory Contributions:**
    *   **Visceral Afferent Fibers:** Visceral sensory fibers traversing the plexus to relay pain and reflex information from pelvic viscera back to the spinal cord.

> **Mnemonic:** 
> To remember the roots forming the Superior Hypogastric Plexus, think of **ALP**:
> **A**ortic plexus (descending)
> **L**umbar splanchnic nerves (3rd and 4th)
> **P**elvic splanchnic nerves (ascending)

### Branches and Distribution

The superior hypogastric plexus serves as a major distribution hub connecting the abdominal autonomic network with the pelvic autonomic network. Its main branches and distribution pathways include:

*   **Hypogastric Nerves:** The plexus bifurcates inferiorly to form the paired right and left hypogastric nerves. These nerves descend posterolateral to the proximal mesorectum, crossing over the linea terminalis to join the inferior hypogastric plexus.
*   **Hindgut Supply:** Parasympathetic fibers that ascend into the left part of the superior hypogastric plexus cross the sigmoid and left colic blood vessels to independently innervate the derivatives of the hindgut.
*   **Vascular and Visceral Plexuses:** It conveys crucial autonomic branches to several regional plexuses, including:
    *   Inferior mesenteric plexus.
    *   Ureteric nerve plexus.
    *   Ovarian / Testicular (gonadal) nerve plexuses.
    *   Common iliac nerve plexuses.
*   **Mesorectal Twigs:** Small branches turn abruptly forward into the proximal mesorectum, traveling alongside the superior anorectal artery.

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

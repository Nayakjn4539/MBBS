---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Muscles
up: 557
---

# Rectus Sheath

The rectus sheath is a strong, aponeurotic envelope covering the [[Rectus abdominis]] muscle on the anterior abdominal wall. It is formed by the interwoven aponeuroses of the three flat anterolateral abdominal muscles. At the midline, the aponeuroses of the right and left sides decussate to form a central fibrous band known as the [[linea alba]].

#### Characteristics of the Walls
*   **Anterior Wall:** It is a complete wall that covers the muscle from end to end. The anterior sheath is firmly adherent to the tendinous intersections of the rectus muscle.
*   **Posterior Wall:** It is an incomplete wall, being completely deficient above the costal margin and below the arcuate line.

> [!warning] Diagram Alert
> transverse section of the anterior abdominal wall showing the formation of the rectus sheath above and below the arcuate line

#### Formation of the Rectus Sheath
The composition of the rectus sheath varies at different vertical levels of the abdomen. 

| **Level of Abdomen** | **Anterior Wall Formation** | **Posterior Wall Formation** |
| :--- | :--- | :--- |
| **Above the costal margin** | Aponeurosis of the external oblique muscle. | *Deficient.* The rectus muscle rests directly on the underlying costal cartilages. |
| **Between the costal margin and the arcuate line (Upper 3/4)** | Both leaves of the external oblique aponeurosis and the anterior leaf of the internal oblique aponeurosis. | Posterior leaf of the internal oblique aponeurosis and both leaves of the transversus abdominis aponeurosis. |
| **Below the arcuate line (Lower 1/4)** | Fused aponeuroses of all three flat muscles (external oblique, internal oblique, and transversus abdominis). | *Deficient.* The rectus muscle rests directly on the [[fascia transversalis]] and extraperitoneal connective tissue. |

#### Contents of the Rectus Sheath
*   **Muscles:**
    *   **Rectus abdominis:** The chief and largest content of the sheath.
    *   **Pyramidalis (if present):** A small, triangular muscle lying in front of the lower part of the rectus abdominis.
*   **Arteries:**
    *   **Superior epigastric artery:** Enters the upper part of the sheath.
    *   **Inferior epigastric artery:** Enters the lower part of the sheath to supply the muscles, including the pyramidalis.
*   **Veins:** Superior and inferior epigastric veins (accompanying the respective arteries).
*   **Nerves:** The terminal portions of the lower intercostal nerves (T7-T11) and the subcostal nerve (T12).

> **Mnemonic for Contents of the Rectus Sheath:**
> **M**y **R**ectus **P**erforms **S**uperbly **I**n **N**ature!
> *   **M**uscles: **R**ectus abdominis, **P**yramidalis
> *   **Vessels**: **S**uperior epigastric, **I**nferior epigastric
> *   **N**erves: Lower intercostal & subcostal nerves

#### Clinical Anatomy
*   **Paramedian Incisions:** Surgical incisions are frequently made through the rectus sheath. A paramedian incision is highly preferred because it is sounder than a median incision. During this procedure, the rectus muscle is retracted *laterally* to protect the thoracic nerves, which enter the muscle from its lateral side.
*   **Divarication of Recti:** In multiparous females with weak anterolateral abdominal muscles, the rectus muscles may separate at the midline. This allows loops of the intestine to protrude outward (herniate) during coughing or straining, though they generally return back upon relaxation.
*   **Epigastric Hernia:** This type of hernia occurs through the upper, wider part of the linea alba, projecting between the medial borders of the rectus sheaths.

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

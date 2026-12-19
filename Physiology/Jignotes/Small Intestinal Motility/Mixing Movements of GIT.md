---
status: pending
tags: []
subject: Physiology
topic: Small Intestinal Motility
up: 686
---

# Mixing Movements of GIT

### Mixing Movements of the Small Intestine

In the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], motility patterns are finely tuned to achieve proper digestion and nutrient assimilation. During the postprandial (fed) state, the predominant motor pattern in the small intestine shifts from propulsion to mixing. The primary mixing movement of the small intestine is known as **[[segmentation]]**. 

#### Mechanism of Segmentation
Segmentation is a stereotypical pattern of rhythmic contractions designed to thoroughly mix the luminal contents, known as chyme, with digestive secretions. 

*   **Contraction Pattern:** A segment of the bowel contracts at both ends. Subsequently, a second contraction occurs in the center of that segment.
*   **Direction of Flow:** This contraction pattern forces the chyme both backward and forward. Unlike [[peristalsis]], which is strictly propulsive, **retrograde movement** of the chyme occurs routinely during segmentation.
*   **Duration:** This mixing pattern persists for as long as nutrients remain in the intestinal lumen to be absorbed. 

> [!warning] Diagram Alert
> illustration showing a segment of the bowel contracting at its ends, followed by a secondary contraction in the center, demonstrating the to-and-fro mixing movement of chyme

#### Functions of Mixing Movements
1.  **Chemical Digestion:** Thoroughly mixes chyme with [[pancreatic juice]], [[bile]], and intestinal secretions.
2.  **Slowing Transit Time:** Retards the aboral movement of the meal. The transit time is significantly longer in the fed state than in the fasted state.
3.  **Nutrient Absorption:** Moves the chyme to and fro, greatly increasing its exposure to the mucosal surface of the small intestine to maximize absorption.

#### Regulation and Electrophysiology
The mixing movements are tightly regulated by intrinsic electrical properties, neural networks, and hormonal mediators.

*   **Basic Electrical Rhythm (BER):** The timing of segmentation contractions is established by the underlying Basic Electrical Rhythm or **[[slow waves]]** of the intestinal smooth muscle.
*   **Ionic Basis:** Contractions are initiated by focal increases in calcium influx ($Ca^{2+}$) into the smooth muscle cells, with waves of increased $Ca^{2+}$ concentration spreading from each focus.
*   **Neural Control:** While the BER sets the pace, the actual contractions require background excitation from the [[Enteric Nervous System]] (ENS), specifically the **myenteric nerve plexus**. Segmentation can occur independently of central nervous system input, though the CNS can modulate it.
*   **Pharmacological Inhibition:** Because segmentation relies heavily on excitatory activity from the ENS, drugs that block cholinergic transmission, such as **[[atropine]]**, cause these contractions to become exceedingly weak or ineffective.
*   **Hormonal Control:** Gastrointestinal hormones play a modulatory role. [[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK) actively contributes to this fed pattern of motility.

#### Other Forms of Retarding Contractions
In addition to rhythmic segmentation, the small intestine utilizes **tonic contractions**.
*   **Characteristics:** These are relatively prolonged smooth muscle contractions.
*   **Function:** They effectively isolate one segment of the intestine from another, further slowing transit to permit extended time for digestion and absorption.

#### Comparison: Segmentation vs. Peristalsis
To understand intestinal motility, it is crucial to differentiate the two major motility patterns.

| Feature | Segmentation | Peristalsis |
| :--- | :--- | :--- |
| **Primary Goal** | Mixing and retarding the meal | Propulsion and clearance |
| **Direction of Flow** | To and fro (includes retrograde movement) | Aboral (forward, away from the mouth) |
| **Active Phase** | Postprandial (fed) state | Fasting state (as part of the [[Migrating Motor Complex]]) |
| **Effect on Transit Time** | Slows transit down | Speeds transit up |

*Mnemonic to remember the roles of intestinal motility:*
**M**y **P**eel **S**oup
*   **M**ixing = **S**egmentation
*   **P**ropulsion = **P**eristalsis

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

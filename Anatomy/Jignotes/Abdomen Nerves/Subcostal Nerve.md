---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 603
---

# Subcostal Nerve

### Subcostal Nerve (T12)

**Root Value:** The subcostal nerve is formed by the ventral ramus of the twelfth thoracic spinal nerve (T12). It is notably larger than the other lower intercostal nerves.

#### Course and Relations
The subcostal nerve follows a distinct anatomical pathway through the posterior and anterolateral abdominal walls:
*   **Origin & Initial Course:** It originates in the thorax and accompanies the subcostal vessels along the inferior border of the 12th rib.
*   **Posterior Abdominal Wall:** It passes posterior to the lateral arcuate ligament and the [[kidney]]. 
*   **Muscular Relations:** It lies directly anterior to the superior part of the [[quadratus lumborum]] muscle.
*   **Anterolateral Abdominal Wall:** The nerve then perforates the aponeurosis of the transversus abdominis muscle. It continues to run forward in the neurovascular plane between the transversus abdominis and the internal abdominal oblique muscles.
*   **Connections:** Along its course, it gives a communicating branch (the dorsolumbar nerve) to the ventral ramus of the first lumbar spinal nerve and connects with the iliohypogastric nerve of the [[lumbar plexus]].

> [!warning] Diagram Alert
> Course and relations of the subcostal nerve along the posterior and anterolateral abdominal wall, highlighting its emergence below the 12th rib and its path between the abdominal muscles

#### Branches and Distribution
The subcostal nerve distributes in a manner similar to the lower intercostal nerves, providing both motor and sensory innervation.

| Branch Type | Anatomical Distribution |
| :--- | :--- |
| **Muscular Branches** | Supplies the muscles of the anterolateral abdominal wall, including the intercostal muscles, transversus abdominis, internal oblique, and external oblique. It also specifically sends a nerve branch to the pyramidalis muscle, if present. |
| **Lateral Cutaneous Branch** | Pierces the internal and external abdominal oblique muscles (supplying the lowest slip of the external oblique). It descends over the iliac crest—about 5 cm posterior to the anterior superior iliac spine—to supply the skin covering the upper anterior part of the gluteal region. Some nerve fibers may reach as far down as the greater trochanter of the femur. |
| **Anterior Cutaneous Branch** | Supplies the skin of the distal abdomen and inguinal region, overlapping with the L1 dermatome in this area. |
| **Sensory (Visceral/Parietal)** | Provides sensory fibers to the costal parts of the diaphragm and the parietal peritoneum. |

*Note: The subcostal nerve also gives off a collateral branch early in its course, similarly to standard intercostal nerves.*

#### Mnemonic for the Course of the Subcostal Nerve
To remember the sequence of anatomical structures related to the subcostal nerve from medial to lateral/anterior:
**"12 L**ittle **K**angaroos **Q**uickly **T**ake **I**ce**"**
*   **12** = **12th** rib (runs along its inferior border)
*   **L** = **L**ateral arcuate ligament (passes posterior to it)
*   **K** = **K**idney (passes posterior to it)
*   **Q** = **Q**uadratus lumborum (passes anterior to it)
*   **T** = **T**ransversus abdominis (pierces its aponeurosis)
*   **I** = **I**nternal oblique (runs between transversus and internal oblique)

#### Clinical Anatomy
*   **Transversalis Fascia Plane (TFP) Block:** Anaesthetizing the subcostal nerve, along with the iliohypogastric nerve, via a TFP block can significantly improve analgesic coverage for proximal surgical incisions utilized in hip surgery.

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

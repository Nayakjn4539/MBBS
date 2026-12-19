---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 921
---

# Plantar Interossei

The **plantar interossei** are a group of three small, unipennate muscles located in the fourth (deepest) layer of the sole of the foot. They are primarily responsible for the adduction of the lateral three toes towards the axis of the foot. 

> [!warning] Diagram Alert
> Plantar view of the foot showing the origin and insertion of the three unipennate plantar interossei muscles relative to the second digit axis

#### Morphological Features
*   **Quantity:** There are exactly three plantar interossei muscles in each foot. 
*   **Shape:** They are **unipennate** muscles (unlike the dorsal interossei, which are bipennate).
*   **Axis of the Foot:** In the foot, the longitudinal axis of movement (abduction and adduction) passes through the **second digit** (second toe). 
*   **Distribution:** Because the big toe (1st digit) has its own dedicated adductor muscle (*adductor hallucis*) and the second toe acts as the central axis, the plantar interossei are only required for the **3rd, 4th, and 5th toes**.

#### Origin, Insertion, Innervation, and Action

| Feature | Anatomical Details |
| :--- | :--- |
| **Origin** | Arise from the bases and the **medial sides** of the shafts of the **3rd, 4th, and 5th metatarsal bones**. |
| **Insertion** | Attach to the medial sides of the bases of the proximal phalanges of the same toes (3rd, 4th, and 5th).<br>They also insert into the [[dorsal digital expansion]] (extensor expansion) of these respective toes. |
| **Nerve Supply** | Supplied by the **[[lateral plantar nerve]]** (Root value: **S2, S3**).<br>• *1st and 2nd plantar interossei:* Supplied by the **deep branch**.<br>• *3rd plantar interosseous:* Supplied by the **superficial branch**. |
| **Action** | **Adduct** the 3rd, 4th, and 5th toes towards the 2nd toe.<br>Assist the lumbricals in **flexing** the metatarsophalangeal joints and **extending** the interphalangeal joints. |

#### Functional and Clinical Significance
*   **Synergy in Locomotion:** Along with the dorsal interossei, they help to control the toes during the push-off (stance) phase of walking and running, keeping the toes firmly pressed against the ground.
*   **Maintenance of Arches:** As part of the deepest muscular layer of the sole, they act as active intersegmental ties that help support and maintain the anterior transverse arch of the foot.
*   **Nerve Injury:** A lesion to the lateral plantar nerve (such as in Tarsal Tunnel Syndrome) leads to paralysis of the plantar interossei. Clinically, this manifests as an inability to adduct the lateral toes and contributes to the "clawing" deformity of the toes due to the loss of flexion at the metatarsophalangeal joints and extension at the interphalangeal joints.

#### Easy to Remember Mnemonic
To remember the actions of the interossei muscles of the foot (which is identical to the hand):
*   **PAD** and **DAB**
    *   **P**lantar interossei **AD**duct the toes.
    *   **D**orsal interossei **AB**duct the toes.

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

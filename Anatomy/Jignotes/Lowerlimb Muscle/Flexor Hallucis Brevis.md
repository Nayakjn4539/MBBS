---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 918
---

# Flexor Hallucis Brevis

The **flexor hallucis brevis** is a short, intrinsic muscle of the lower limb, located in the third layer of the Sole of foot. It is a key muscle for the movement of the great toe and contains specialized sesamoid bones within its tendons. 

> [!warning] Diagram Alert
> muscle attachments and anatomy of the third layer of the sole of the foot

#### Attachments, Nerve Supply, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the plantar surface of the Cuboid bone and the lateral cuneiform bone. Its medial limb is a direct continuation of the tendon of the tibialis posterior into the foot. |
| **Insertion** | The muscle belly divides into medial and lateral parts, each giving rise to a tendon: <br><br>• **Medial tendon:** Blends with the abductor hallucis and inserts into the medial side of the base of the proximal phalanx of the great toe. <br>• **Lateral tendon:** Blends with the two heads of the adductor hallucis and inserts into the lateral side of the base of the proximal phalanx of the great toe. |
| **Nerve Supply** | Medial plantar nerve (spinal segments S2, S3). |
| **Action** | Flexes the proximal phalanx of the great toe at the Metatarsophalangeal joint. |

#### Key Anatomical Features

*   **Sesamoid Bones:** A unique feature of the flexor hallucis brevis is the presence of two sesamoid bones (a medial and a lateral sesamoid) embedded within its two tendons at their insertion points. These bones help absorb pressure, protect the joint, and provide a mechanical advantage during the push-off phase of walking.
*   **Layer of the Sole:** It belongs to the **third layer** of the plantar muscles, grouped together with the adductor hallucis and the flexor digiti minimi brevis.
*   **Relations:** The long, thick tendon of the flexor hallucis longus courses centrally between the medial and lateral tendons (and their respective sesamoid bones) of the flexor hallucis brevis to reach its insertion on the distal phalanx of the great toe. 

#### Mnemonic for Medial Plantar Nerve Supply
To remember the four intrinsic muscles supplied by the medial plantar nerve in the sole of the foot, use the mnemonic **LAFF**:
*   **L** - 1st **L**umbrical
*   **A** - **A**bductor hallucis
*   **F** - **F**lexor digitorum brevis
*   **F** - **F**lexor hallucis brevis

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

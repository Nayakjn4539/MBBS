---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 875
---

# Lateral Plantar Nerve

### Origin and Root Value
The lateral plantar nerve is the smaller of the two terminal branches of the [[tibial nerve]]. 
*   **Root Value:** Ventral primary rami of **S2 and S3** segments of the spinal cord.

### Course and Relations
*   **Beginning:** It begins deep to the [[flexor retinaculum]] at the medial side of the ankle joint.
*   **In the Sole:** It runs obliquely forwards and laterally across the sole of the foot, heading towards the base of the fifth metatarsal bone. 
*   **Muscular Relations:** It passes between the **first and second layers** of the muscles of the sole (deep to the abductor hallucis and flexor digitorum brevis, and superficial to the flexor accessorius).
*   **Vascular Relations:** It runs on the *medial* side of the lateral plantar artery.
*   **Termination:** At the base of the fifth metatarsal bone, it ends by dividing into two terminal branches: a **superficial branch** and a **deep branch**.

> [!warning] Diagram Alert
> Course and distribution of the lateral plantar nerve in the sole of the foot

### Branches and Distribution
The lateral plantar nerve is primarily a motor nerve to the intrinsic muscles of the foot, supplying 14 muscles in total, along with cutaneous and articular branches. 

| Nerve Segment | Motor Supply (Muscles) | Sensory/Cutaneous Supply | Articular Supply |
| :--- | :--- | :--- | :--- |
| **Main Trunk** | • Abductor digiti minimi (1st layer)<br>• Flexor accessorius / Quadratus plantae (2nd layer) | Small branches pierce the plantar aponeurosis to supply the skin of the lateral part of the sole. | Tarsometatarsal joints |
| **Superficial Branch** | • Flexor digiti minimi brevis (3rd layer)<br>• Two interossei in the 4th intermetatarsal space (4th dorsal and 3rd plantar interossei) | Splits into two common plantar digital nerves to supply the skin of the **lateral 1½ toes** (including nail beds and dorsal aspects of distal phalanges). | Metatarsophalangeal and interphalangeal joints of the lateral toes |
| **Deep Branch** | • 2nd, 3rd, and 4th lumbricals<br>• Adductor hallucis<br>• All remaining interossei (1st, 2nd, 3rd dorsal and 1st, 2nd plantar) | None | Intertarsal and tarsometatarsal joints |

*Note: The deep branch dives deeply to lie in the concavity of the plantar arch, passing deep to the flexor tendons and the adductor hallucis.*

### Homology
The lateral plantar nerve of the foot corresponds anatomically and functionally to the [[ulnar nerve]] in the hand. Both nerves supply the hypothenar equivalent muscles, all the interossei, the medial lumbricals, the adductor of the first digit, and the skin of the lateral/medial 1½ digits.

### Clinical Anatomy
*   **Nerve Lesion / Entrapment:** A lesion to the lateral plantar nerve results in the loss of motor function for the majority of the intrinsic muscles of the foot (sparing only the four muscles supplied by the medial plantar nerve: abductor hallucis, flexor digitorum brevis, flexor hallucis brevis, and first lumbrical).
*   **Clawing of the Toes:** Because the lateral plantar nerve supplies the interossei and the lateral three lumbricals, its paralysis disrupts the normal balance of the digits. This leads to hyperextension at the metatarsophalangeal joints and flexion at the interphalangeal joints, presenting as "claw toes" (especially affecting the lateral four digits).
*   **Sensory Deficit:** Injury results in numbness and loss of sensation over the lateral aspect of the sole and the plantar surface of the lateral 1½ toes.

### Mnemonics
To remember the muscle distribution between the Lateral and Medial plantar nerves:
*   The **L**ateral plantar nerve supplies the **L**ion's share of the muscles (14 intrinsic muscles).
*   The **M**edial plantar nerve supplies the **M**inimal share (Only 4 muscles: **LAFF** -> **L**umbrical 1, **A**bductor hallucis, **F**lexor digitorum brevis, **F**lexor hallucis brevis).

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

---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 916
---

# Abductor Digiti Minimi 1

### Abductor Digiti Minimi (Foot)

The **abductor digiti minimi** is an intrinsic muscle located in the most superficial plane of the plantar aspect of the foot. It lies superficially along the lateral border of the sole and is essential for the movement and stability of the 5th digit.

#### Anatomical Attachments and Function

| Feature | Description |
| :--- | :--- |
| **Origin** | Medial and lateral tubercles (processes) of the [[calcaneus]] (calcaneal tuberosity), the plantar aponeurosis, and adjacent intermuscular septa. |
| **Insertion** | Lateral side of the base of the proximal phalanx of the little toe (5th digit). |
| **Nerve Supply** | Main trunk of the [[lateral plantar nerve]] (Root value: S2, S3). |
| **Action** | Abducts the little toe away from the 4th digit; assists in flexing the little toe at the metatarsophalangeal joint. |

> [!warning] Diagram Alert
> Plantar view of the foot showing the first layer of sole muscles including the abductor digiti minimi on the lateral margin

#### Topographical Relations
*   **Layer:** It is one of the three muscles comprising the **first layer of the sole**. It is situated laterally, while the abductor hallucis lies medially, and the flexor digitorum brevis sits in the center.
*   **Position:** It forms the fleshy lateral margin of the sole of the foot. 
*   **Superficial Relations:** It is covered superficially by the lateral band of the plantar aponeurosis and the skin.

#### Clinical Anatomy
*   **Nerve Lesions:** Damage or entrapment of the lateral plantar nerve will cause paralysis or weakness of the abductor digiti minimi, resulting in the inability to abduct the 5th toe. This often presents alongside motor loss of the other intrinsic muscles supplied by this nerve (such as the lateral three lumbricals and the interossei).
*   **Clinical Testing:** The integrity of the muscle is tested by instructing the patient to actively fan out their toes (abduct the little toe) against resistance. The physician can palpate the contracting muscle belly along the lateral border of the foot.

#### Mnemonic
To easily remember the three muscles of the **First Layer of the Sole** from medial to lateral:
**A**ll **F**eet **A**che
*   **A**bductor hallucis
*   **F**lexor digitorum brevis
*   **A**bductor digiti minimi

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

---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 762
---

# Weight Distribution on feet

### Weight Transmission Pathway

The total body weight is divided equally between the two lower limbs and descends to reach each [[ankle joint]]. The distribution mechanics can be clearly understood by taking the physiological example of a person weighing 60 kg.

- **Total Body Weight:** 60 kg.
- **Weight per Lower Limb:** 30 kg descends to each ankle joint.

### The Ankle Split

At the ankle joint, the 30 kg weight is divided into two perfectly equal parts of 15 kg each:

1. **Posterior Distribution:** 15 kg is directed backward to the ground via the calcanean tuberosity. When the foot is placed on the ground, it rests significantly on the posterior part of the inferior surface of the calcaneus.
2. **Anterior Distribution:** 15 kg is directed forward to the forepart of the foot, resting securely on the heads of the metatarsals.

### Forefoot Weight Distribution

The 15 kg of weight reaching the forepart of the foot is divided at the metatarsophalangeal joints into exactly six equal parts of 2.5 kg each:

- **Great Toe (Hallux):** Two parts (5 kg total) pass to the big toe. Because the head of the first metatarsal articulates with two sesamoid bones, each individual bone transmits 2.5 kg to the ground. Consequently, the great toe transfers double the weight compared to any of the lesser toes.
- **Lesser Toes (2nd to 5th):** The remaining four parts (10 kg total) are distributed evenly such that one part (2.5 kg) passes to each of the second, third, fourth, and fifth toes.

> [!warning] Diagram Alert
> flowchart showing the division of a 60 kg body weight down through the ankle into the heel and forefoot and further down to the individual toes

### Role of the Foot Arches in Weight Bearing

The architectural arches of the foot are essential for transmitting, absorbing, and balancing the load during standing and locomotion:

- **Even Distribution:** The arches distribute the body weight evenly to the major weight-bearing areas of the sole, which are primarily the heel and the toes. Among the toes, the weight is borne mainly on the first and fifth toes.
- **Lateral Border:** The lateral border of the foot bears a portion of the weight as it rests on the ground, but this compressive load is actively reduced by the presence of the lateral longitudinal arch.
- **Medial Border:** The medial longitudinal arch remains elevated from the ground and does not normally bear direct weight from the ground during a static stance.

### Summary of Weight Distribution (60 kg Example)

| Anatomical Structure                   | Weight Borne (kg)          | Percentage of Total Body Weight |
| :------------------------------------- | :------------------------- | :------------------------------ |
| **Each Ankle Joint**                   | 30 kg                      | 50%                             |
| **Calcanean Tuberosity (Heel)**        | 15 kg                      | 25%                             |
| **Forefoot (Total)**                   | 15 kg                      | 25%                             |
| **Great Toe** _(via 2 sesamoid bones)_ | 5.0 kg _(2.5 kg per bone)_ | ~8.3%                           |
| **2nd Toe**                            | 2.5 kg                     | ~4.1%                           |
| **3rd Toe**                            | 2.5 kg                     | ~4.1%                           |
| **4th Toe**                            | 2.5 kg                     | ~4.1%                           |
| **5th Toe**                            | 2.5 kg                     | ~4.1%                           |

_Mnemonic for Foot Weight Distribution:_
**"Half to the Heel, Half to the Heads, and the Big Toe takes Double the Treads!"**

- _Half to the Heel:_ 50% of the foot's weight goes posteriorly to the calcaneus.
- _Half to the Heads:_ 50% goes anteriorly to the metatarsal heads.
- _Big Toe takes Double:_ The 1st toe bears twice the load (2 parts) of any single lesser toe (1 part).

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

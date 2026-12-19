---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 373
---

# Deltoid

### Deltoid Muscle

The deltoid muscle is a large, thick, and triangular or delta-like muscle that forms the rounded contour of the human shoulder. The acromial part of this muscle is a prime example of a multipennate muscle. 

#### Origin, Insertion, and Innervation

| Feature | Description |
| :--- | :--- |
| **Origin** | • Anterior border and adjoining surface of the lateral one-third of the [[clavicle]]. <br> • Lateral border of the acromion process (where four septa of origin are attached). <br> • Lower lip of the crest of the spine of the [[scapula]]. |
| **Insertion** | • Deltoid tuberosity on the lateral surface of the shaft of the [[humerus]]. The multipennate acromial fibers converge onto three septa of insertion. |
| **Nerve Supply** | • [[Axillary nerve]] (C5, C6). |
| **Blood Supply** | • Anterior circumflex humeral artery and posterior circumflex humeral artery. |

> [!warning] Diagram Alert
> detailed origin and insertion of the deltoid muscle on the scapula, clavicle, and humerus

#### Actions
The deltoid muscle is divided into three functionally distinct groups of fibers:
*   **Anterior fibers:** Flex and medially rotate the arm at the [[shoulder joint]].
*   **Middle (acromial) fibers:** Act as a powerful abductor of the arm from 15° to 90°. 
*   **Posterior fibers:** Extend and laterally rotate the arm.

> **Mnemonic for Actions:** 
> **A**nterior = **A**nticipate (Reach forward / Flex)
> **M**iddle = **M**ove away (Abduct)
> **P**osterior = **P**ull back (Extend)

#### Structures Under Cover of the Deltoid
The deltoid forms a protective canopy over numerous vital structures in the shoulder region.
*   **Bones:** Upper end of the humerus and the coracoid process of the scapula.
*   **Joints and Ligaments:** Shoulder joint and the coracoacromial ligament.
*   **Bursae:** Subacromial bursa (also known as the subdeltoid bursa), which facilitates smooth gliding of the muscle over the [[rotator cuff]].
*   **Muscles:** 
    *   Insertions of the musculotendinous cuff/rotator cuff muscles. *(Mnemonic: **SITS** - [[Supraspinatus]], [[Infraspinatus]], [[Teres minor]], [[Subscapularis]])*.
    *   Origins of the short head and long head of the [[biceps brachii]], [[coracobrachialis]], and the lateral and long heads of the [[triceps brachii]].
    *   Insertions of the [[pectoralis minor]] and [[teres major]].
*   **Nerves and Vessels:** Axillary nerve, anterior circumflex humeral vessels, and posterior circumflex humeral vessels.

#### Clinical Anatomy

**Intramuscular Injections**
*   Intramuscular injections are commonly administered into the deltoid muscle. 
*   They must be given strictly in the middle of the muscle belly. If the injection is given too high or in the upper part of the deltoid, the axillary nerve (which winds around the surgical neck of humerus) may be severely damaged.

**Clinical Testing**
*   To test the integrity of the deltoid muscle and the axillary nerve, the patient is asked to abduct the arm against resistance applied by the examiner's hand. The contracting muscle mass can be visibly seen and easily palpated.

**Axillary Nerve Injury**
*   The axillary nerve is highly vulnerable to injury during shoulder dislocations or fractures of the surgical neck of humerus.
*   **Motor Deficit:** Damage to this nerve results in paralysis of the deltoid muscle, leading to a severe inability to abduct the shoulder joint beyond the initial 15 degrees. 
*   **Sensory Deficit:** Sensory loss occurs over the lower half of the deltoid muscle; this localized area of anesthesia is clinically referred to as the "regimental-badge area" and is caused by damage to the upper lateral cutaneous nerve of the arm (a direct continuation of the axillary nerve).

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

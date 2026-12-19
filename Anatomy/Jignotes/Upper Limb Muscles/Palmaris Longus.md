---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 389
---

# Palmaris Longus

The palmaris longus is a slender, superficial muscle located in the anterior compartment of the forearm. It is widely known for being a vestigial muscle in humans and is completely absent in about 15% of the general population.

> [!warning] Diagram Alert
> anterior view of the superficial flexor muscles of the forearm highlighting the palmaris longus and its continuation into the palmar aponeurosis

#### 1. Origin, Course, and Insertion

- **Origin:** It arises from the medial epicondyle of the [[humerus]] via the common flexor origin.
- **Course:** The muscle belly is short and gives way to a long, slender [[tendon]] that descends vertically down the middle of the forearm. It courses flanked by the [[flexor carpi radialis]] laterally and the [[flexor carpi ulnaris]] medially, travelling superficially over the [[flexor digitorum superficialis]].
- **Wrist Relation:** Distinctively, the tendon of the palmaris longus passes _superficial_ to the [[flexor retinaculum]].
- **Insertion:** The tendon fans out as it crosses the wrist joint and seamlessly continues into the palm as the [[palmar aponeurosis]].

#### 2. Nerve and Blood Supply

| Structure           | Description                                                                                                                                                               |
| :------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Nerve Supply**    | [[Median nerve]] receiving fibers from the seventh and eighth cervical ventral rami (C7, C8).                                                                             |
| **Arterial Supply** | Primarily supplied by a small branch from the anterior ulnar recurrent artery. A secondary contribution is sometimes made by the median artery if well developed. |

#### 3. Actions

Despite its long tendon, it is not a primary mover of the limb. Its functions include:

- **Wrist Flexion:** Acts as a weak flexor of the wrist joint.
- **Fascial Anchoring:** Through its distal insertion, it tenses the palmar aponeurosis. This action anchors the [[skin]] and [[deep fascia]] of the hand, offering protection to underlying nerves and [[blood vessels]] against horizontal shearing forces.

#### 4. Important Anatomical Relations

- In the distal forearm and at the wrist, the median nerve is highly superficial. It lies partly under the cover of the palmaris longus tendon and partly between it and the tendon of the flexor carpi radialis.
- Because of this intimate relation, the palmaris longus tendon serves as a critical surgical and anatomical landmark for locating the median nerve.

#### 5. Clinical Anatomy and Muscle Testing

- **Clinical Testing:** To evaluate the functional integrity and presence of the palmaris longus, request the patient to tightly oppose the thumb to the middle finger tip, whilst simultaneously flexing the wrist joint against resistance. If present, the taut tendon will prominently stand out in the midline of the flexor wrist crease.
- **Anatomical Variation:** Due to its vestigial nature, it is agenetic (absent) in approximately 15% of individuals. Its absence causes no functional deficit.
- **Surgical Significance:** Due to its dispensable function and sufficient length, the tendon of the palmaris longus is a highly preferred donor tissue for tendon grafting and reconstructive surgeries.

#### 6. Mnemonic for the Superficial Anterior Forearm Muscles

To remember the sequence of the superficial flexor group from lateral (radial) to medial (ulnar):

_“**P**retti **F**ound **P**amela for **F**ight”_

1.  **P**retti: [[Pronator teres]]
2.  **F**ound: Flexor carpi radialis
3.  **P**amela: Palmaris longus
4.  **F**or: Flexor carpi ulnaris
    \*(Note: The flexor digitorum superficialis lies just deep to these four, completing the superficial group)\*.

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

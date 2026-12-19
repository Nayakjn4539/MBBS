---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1092
---
# Sternocleidomastoid

### Sternocleidomastoid (SCM) Muscle

The **Sternocleidomastoid (SCM)** is a prominent, thick, and narrow central muscle that obliquely crosses the side of the neck. It serves as the primary muscular landmark of the neck, diagonally dividing it into the anterior and posterior triangles.

#### Origin, Insertion, Nerve Supply, and Action

| Feature          | Description                                                                                                                                                                                                                                                                                                           |
| :--------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Origin**       | Arises via two heads: <br>• _Sternal head:_ Rounded and tendinous, arises from the upper part of the anterior surface of the manubrium sterni.<br>• _Clavicular head:_ Broader, varying in width, containing muscular and fibrous elements; arises from the superior surface of the medial one-third of the clavicle. |
| **Insertion**    | Inserts via a strong tendon into the lateral surface of the mastoid process (from its apex to the superior border) and via a thin aponeurosis into the lateral half of the superior nuchal line of the occipital bone.                                                                                            |
| **Nerve Supply** | Primarily supplied by the spinal root of the [[accessory nerve]] (CN XI). It also receives branches from the ventral rami of cervical nerves C2 and C3, which provide proprioceptive and some motor fibers.                                                                                                           |
| **Action**       | • _Unilateral contraction:_ Tilts the head towards the ipsilateral (same) shoulder while simultaneously rotating the head so that the face turns to the contralateral (opposite) side. <br>• _Bilateral contraction:_ Flexes the neck (draws the head forward).                                                       |

#### Arterial Supply

The SCM is highly vascular and receives its arterial supply from multiple sources:

- Two branches from the **occipital artery**.
- One branch from the **superior thyroid artery**.
- One branch from the **suprascapular artery**.

#### Anatomical Relations & Key Landmarks

- **Superficial Relations:** The SCM is invested by the superficial lamina of the deep cervical fascia. It is crossed obliquely on its superficial surface by the **external jugular vein**, the **great auricular nerve**, the **transverse cutaneous nerve of the neck**, and the lesser occipital nerve.
- **Deep Relations:** The muscle covers a multitude of vital structures. Most notably, it acts as a protective shield for the [[carotid sheath]] and its contents (common carotid artery, internal jugular vein, and vagus nerve). Deep to it also lie the scalenus anterior, levator scapulae, splenius capitis, and the infrahyoid muscles (sternohyoid, sternothyroid, omohyoid).
- **Lesser Supraclavicular Fossa:** Near their origins, the sternal and clavicular heads are separated by a triangular surface depression known as the lesser supraclavicular fossa. This fossa is highly significant clinically as it overlies the internal jugular vein, serving as an access point for central venous cannulation.
- **Neck Triangles:** The anterior border of the SCM forms the posterior boundary of the anterior triangle. The posterior border of the SCM forms the anterior boundary of the posterior triangle.

> [!warning] Diagram Alert
> lateral view of the neck showing sternocleidomastoid muscle dividing the anterior and posterior triangles

#### Clinical Anatomy

**1. [[Torticollis]] (Wry Neck)**
This is a clinical deformity where the head is laterally bent to one side while the chin points to the opposite side. It is caused by the spasm, contracture, or shortening of the muscle fibers supplied by the spinal accessory nerve (SCM and trapezius).

- _Congenital Torticollis:_ Often due to a birth injury during a difficult delivery, resulting in intravascular clotting of veins within the muscle and subsequent fibrous shortening of the muscle fibers.
- _Rheumatic Torticollis:_ Brought on by exposure to cold drafts.
- _Reflex Torticollis:_ Caused by irritated or inflamed cervical lymph nodes that irritate the spinal accessory nerve.

**2. Clinical Testing of the SCM**
To test the integrity of the SCM and the spinal accessory nerve, the physician asks the patient to turn their face to the opposite side against resistance provided by the examiner's hand. The muscle belly will visibly and palpably stand out as a prominent ridge extending from the sternoclavicular region to the mastoid process.

#### Mnemonic for SCM Actions

To easily remember the actions of the Sternocleidomastoid, just remember the letters **SCM**:

- **S**ame side lateral flexion (tilts ear to the ipsilateral shoulder)
- **C**ontralateral rotation (turns the face to the opposite side)
- **M**oves the head forward (bilateral contraction causes neck flexion)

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

---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 897
---

# Biceps Femoris

### Biceps Femoris Muscle

The **Biceps Femoris** is a prominent, two-headed muscle located in the posterior compartment of the thigh. As a major component of the hamstring muscle group, it plays a critical role in the biomechanics of the lower limb, specifically governing movements at both the hip and knee joints. It occupies a distinct posterolateral position in the thigh.

> [!warning] Diagram Alert
> anatomical location and two heads of the biceps femoris muscle in the posterior thigh

#### Origin
The muscle is named for its two distinct heads of origin, which arise from completely different bony landmarks and merge to form a single muscle belly:
1.  **Long Head:** Arises from the inferomedial part of the upper area of the ischial tuberosity. It shares a common tendinous origin with the semitendinosus muscle and also receives some superficial fibers from the lower part of the sacrotuberous ligament.
2.  **Short Head:** Arises from the lateral lip of the linea aspera (situated between the vastus lateralis and adductor magnus muscles), the upper two-thirds of the lateral supracondylar line, and the lateral intermuscular septum.

#### Insertion
The muscle fibers of both heads converge to form a robust, palpable tendon in the lower posterior thigh. 
*   The primary insertion is on the head of the [[fibula]], specifically in front of its styloid process.
*   Just before its attachment, the tendon is distinctly split into two slips by the fibular collateral ligament of the knee joint. 
*   A small expansion of the tendon also attaches to the lateral condyle of the tibia.

#### Nerve Supply
Because of its dual embryonic origin, the biceps femoris has a dual nerve supply derived from the two major components of the [[sciatic nerve]] (roots L5, S1, S2):
*   *Long Head:* Innervated by the **tibial part** of the sciatic nerve.
*   *Short Head:* Innervated by the **common peroneal (fibular) part** of the sciatic nerve.

#### Actions
The biceps femoris crosses two joints (the hip and the knee), giving it multiple biomechanical actions:
*   **Knee Joint:** It is a chief *flexor of the leg* at the knee joint. When the knee is semiflexed, it acts as a *lateral rotator of the leg*.
*   **Hip Joint:** The long head functions as a weak *extensor of the thigh* at the hip joint.

> [!warning] Diagram Alert
> actions of the biceps femoris demonstrating knee flexion and lateral rotation

#### Anatomical Relations & Clinical Significance
*   **Popliteal Fossa:** The biceps femoris forms the superolateral boundary of the [[popliteal fossa]] (the diamond-shaped depression at the back of the knee).
*   **Nerve Relation:** The common peroneal nerve intimately relates to this muscle, running downwards just medial to the tendon of the biceps femoris before winding around the neck of the fibula. 
*   **Muscle Testing:** The integrity of the biceps femoris can be tested by asking a patient to flex the knee against resistance in a prone position; the prominent tendon can easily be seen and palpated on the posterolateral aspect of the knee.
*   **Hamstring Injuries:** Like other hamstrings, sudden, forceful contractions (such as during sprinting) can lead to tearing or avulsion of the biceps femoris, especially at its proximal attachment on the ischium.

#### Summary Table of Biceps Femoris

| Feature | Description |
| :--- | :--- |
| **Origin (Long Head)** | Inferomedial part of the upper area of the ischial tuberosity and sacrotuberous ligament |
| **Origin (Short Head)** | Lateral lip of linea aspera, upper 2/3 of lateral supracondylar line, lateral intermuscular septum |
| **Insertion** | Head of the fibula (split by fibular collateral ligament) and lateral condyle of tibia |
| **Nerve Supply** | Long head: Tibial part of sciatic nerve; Short head: Common peroneal part (L5, S1, S2) |
| **Primary Actions** | Flexion and lateral rotation of the knee; Extension of the hip (long head) |

> **Mnemonic for Biceps Femoris Nerve Supply:**
> *"**L**ong is **T**all, **S**hort is **C**ommon"*
> **L**ong head = **T**ibial part of sciatic nerve
> **S**hort head = **C**ommon peroneal part of sciatic nerve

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

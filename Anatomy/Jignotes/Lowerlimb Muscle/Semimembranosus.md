---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 896
---

# Semimembranosus

### Semimembranosus Muscle

The semimembranosus is a prominent muscle located in the posterior compartment of the thigh. It belongs to the "hamstring" group of muscles, which collectively span both the hip and knee joints. It is named for the flattened, membranous nature of its upper attachment. 

> [!warning] Diagram Alert
> Posterior view of the thigh showing the origin, course, and insertion of the semimembranosus muscle along with the other hamstrings

#### 1. Origin and Insertion
*   **Origin (Proximal Attachment):** The muscle arises via a long, flat tendon from the superolateral impression on the ischial tuberosity.
*   **Insertion (Distal Attachment):** The main tendon inserts into a tubercle (sometimes called the tuberculum tendinis) on the posterior aspect of the medial condyle of the [[tibia]].
*   **Tendinous Expansions:** At the level of the knee, the distal tendon broadens and divides into multiple fibrous expansions:
    1.  A slip to the medial margin of the tibia, passing just posterior to the tibial collateral ligament.
    2.  A fibrous expansion to the fascia covering the popliteus muscle.
    3.  A cord-like extension to the inferior lip and groove on the back of the medial tibial condyle.
    4.  A strong expansion passing obliquely upwards to the lateral femoral condyle, forming the majority of the oblique popliteal ligament of the knee joint.

#### 2. Blood and Nerve Supply
*   **Nerve Supply:** It is innervated by the tibial division of the [[sciatic nerve]] (carrying fibers from spinal segments L5, S1, and S2).
*   **Arterial Supply:** The blood supply is primarily derived from the perforating arteries of the profunda femoris, predominantly the first perforating artery. It also receives distal contributions from the femoral and popliteal arteries, and occasionally a proximal contribution from the inferior gluteal artery.

#### 3. Actions
As a biarticular muscle (crossing two joints), the semimembranosus acts on both the hip and the knee:
*   **Knee Joint:** It acts as a chief flexor of the knee. When the knee is in a semiflexed position, it serves as a medial rotator of the leg.
*   **Hip Joint:** It acts as a weak extensor of the hip joint. 

#### 4. Anatomical Relations
*   **Superficial (Posterior):** The muscle is partly overlapped by the semitendinosus throughout its descent in the thigh. 
*   **Deep (Anterior):** Its deep surface rests directly against the adductor magnus muscle. 
*   **Lateral:** The sciatic nerve lies lateral to the semimembranosus. 
*   **Distal Relations:** In the lower thigh, the semimembranosus forms the superomedial boundary of the [[popliteal fossa]]. It overlaps the popliteal vessels. The distal portion of the muscle partially overlies the medial head of the gastrocnemius. 
*   **Bursae:** A significant bursa (the semimembranosus bursa) separates the semimembranosus tendon from the medial head of the gastrocnemius, and this bursa frequently communicates with the synovial cavity of the knee joint. 

#### 5. Clinical Anatomy
*   **Hamstring Injuries:** As part of the hamstring group, the semimembranosus is susceptible to strains or tears, particularly during sudden, explosive extension of the hip combined with knee flexion (such as in sprinting). 
*   **Semimembranosus Bursitis:** Inflammation of the bursa located between the semimembranosus and the medial head of the gastrocnemius can cause a localized swelling at the back of the knee, which typically becomes more prominent during knee extension and disappears during flexion.

#### Summary Table
| Feature | Anatomical Detail |
| :--- | :--- |
| **Origin** | Superolateral impression of the ischial tuberosity. |
| **Insertion** | Posterior aspect of the medial tibial condyle (with expansions to the oblique popliteal ligament and popliteus fascia). |
| **Nerve Supply** | Tibial division of the sciatic nerve (L5, S1, S2). |
| **Blood Supply** | Perforating arteries (mainly 1st), popliteal, femoral, and inferior gluteal arteries. |
| **Action** | Flexion and medial rotation of the knee; extension of the hip. |

> *Mnemonic for differentiating the medial hamstrings:*
> **SemiM**embranosus is **M**ore **M**assive, **M**embranous at the top, and lies deep to the Semi**T**endinosus, which is **T**hin and **T**op-most (superficial).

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

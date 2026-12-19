---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 895
---

# Semitendinosus

### Semitendinosus Muscle

The **semitendinosus** is one of the three primary hamstring muscles located in the posterior (flexor) compartment of the thigh. It is characterized by its fusiform muscle belly and a notably long, cord-like distal tendon that begins just below the mid-thigh. 

> [!warning] Diagram Alert
> posterior view of the thigh highlighting the semitendinosus muscle from its origin on the ischial tuberosity to its insertion on the medial surface of the tibia

#### Attachments

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the inferomedial part of the upper area of the Ischial tuberosity. It shares a common tendon of origin with the long head of the biceps femoris and an aponeurosis connecting their adjacent anterior surfaces for about 7.5 cm from the origin. |
| **Insertion** | Inserts into the upper part of the medial surface of the proximal tibia. The insertion is located behind the attachment of the sartorius and distal to the attachment of the gracilis, collectively forming the Pes anserinus. |

#### Neurovascular Supply

| System | Supply |
| :--- | :--- |
| **Nerve Supply** | Tibial division of the [[Sciatic nerve]] (Root values: L5, S1, S2). |
| **Arterial Supply** | Receives its primary blood supply from the superior and inferior branches of the first perforating artery. The superior branch may also arise from the medial circumflex femoral artery. Accessory supply comes from the inferior gluteal and inferior medial genicular arteries. |

#### Actions and Biomechanics
As a biarticular muscle crossing both the hip and the knee, the semitendinosus has multiple actions:
*   **Knee Joint:** Acts as a chief flexor of the knee. When the knee is semi-flexed, it also acts as a medial rotator of the leg.
*   **Hip Joint:** Acts as a weak extensor of the hip joint. It helps to stabilize the pelvis during the stance phase of the gait cycle.
*   **Pelvic Stabilization ("Guy Ropes"):** The semitendinosus (posterior compartment), along with the sartorius (anterior compartment) and gracilis (medial compartment), anchors the bony pelvis to the tibia. These three muscles fan out from a single distal insertion to span the pelvis like three strings of a tent, acting as dynamic "guy ropes" to stabilize the pelvis on the femur.

#### Anatomical Relations
*   **Superficial/Deep:** The semitendinosus lies posterior (superficial) to the [[Semimembranosus]] muscle throughout most of its extent. 
*   **Distal Tendon:** The long distal tendon curves around the medial condyle of the tibia and passes over the tibial collateral ligament. 
*   **Anserine Bursa:** A highly complicated, multi-diverticular bursa separates the semitendinosus tendon (along with the sartorius and gracilis) from the underlying tibia and tibial collateral ligament, preventing friction.
*   **Fascial Expansions:** At its termination, the tendon unites with the gracilis tendon and gives off a fibrous expansion to the deep fascia of the leg and to the medial head of the gastrocnemius. 

#### Clinical Anatomy
*   **Clinical Testing:** The hamstring muscles are tested clinically by asking the patient to lie in a prone position and flex the knee against the physician's resistance. The contracting muscle bellies and tendons can be easily palpated at the back of the thigh and knee.
*   **Tendon Harvesting:** The long distal tendon of the semitendinosus is frequently harvested by orthopedic surgeons for autografts, notably for Anterior Cruciate Ligament (ACL) reconstructions. However, careful harvesting is required because its fascial expansions (to the medial head of the gastrocnemius and deep fascia) can complicate the surgical removal.
*   **Anserine Bursitis:** Inflammation of the anserine bursa, which sits deep to the semitendinosus tendon at its insertion, causes localized pain on the medial aspect of the knee.
*   **Short Hamstrings:** The length of the hamstrings varies among individuals. People with "short hamstrings" may be unable to touch their toes with their knees fully extended.

#### Mnemonics
To remember the three muscles that insert into the upper medial surface of the tibia to form the **Pes Anserinus** (from anterior to posterior):
**S**ay **G**race before **T**ea!
*   **S**artorius
*   **G**racilis
*   semi**T**endinosus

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

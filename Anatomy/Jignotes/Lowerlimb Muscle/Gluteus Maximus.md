---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 890
---

# Gluteus Maximus

The gluteus maximus is the largest, bulkiest, and most superficial muscle in the gluteal region. It is a broad, thick, quadrilateral muscle mass that forms the familiar prominence of the buttock. It is composed of coarse fasciculi and contains predominantly red muscle fibers, making it highly fatigue-resistant and adapted for postural support.

> [!warning] Diagram Alert
> Posterior view of the gluteal region showing the origin and insertion of the gluteus maximus muscle

#### Origin
The gluteus maximus has an extensive bony and fascial origin. It arises from:
*   **Bony attachments:** 
    *   Outer slope of the dorsal segment of the iliac crest.
    *   Posterior part of the gluteal surface of the ilium, behind the posterior gluteal line.
    *   Dorsal surface of the lower part of the sacrum and the side of the coccyx.
*   **Fascial/Ligamentous attachments:**
    *   Aponeurosis of the erector spinae.
    *   Sacrotuberous ligament.
    *   Fascia covering the gluteus medius (gluteal aponeurosis).

#### Insertion
The muscle fibers run obliquely downwards and laterally, terminating in two main ways:
| Part of Muscle | Point of Insertion |
| :--- | :--- |
| **Upper part & superficial fibres of lower part** (forming ¾ of the muscle) | Insert into the [[Iliotibial tract]] of the fascia lata. |
| **Deep fibres of the lower part** (forming ¼ of the muscle) | Insert into the gluteal tuberosity of the femur. |

#### Nerve and Blood Supply
*   **Nerve Supply:** Inferior gluteal nerve (root value: L5, S1, S2). 
*   **Blood Supply:** Superior and inferior gluteal arteries. 

#### Actions
*   **Chief Extensor:** It is the most powerful extensor of the thigh at the hip joint. It is essential for maintaining an erect posture and is particularly active when rising from a sitting position or climbing upstairs.
*   **Lateral Rotator:** Assists in the lateral rotation of the thigh.
*   **Abductor:** The upper fibers assist in abduction of the thigh.
*   **Knee Stabilization:** Through its insertion into the iliotibial tract, it helps to brace and maintain the extended knee joint.

> **Mnemonic for Actions of Gluteus Maximus:**
> **E L E C T**
> **E**xtends the hip
> **L**aterally rotates the thigh
> **E**rect posture maintenance
> **C**limbing stairs
> **T**ract (Iliotibial) tension for knee stability

#### Key Relations & Structures Under Cover
Because of its large size, the gluteus maximus covers many important anatomical structures in the gluteal region. 
*   **Bones and Joints:** Ischium with ischial tuberosity, upper end of the femur with the Greater trochanter, sacrum, coccyx, sacroiliac joint, and hip joint.
*   **Muscles:** Gluteus medius, gluteus minimus, piriformis, obturator internus with superior and inferior gemelli, quadratus femoris, obturator externus, origin of the hamstrings, and the pubic fibers of the adductor magnus.
*   **Nerves:** [[Sciatic nerve]], posterior cutaneous nerve of the thigh, superior and inferior gluteal nerves, pudendal nerve, nerve to quadratus femoris, and nerve to obturator internus.
*   **Vessels:** Superior and inferior gluteal vessels, internal pudendal vessels, first perforating artery, and the trochanteric and cruciate anastomoses.
*   **Bursae:** 
    1.  *Trochanteric bursa:* Separates the muscle from the greater trochanter.
    2.  *Ischial bursa:* Separates the muscle from the ischial tuberosity. (Note: When standing, the muscle covers the ischial tuberosity, but when sitting, it slides superiorly leaving the tuberosity free to bear weight).
    3.  *Gluteofemoral bursa:* Between the gluteus maximus and vastus lateralis.

> [!warning] Diagram Alert
> Deep dissection of the gluteal region showing the structures under cover of the gluteus maximus, emphasizing the sciatic nerve and piriformis muscle

#### Clinical Anatomy
*   **Testing the Muscle:** The patient is asked to lie prone. The examiner presses the patient's leg downwards and asks the patient to extend the hip against resistance. The examiner can visually observe and palpate the contracting gluteus maximus.
*   **Paralysis:** In conditions like muscular dystrophy, if the gluteus maximus is paralyzed, the patient cannot stand up from a sitting posture without support. They must use their hands to "climb up" their own legs (Gowers' sign).
*   **Intramuscular Injections:** The gluteal region is a common site for intramuscular injections. To avoid injuring the sciatic nerve (which runs deep to the lower half of the gluteus maximus), injections must *always* be given in the **upper outer (superolateral) quadrant** of the gluteal region. This targets the gluteus medius and avoids the critical neurovascular structures under the gluteus maximus.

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

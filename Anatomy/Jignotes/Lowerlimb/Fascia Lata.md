---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 765
---

# Fascia Lata

The fascia lata is the tough, fibrous deep fascia of the thigh that completely invests the thigh musculature, enveloping it like a tight, inelastic sleeve. It is structurally designed to withstand high tension, maintain the shape of the thigh, and facilitate efficient muscle mechanics.

> [!warning] Diagram Alert
> anterior and lateral views of the thigh demonstrating the fascia lata, saphenous opening, and iliotibial tract

#### Attachments
The fascial sleeve is anchored firmly to the bony ring of the pelvis superiorly and the bony prominences of the knee inferiorly.

| Region | Anatomical Attachments |
| :--- | :--- |
| **Superior (Anteriorly)** | [[inguinal ligament]], pubic tubercle, and pubic crest. |
| **Superior (Laterally)** | Iliac crest. |
| **Superior (Posteriorly & Medially)** | Sacrotuberous ligament, ischial tuberosity, ischiopubic ramus, body of the pubis, and the lower part of the sacrum and coccyx. |
| **Inferiorly** | Blends with the exposed parts of the knee, the capsule of the knee joint, medial and lateral patellar retinacula, tibial condyles, and the head of the fibula. |

#### Major Modifications of the Fascia Lata
The fascia lata undergoes three highly significant structural modifications in the thigh:

**1. The [[Iliotibial Tract]]**
*   **Definition:** A prominent, 5 cm wide thickened band of the fascia lata situated on the lateral aspect of the thigh.
*   **Superior Attachment:** Splits into two laminae. The *superficial lamina* attaches to the tubercle of the iliac crest, while the *deep lamina* attaches to the capsule of the hip joint.
*   **Inferior Attachment:** Inserts into a smooth area on the anterior surface of the lateral condyle of the tibia (Gerdy's tubercle).
*   **Muscular Insertions:** It receives the insertions of two major muscles: the tensor fasciae latae and the greater part (upper three-fourths) of the gluteus maximus.
*   **Action/Function:** Stabilizes the knee joint in full extension and partial flexion. It serves as the main support of the knee against gravity when leaning forwards.

**2. The [[Saphenous Opening]]**
*   **Definition:** An oval-shaped deficiency in the fascia lata located in the upper medial part of the front of the thigh, just below the medial part of the inguinal ligament.
*   **Covering:** The opening is closed by a sieve-like, specialized layer of connective tissue called the *cribriform fascia*.
*   **Contents Transmitted:** It allows the passage of the great saphenous vein (draining into the femoral vein), efferent lymphatic vessels from superficial inguinal nodes, and superficial branches of the femoral artery (superficial epigastric, superficial circumflex iliac, and superficial external pudendal vessels).

**3. Intermuscular Septa**
The deep surface of the fascia lata sends prolongations inward to attach to the linea aspera of the femur. These septa divide the thigh into three distinct functional compartments:
*   **Lateral Intermuscular Septum:** The thickest and strongest septum. It separates the anterior (extensor) compartment from the posterior (flexor) compartment.
*   **Medial Intermuscular Septum:** Separates the anterior compartment from the medial (adductor) compartment.
*   **Posterior Intermuscular Septum:** Poorly defined; separates the medial compartment from the posterior compartment.

*Mnemonic for Thigh Compartments created by the septa:*
**A M**edical **P**rofessional
**A**nterior (Extensor)
**M**edial (Adductor)
**P**osterior (Flexor/Hamstring)

#### Functions
*   **Mechanical Advantage:** Acts as an unyielding sheath that assists muscles in their action by increasing tension and pressure upon their surfaces during contraction.
*   **Venous and Lymphatic Return:** Creates a tight compartment that allows contracting muscles to compress deep veins, effectively pumping blood and lymph upwards against gravity.
*   **Surface Area:** Provides additional surface area for the origin and insertion of muscles (e.g., gluteus maximus, tensor fasciae latae).
*   **Protection & Positioning:** Preserves the characteristic surface contour of the limb and keeps underlying tendons and neurovascular bundles tightly in their correct anatomical positions.

#### Clinical Anatomy
*   **Abdominal Palpation Technique:** Because the fascia lata is firmly attached to the inguinal ligament, passive extension of the thighs pulls the abdominal wall downwards, making the abdominal muscles tense. To thoroughly and comfortably palpate a patient's abdomen, a physician will ask the patient to draw their legs up (flex the hips and knees); this directly releases the downward pull of the fascia lata and relaxes the anterior abdominal wall.
*   **Iliotibial Band Syndrome / Contracture:** Shortening or continuous friction of the iliotibial tract over the lateral femoral epicondyle can cause severe lateral knee pain, common in runners.
*   **Compartment Syndrome:** Because the fascia lata is tough and inelastic, any severe internal bleeding or swelling within a thigh compartment can critically raise intracompartmental pressure. This can compromise venous return and arterial supply, causing ischemia to the nerves and muscles enclosed within that specific septal boundary.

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

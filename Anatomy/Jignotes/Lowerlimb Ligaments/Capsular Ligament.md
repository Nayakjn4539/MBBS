---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 809
---

# Capsular Ligament

### Capsular Ligaments of the Lower Limb Joints

The capsular ligament (fibrous capsule) surrounds synovial joints, enclosing the joint cavity and providing crucial structural stability. In the lower limb, the capsules of the major weight-bearing joints—the [[hip joint]], [[knee joint]], and [[ankle joint]]—exhibit highly specialized attachments, fiber arrangements, and regional thickenings to support orthograde posture and bipedal locomotion.

---

### 1. Capsular Ligament of the Hip Joint
The fibrous capsule of the hip joint is remarkably strong and dense, specifically adapted to bear the maximum tension during a standing posture.

**Attachments:**
*   **Proximal (Pelvic) Attachment:** Attached to the margins of the acetabulum, the acetabular labrum, the transverse acetabular ligament, and the bone immediately above and behind the acetabulum.
*   **Distal (Femoral) Attachment:** 
    *   *Anteriorly:* Attached to the intertrochanteric line.
    *   *Posteriorly:* Attached approximately 1 cm medial to the intertrochanteric crest. This posterior deficiency ensures that the lateral part of the posterior femoral neck remains extracapsular.

**Structural Characteristics:**
*   **Regional Thickness:** It is thickest and most firmly attached **anterosuperiorly**, where it resists maximum stress when the body is in an erect position. It is relatively thin and loose **posteroinferiorly**.
*   **Fiber Arrangement:** 
    *   **Outer fibers:** Arranged longitudinally. At the femoral attachment, many of these fibers reflect upward along the femoral neck to form retinacula, which house the crucial blood vessels supplying the head and neck of the femur.
    *   **Inner fibers:** Arranged circularly to form a collar around the femoral neck, known as the zona orbicularis.
*   **Synovial Relations:** The joint cavity communicates with the psoas bursa through a circular defect in the anterior capsule (between the pubofemoral ligament and the vertical band of the iliofemoral ligament).

> [!warning] Diagram Alert
> coronal section of the hip joint showing the attachment of the capsular ligament and zona orbicularis

---

### 2. Capsular (Fibrous) Ligament of the Knee Joint
The capsule of the knee joint is highly complex, thin, and uniquely deficient in its anterior aspect.

**Attachments:**
*   **Femoral Attachment:** Attaches 0.5 to 1 cm beyond the articular margins of the condyles. 
    *   *Anteriorly:* Deficient.
    *   *Posteriorly:* Attaches to the intercondylar line.
    *   *Laterally:* Encloses the origin of the popliteus muscle.
*   **Tibial Attachment:** Attaches 0.5 to 1 cm beyond the articular margins.
    *   *Anteriorly:* Descends along the margins of the condyles down to the tibial tuberosity.
    *   *Posteriorly:* Attaches to the intercondylar ridge, which limits the attachment of the posterior cruciate ligament.

**Openings/Gaps in the Knee Capsule:**
The knee joint capsule presents two constant gaps:
1.  An anterior opening leading into the suprapatellar bursa.
2.  A posterolateral opening serving as an exit for the tendon of the popliteus muscle.

**Capsular Reinforcements:**
Because the fibrous capsule is inherently weak, it is extensively reinforced by tendinous expansions from surrounding muscles:
*   *Anteriorly:* Completely replaced by the quadriceps femoris tendon, the patella, and the ligamentum patellae.
*   *Anteromedially & Anterolaterally:* Strengthened by the medial and lateral patellar retinacula (extensions from the vastus medialis and vastus lateralis).
*   *Laterally:* Reinforced by the iliotibial tract.
*   *Medially:* Reinforced by expansions from the sartorius and semimembranosus tendons.
*   *Posteriorly:* Strengthened by the oblique popliteal ligament.

> **Mnemonic for Knee Capsule Anterior Replacements:**
> **Q-P-L** (Quality Protection Layer)
> **Q**uadriceps tendon
> **P**atella
> **L**igamentum patellae

---

### 3. Capsular Ligament of the Ankle (Talocrural) Joint
The ankle joint capsule is specialized to permit hinge movements (dorsiflexion and plantarflexion) while maintaining medial-lateral stability.

**Attachments:**
*   **Proximal Attachment:** Attached to the borders of the articular surfaces of the distal tibia and the medial and lateral malleoli.
*   **Distal Attachment:** Attached to the talus near the margins of its superior trochlear surface. *Exception:* Anteriorly, the capsular attachment extends further forward onto the dorsum of the talar neck.

**Structural Characteristics:**
*   **Anterior and Posterior:** The capsule is notably **broad and thin** to allow unrestricted hinging movements of the foot. The posterior part is composed mostly of transverse fibers.
*   **Medial and Lateral:** The capsule is significantly thickened and intimately blends with the strong collateral ligaments (deltoid ligament medially, and lateral collateral ligaments laterally) to prevent medial or lateral dislocation. 
*   **Synovial Relations:** The capsule is lined by synovial membrane, which forms a small recess (the prestyloid recess or recessus sacciformis) projecting superiorly between the tibia and fibula.

---

### Summary Table: Capsular Ligaments of the Lower Limb

| Joint | Thickness | Key Anterior Attachments | Key Posterior Attachments | Special Features |
| :--- | :--- | :--- | :--- | :--- |
| **Hip** | Thick anterosuperiorly, thin posteroinferiorly | Acetabular margin to intertrochanteric line | Acetabular margin to 1 cm medial to intertrochanteric crest | Forms *zona orbicularis* and *retinacula* |
| **Knee** | Thin, extensively reinforced | Deficient (replaced by quadriceps apparatus) | Intercondylar line (femur) to intercondylar ridge (tibia) | Features gaps for popliteus tendon and suprapatellar bursa |
| **Ankle** | Thin anteriorly/posteriorly, thick laterally/medially | Malleolar margins to dorsum of talar neck | Malleolar margins to posterior margin of talar trochlea | Supported entirely by massive collateral ligaments on the sides |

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

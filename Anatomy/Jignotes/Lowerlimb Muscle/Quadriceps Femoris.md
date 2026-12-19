---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 876
---

# Quadriceps Femoris

### Overview of the Quadriceps Femoris

The quadriceps femoris is the great extensor muscle of the leg, situated in the anterior (extensor) compartment of the thigh. It is exceptionally powerful and holds the distinction of being the muscle with the maximum number of heads in the human body. The muscle mass surrounds the shaft of the femur (except the linea aspera) from the trochanters down to the femoral condyles. 

The four individual heads or bellies that comprise the quadriceps femoris are:
1.  **Rectus femoris:** A fusiform, superficial muscle running straight down the middle of the thigh, crossing both the hip and knee joints.
2.  **Vastus lateralis:** The largest component, forming the lateral bulk of the thigh.
3.  **Vastus medialis:** Covers the medial aspect of the femur. Its lowest horizontal fibers are distinct and form a crucial dynamic stabilizer called the *vastus medialis obliquus*. 
4.  **Vastus intermedius:** Located deep to the rectus femoris, lying immediately anterior to the femoral shaft. 

*Note:* A small group of deep muscular slips associated with the vastus intermedius is known as the **articularis genu**, which attaches directly to the synovial membrane of the knee.

> [!warning] Diagram Alert
> Anterior view of the thigh showing the four distinct heads of the quadriceps femoris muscle converging onto the patella and continuing as the patellar ligament

### Origin and Insertion

The four bellies converge inferiorly to form a single, strong quadriceps tendon that inserts into the [[Patella]], a large sesamoid bone developed within this tendon. From the apex of the patella, the tendon continues as the *ligamentum patellae* (patellar ligament) to insert into the tibial tuberosity.

| Muscle Head | Origin | Insertion |
| :--- | :--- | :--- |
| **Rectus femoris** | **Straight head:** Upper half of the anterior inferior iliac spine <br> **Reflected head:** Groove above the straight margin of the acetabulum and the capsule of the hip joint, | Base of the patella, anterior to the vastus intermedius |
| **Vastus lateralis** | Upper part of intertrochanteric line, anterior and inferior borders of the greater trochanter, lateral lip of the gluteal tuberosity, and the upper half of the lateral lip of the linea aspera, | Lateral part of the base of the patella, upper one-third of the lateral border of the patella, and expansion to the capsule of the knee joint and iliotibial tract, |
| **Vastus medialis** | Lower part of the intertrochanteric line, spiral line, medial lip of the linea aspera, and the upper one-fourth of the medial supracondylar line, | Medial one-third of the base and upper two-thirds of the medial border of the patella, and expansion to the capsule of the knee joint |
| **Vastus intermedius** | Upper three-fourths of the anterior and lateral surfaces of the shaft of the femur, | Base of the patella |
| **Articularis genu** | Anterior surface of the lower part of the femoral shaft, | Suprapatellar bursa and synovial membrane of the [[Knee joint]], |

### Nerve and Blood Supply

*   **Nerve Supply:** All four heads of the quadriceps femoris, along with the articularis genu, are innervated by the [[Femoral nerve]] (root values: L2, L3, L4). 
*   **Blood Supply:** Primarily supplied by branches of the [[Profunda femoris artery]], especially the extensive branches of the lateral circumflex femoral artery.

### Actions

The quadriceps femoris is the primary and most powerful extensor of the leg at the knee joint, carrying the burden of standing, walking, and running against gravity.
*   **Rectus Femoris:** Because it crosses two joints, it functions as a flexor of the hip joint in addition to extending the knee. It is clinically referred to as the *"kicking muscle"*.
*   **Vastus Lateralis & Intermedius:** Pure extensors of the knee joint.
*   **Vastus Medialis:** Extends the knee joint and rotates the femur medially during the crucial *locking stage* of knee extension. It plays a vital role in preventing the lateral displacement of the patella.
*   **Articularis Genu:** Retracts the synovial membrane superiorly during knee extension, preventing it from being pinched or damaged between the patella and the femur.

### Clinical Anatomy

*   **Patellar Tendon Reflex (Knee Jerk):** This tests the integrity of the L3 and L4 spinal segments. Striking the ligamentum patellae with a reflex hammer stretches the muscle spindles, causing a sudden reflexive contraction of the quadriceps femoris and extension of the knee.
*   **Vastus Medialis Vulnerability:** In diseases or injuries affecting the knee joint, the vastus medialis is typically the *first muscle to degenerate (atrophy)* and the *last to recover*. 
*   **Patellar Dislocation:** The patella has a natural, anatomical tendency to dislocate laterally due to the outward angulation of the femur and tibia. The vastus medialis actively prevents this by inserting lower on the medial border of the patella compared to the vastus lateralis, physically counter-pulling the patella medially.
*   **Clinical Testing of Quadriceps:** The patient lies supine with the hip and knee partially flexed. The clinician presses down on the patient's leg and asks the patient to straighten the knee against this resistance, while the clinician's other hand palpates the contracting quadriceps mass superior to the knee. 

### Mnemonics
To easily remember the four components of the Quadriceps Femoris:
**"Really Very, Very, Vast"**
*   **R**ectus femoris
*   **V**astus lateralis
*   **V**astus medialis
*   **V**astus intermedius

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

---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 820
---

# Medial Meniscus

### Morphological Features
The medial meniscus is a crescentic, intracapsular, fibrocartilaginous lamina located within the knee joint. It is wider posteriorly than anteriorly and serves to deepen the articular surfaces of the tibial condyles, partially dividing the joint cavity into upper and lower compartments. 

> [!warning] Diagram Alert
> superior view of the upper end of the tibia showing the C shaped medial meniscus and O shaped lateral meniscus along with their horn attachments

*   **Shape:** It is distinctly C-shaped or semicircular, forming a larger curve than the lateral meniscus.
*   **Mnemonic:** Remember **"MC-LO"** to differentiate the shapes of the knee menisci: **M**edial is **C**-shaped, and **L**ateral is **O**-shaped.

### Surfaces and Borders
The macroscopic architecture of the medial meniscus is perfectly adapted to accommodate the convex femoral condyles on the relatively flat tibial plateau.

*   **Upper Surface:** Concave and smooth, designed for articulation with the medial condyle of the femur.
*   **Lower Surface:** Flat and rests directly on the peripheral two-thirds of the medial tibial condyle.
*   **Outer Border:** Thick, convex, and intimately attached to the fibrous capsule of the knee joint.
*   **Inner Border:** Thin, concave, and completely free within the joint cavity.

### Attachments
The attachments of the medial meniscus are critical for its function but also contribute significantly to its high rate of injury. 

1.  **Anterior Horn (End):** Attached to the anterior intercondylar area of the tibia, located immediately in front of the attachment of the [[anterior cruciate ligament]].
2.  **Posterior Horn (End):** Attached to the posterior intercondylar area of the tibia, just behind the base of the medial intercondylar tubercle.
3.  **Peripheral Margin:** Highly anchored to the joint capsule and firmly attached to the deep fibers of the [[tibial collateral ligament]]. 

### Vascularity and Nutrition
The blood supply to the menisci is not uniform across its width, which has profound implications for healing potential following a tear.
*   **Red Zone (Peripheral Part):** The peripheral, thick part is highly vascularized via the capsular capillary networks.
*   **White Zone (Inner Part):** The inner, thin part is completely avascular and receives its nourishment strictly through diffusion from the surrounding synovial fluid.

### Functions
*   **Joint Congruity and Load Spreading:** They spread the load across the knee by increasing the congruity of the articulation.
*   **Shock Absorption:** They cushion the underlying bone from the considerable compressive forces generated during extremes of flexion and extension.
*   **Biomechanical Hoop Strain:** The menisci convert axial compression into circumferential tension (hoop strain), which protects against osteochondral damage and maintains joint integrity.
*   **Proprioception:** They provide stability not only by their physical presence but also via proprioceptive feedback to the nervous system.

### Clinical Anatomy

| Clinical Condition | Anatomical & Pathological Description |
| :--- | :--- |
| **Meniscal Vulnerability** | The medial meniscus is far less mobile than the lateral meniscus because of its strong, tethering attachment to the deep part of the tibial collateral ligament, making it significantly more prone to injury. |
| **Mechanism of Injury** | It is commonly torn from a lateral blow to the knee on a standing leg, which can simultaneously tear the tibial collateral ligament and the medial meniscus due to compression forces. |
| **Root Avulsion** | Avulsion of the posterior root of the medial meniscus is biomechanically equivalent to a complete meniscectomy. It drastically decreases hoop strain resistance, leading to abnormally high peak tibiofemoral contact pressures. |
| **Degenerative Changes** | Loss of hoop strain and increased contact pressure strongly predispose the patient to rapid articular cartilage wear and early-onset [[osteoarthritis]]. |
| **Bucket-Handle Tear** | A classic longitudinal tear through the substance of the medial meniscus where the inner detached fragment flips into the intercondylar notch like the handle of a bucket, often causing the knee to lock. |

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

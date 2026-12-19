---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 821
---

# Lateral Meniscus

### Lateral Meniscus of the Knee Joint

The lateral meniscus is one of the two fibrocartilaginous discs situated within the [[knee joint]]. It acts to deepen the articular surfaces of the lateral condyle of the tibia to receive the lateral condyle of the femur. 

> [!warning] Diagram Alert
> Superior view of the upper end of the tibia showing the C-shaped medial meniscus, the O-shaped lateral meniscus, and the attachments of the cruciate ligaments

#### Morphology and Structure
The lateral meniscus is crescentic in shape, though it is much more circular (nearly forming a complete "O") compared to its medial counterpart. It partially divides the joint cavity into upper and lower compartments. Flexion and extension of the knee take place in the upper compartment, whereas rotation takes place in the lower compartment.

Structurally, the lateral meniscus consists of two ends (horns), two borders, and two surfaces:

| Feature | Description |
| :--- | :--- |
| **Ends (Horns)** | Comprises an **anterior horn** and a **posterior horn** which attach to the intercondylar area of the tibia. |
| **Outer Border** | Thick, convex, and lies close to the fibrous capsule of the knee joint. |
| **Inner Border** | Thin, concave, and forms a free edge extending into the joint cavity. |
| **Superior Surface**| Concave to allow smooth articulation with the convex lateral condyle of the femur. |
| **Inferior Surface**| Flat, resting directly on the peripheral two-thirds of the lateral tibial condyle. |

#### Attachments
*   **Anterior Horn:** Attaches to the front of the intercondylar eminence of the tibia, positioned immediately lateral to the attachment of the [[anterior cruciate ligament]].
*   **Posterior Horn:** Attaches to the posterior slope of the intercondylar eminence.
*   **Meniscofemoral Ligaments:** The posterior horn gives rise to the anterior and posterior meniscofemoral ligaments, which attach to the medial femoral condyle. These ligaments act as secondary restraints and work in conjunction with the tendon of the popliteus to control the motion of the lateral meniscus during knee flexion.

#### Important Anatomical Relations
*   **Popliteus Tendon:** The tendon of the popliteus muscle separates the lateral meniscus from the fibular (lateral) collateral ligament. A bursa intervenes between the tendon and the meniscus.
*   Because the lateral meniscus is *not* attached to the fibular collateral ligament, it is significantly more mobile than the medial meniscus. This mobility allows it to glide backward during knee flexion, preventing it from being crushed between the articular surfaces.

#### Blood Supply and Nutrition
The menisci have a highly specialized pattern of vascularity that dictates their healing capacity:
*   **Vascular Zone (Red Zone):** The peripheral thick part of the meniscus is highly vascularized by capsular vessels.
*   **Avascular Zone (White Zone):** The inner, thin part of the meniscus is completely avascular. It derives all its nutrition via diffusion from the surrounding synovial fluid.

#### Functions
1.  **Joint Congruity:** Deepens the tibial articular surface to comfortably accommodate the femoral condyles, increasing joint stability.
2.  **Shock Absorption:** Acts as a cushion, spreading the load and protecting the underlying bone from the considerable forces generated during extremes of knee flexion and extension.
3.  **Proprioception:** Provides proprioceptive feedback regarding joint position.

#### Clinical Anatomy
*   **Mechanism of Injury:** While the medial meniscus is more frequently torn due to its rigid attachment to the tibial collateral ligament, the lateral meniscus can still be injured. Lateral blows to the knee on a standing leg create severe compression forces on the lateral side of the joint, which can lead to a lateral meniscus tear.
*   **Healing Potential:** Tears occurring in the peripheral "red zone" have a good prognosis for surgical repair due to the active blood supply. Tears in the central avascular "white zone" have poor healing capacity because they rely entirely on synovial fluid for nourishment.

> **Mnemonic for Meniscal Shapes:**
> **"CITO"** 
> **C**-shaped is **I**nner (Medial meniscus)
> **T**ibia
> **O**-shaped is **O**uter (Lateral meniscus)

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

---
status: pending
tags: []
subject: Orthopaedics
topic: Sports Injuries
up: 173
---


# O'Donoghue's Triad (The Unhappy Triad)

### Definition
The **O'Donoghue's Triad**, also known as the **Unhappy Triad** or **Terrible Triad of the Knee**, is a severe knee injury involving simultaneous damage to three specific structures.

**The Three Components:**
1.  **Anterior Cruciate Ligament (ACL)**: Rupture or tear.
2.  **Medial Collateral Ligament (MCL)**: Tear (usually complete).
3.  **Medial Meniscus**: Tear (often peripheral).

### Mechanism of Injury
This complex injury typically occurs due to a combination of forces applied to the knee while the foot is fixed (planted) on the ground. It is common in contact sports like football, rugby, and skiing.

*   **Valgus Stress:** A blow to the lateral side of the knee forcing it medially (valgus force) puts immense strain on the Medial Collateral Ligament.
*   **External Rotation:** Twisting of the femur on a fixed tibia causes rotational stress.
*   **Mechanism Summary:** **Valgus force** + **External rotation** of the tibia + **Abduction** while the foot is planted.

### Pathoanatomy
*   The Medial Collateral Ligament has deep fibers that are intimately attached to the periphery of the Medial Meniscus. Consequently, a severe injury capable of tearing the MCL often transmits force to the meniscus, resulting in a tear.
*   The Anterior Cruciate Ligament is the primary stabilizer against anterior translation; combined forces that rupture the MCL often continue through the joint to rupture the ACL.

### Clinical Features
Patients typically present with a history of a significant twisting injury or direct blow, often hearing a "pop."

*   **Pain:** Severe and diffuse immediately after injury.
*   **Swelling:** Rapid onset of Haemarthrosis (bleeding into the joint) due to the vascularity of the ACL and peripheral meniscus.
*   **Instability:** A feeling of the knee "giving way."
*   **Locking:** May occur if a meniscal fragment (e.g., bucket handle tear) becomes interposed between articular surfaces.

### Clinical Examination
Diagnosis involves testing all three structures individually.

| Structure | Specific Clinical Tests | Positive Finding |
| :--- | :--- | :--- |
| **Anterior Cruciate Ligament** | • **Lachman Test** (Most sensitive)<br>• **Anterior Drawer Test**<br>• **Pivot Shift Test** | Excessive anterior translation of the tibia; soft endpoint. |
| **Medial Collateral Ligament** | • **Valgus Stress Test** (at 30° flexion) | Joint line opening (gapping) on the medial side; pain. |
| **Medial Meniscus** | • **McMurray's Test**<br>• **Apley's Grinding Test**<br>• **Joint Line Tenderness** | Pain or a palpable click along the medial joint line. |

### Diagnostic Imaging
*   **Radiographs (X-ray):** Usually normal but done to rule out fractures (e.g., tibial spine avulsion, Segond fracture).
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI):** The **investigation of choice (IOC)**. It visualizes soft tissues, confirms the triad, identifies the grade of ligament tears, and locates meniscal tears.
*   **[[Arthroscopy]]**: Gold standard for diagnosis and simultaneous treatment.

### Treatment Principles
Management is usually surgical due to the significant instability involved.

1.  **Acute Phase:** RICE Protocol (Rest, Ice, Compression, Elevation) and knee bracing.
2.  **Surgical Intervention:**
    *   **ACL:** Reconstruction using grafts (e.g., bone-patellar tendon-bone or hamstring graft).
    *   **Meniscus:** Repair (meniscorrhaphy) is preferred if in the vascular "red zone"; otherwise, partial Meniscectomy is performed.
    *   **MCL:** Often heals conservatively with bracing; however, severe Grade III tears combined with ACL/meniscal injury may require surgical repair or reconstruction.

### Clinical Implications
*   **"Unhappy" Misnomer:** Recent studies suggest that in acute ACL injuries, **lateral meniscus** tears are actually more common than medial meniscus tears. However, the classic academic definition of O'Donoghue's Triad remains ACL + MCL + *Medial* Meniscus.
*   **Instability:** Failure to address all components leads to chronic rotational and valgus instability and early-onset [[Osteoarthritis]].

> [!warning] Diagram Alert
> Illustration of the knee joint showing the simultaneous tearing of the ACL, MCL, and Medial Meniscus under valgus stress

### Mnemonic
**AMM** (The **A**merican **M**edical **M**ess - for Unhappy Triad)
*   **A** - **A**CL
*   **M** - **M**CL
*   **M** - **M**edial Meniscus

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

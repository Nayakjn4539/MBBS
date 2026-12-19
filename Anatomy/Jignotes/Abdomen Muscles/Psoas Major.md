---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Muscles
up: 558
---

# Psoas Major

The **psoas major** is a large, thick, fusiform muscle situated on the side of the lumbar spine and along the brim of the pelvis. It forms a significant component of the posterior abdominal wall and joins with the iliacus to form the **iliopsoas** muscle, the primary flexor of the hip joint. 

> [!warning] Diagram Alert
> Anterior view of the posterior abdominal wall showing the origin, course, and insertion of the psoas major muscle, including its relationship with the lumbar plexus and kidneys

#### Origin, Insertion, Nerve Supply, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from three distinct locations on the lumbar vertebrae: <br> 1. *Anterior surfaces and lower borders* of the transverse processes of all lumbar vertebrae. <br> 2. By *5 slips* from the bodies of two adjacent vertebrae and their intervertebral discs (from T12 to L5). <br> 3. From *4 tendinous arches* extending across the constricted parts of the bodies of the lumbar vertebrae. |
| **Insertion** | The muscle passes downwards behind the [[inguinal ligament]] and in front of the hip joint. It ends in a tendon that receives the fibres of the iliacus on its lateral side, finally inserting into the *tip and medial part of the anterior surface of the lesser trochanter* of the femur. |
| **Nerve Supply** | Branches directly from the ventral rami of spinal nerves **L2, L3, and sometimes L4**. |
| **Action** | 1. Acts with the iliacus as a *powerful flexor of the hip joint* (e.g., raising the trunk from a recumbent to a sitting posture). <br> 2. Helps maintain *stability at the hip* and balances the trunk while sitting. <br> 3. Unilateral contraction causes *lateral flexion of the trunk* to the same side. <br> 4. Acts as a *weak medial rotator* of the hip joint. |

#### Anatomical Relations
The psoas major is a vital landmark in the posterior abdominal region and serves as a bed for numerous retroperitoneal structures.

*   **In the Posterior Mediastinum:** The uppermost part of the muscle relates anteriorly to the diaphragm and pleura.
*   **Anterolateral Surface in the Abdomen:** It is related to the medial arcuate ligament (medial lumbocostal arch), psoas fascia, peritoneum, kidney and ureter, renal and gonadal vessels, and the psoas minor muscle. 
*   **Visceral Relations:** On the right side, it is related to the inferior vena cava and terminal ileum. On the left side, it is related to the descending colon.
*   **Relationship with Nerves:** 
    *   The **[[lumbar plexus]]** is formed *within the substance* of the psoas major muscle. 
    *   The *genitofemoral nerve* emerges on the anterior surface of the muscle and courses downwards.
    *   The *iliohypogastric, ilioinguinal, and lateral cutaneous nerve of the thigh* emerge from its lateral border.
    *   The *obturator nerve and lumbosacral trunk* emerge from its medial border.

#### Clinical Anatomy

*   **Psoas Abscess:** The psoas major is enclosed by the psoas sheath. Infections originating in the thoracic or lumbar vertebrae (such as tuberculosis of the spine / Pott's disease) can track downward through this fascial sheath. The pus typically appears as a soft mass below the inguinal ligament in the [[femoral triangle]] of the anterior thigh. 
*   **Fracture of the Femoral Neck:** Following a fracture of the neck of the femur, the characteristic posture of a laterally rotated lower limb is driven by the unopposed pull of the psoas and other muscles, combined with the loss of skeletal continuity.

#### Mnemonic for Psoas Major Actions
**F**lexing **L**umberjacks **B**alance **M**edially
*   **F**lexes the hip joint
*   **L**aterally flexes the trunk
*   **B**alances the trunk (sitting)
*   **M**edially rotates the hip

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

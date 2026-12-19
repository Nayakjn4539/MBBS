---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 880
---

# Rectus Femoris

> [!warning] Diagram Alert
> Anterior view of the thigh showing the straight and reflected heads of the rectus femoris muscle originating from the ilium and inserting into the patella

#### Classification and Morphology
*   The rectus femoris is a prominent, fusiform, and bipennate muscle situated in the anterior compartment of the thigh.
*   It is one of the four muscular components forming the [[quadriceps femoris]], running vertically and lying superficial to the three vasti muscles (vastus lateralis, vastus medialis, and vastus intermedius).
*   Unique among the quadriceps group, the rectus femoris crosses *both* the hip and knee joints.

#### Origin and Insertion
| Muscle | Origin | Insertion |
| :--- | :--- | :--- |
| **Rectus Femoris** | **Straight head:** Upper half of the anterior inferior iliac spine.<br><br>**Reflected head:** Groove situated above the straight margin of the acetabulum and the capsule of the hip joint. | Base of the [[patella]] (anterior to the vastus intermedius) and ultimately extending via the patellar ligament to insert into the tibial tuberosity. |

#### Nerve and Blood Supply
*   **Nerve Supply:** Innervated by the [[femoral nerve]].
*   **Root Value:** L2, L3, and L4.
*   *Note:* The muscular branch of the femoral nerve that supplies the rectus femoris also provides an articular branch to the hip joint.
*   **Blood Supply:** The descending branch of the lateral circumflex femoral artery descends posterior to the rectus femoris to supply it and the surrounding tissues.

#### Actions
*   **Knee Joint:** Acts as a powerful extensor of the leg at the knee joint.
*   **Hip Joint:** Acts as a flexor of the thigh at the hip joint.
*   Because it combines the actions of hip flexion and knee extension perfectly, it is functionally distinguished as the **"kicking muscle"**.

#### Clinical Anatomy and Testing
*   **Clinical Testing:** To evaluate the integrity of the rectus femoris and the rest of the quadriceps, the patient is asked to lie supine with the hip and knee partially flexed. The examiner presses the patient's leg downwards and instructs the patient to straighten the knee against this applied resistance.
*   **Patellar Tendon Reflex (Knee Jerk):** Tapping the patellar ligament with a reflex hammer elicits an involuntary extension of the knee joint. This tests the integrity of the L3 and L4 spinal segments.

#### Mnemonic
To easily remember the defining characteristics of the Rectus Femoris, remember the word **RECTUS**:
*   **R** - **R**eflected and straight heads form its origin.
*   **E** - **E**xtends the knee.
*   **C** - **C**rosses *two* joints (hip and knee).
*   **T** - **T**high flexor.
*   **U** - **U**nique among the quadriceps (the only one to cross the hip joint).
*   **S** - **S**pinal roots L2, L3, L4 (Femoral nerve).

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

---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 878
---

# Sartorius

# Sartorius Muscle

### General Features
*   The sartorius is the **longest muscle in the human body**.
*   It is a long, thin, superficial, and ribbon-like muscle located in the anterior compartment of the thigh.
*   The name is derived from the Latin word *sartor*, meaning **tailor**, as its actions help bring the lower limbs into the cross-legged sitting position often used by tailors. 
*   It descends obliquely across the front of the thigh, traveling from the lateral aspect of the hip to the medial aspect of the knee.

> [!warning] Diagram Alert
> Origin, course, and insertion of the Sartorius muscle highlighting its relationship with the femoral triangle and adductor canal

### Anatomical Attachments and Innervation

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the anterior superior iliac spine (ASIS) and the upper half of the notch just below it. |
| **Insertion** | Inserts into the **upper part of the medial surface of the shaft of the tibia**, situated anterior to the insertions of the gracilis and semitendinosus muscles. |
| **Nerve Supply** | Supplied by the [[femoral nerve]] (ventral rami of L2, L3, L4). |

### Actions
The sartorius acts on two joints (the hip and the knee):
1.  **At the Hip Joint:** Acts as a **flexor, abductor, and lateral (external) rotator** of the thigh.
2.  **At the Knee Joint:** Acts as a **flexor** of the leg.

> **Mnemonic for Sartorius Actions at the Hip:**
> Remember **FABER**
> **F**lexion
> **AB**duction
> **E**xternal **R**otation

### Topographical Relations
The sartorius is a key landmark muscle in the thigh, forming the boundaries for major anatomical spaces:
*   **[[Femoral Triangle]]**: The medial border of the sartorius forms the *lateral boundary* of the femoral triangle.
*   **[[Adductor Canal]] (Hunter's/Subsartorial Canal)**: In the middle third of the thigh, the sartorius forms the *roof (anterolateral boundary)* of the adductor canal, covering the femoral vessels and saphenous nerve.
*   **Guy Ropes**: The sartorius, along with the gracilis and semitendinosus, forms a muscular tripod at their insertion on the medial tibia. These three muscles are often referred to as the **"guy ropes"** because they help stabilize the bony pelvis on the femur and tibia, acting much like the guy ropes of a tent.

> **Mnemonic for the "Guy Ropes" Muscles:**
> **S**ay **G**race before **T**ea
> **S**artorius, **G**racilis, Semi**T**endinosus

### Associated Bursae
*   **Anserine Bursa (Bursa anserina):** A highly complex bursa that separates the converging tendons of the sartorius, gracilis, and semitendinosus from one another, as well as from the underlying tibia and the tibial collateral ligament. 

### Clinical Anatomy
*   **Anserine Bursitis:** Inflammation of the anserine bursa, which lies deep to the sartorius, gracilis, and semitendinosus tendons. It presents as pain and tenderness on the medial aspect of the knee, just below the joint line.
*   **Muscle Transplantation:** Due to its superficial location, distinct blood supply, and length, the sartorius is occasionally harvested by surgeons for muscle transplantation to replace damaged muscles elsewhere.
*   **Femoral Nerve Testing:** Testing the integrity of the femoral nerve includes evaluating the strength of knee extension (quadriceps) and hip flexion (partially sartorius and iliopsoas).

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

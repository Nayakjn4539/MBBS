---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 888
---

# Gracilis

### Gracilis Muscle

The Gracilis (from Latin, meaning *slender*) is a long, strap-like muscle situated on the medial aspect of the thigh. It is the most superficial and medial muscle of the adductor compartment of the lower limb.

#### 1. Origin and Insertion
The gracilis muscle spans across two joints (the hip and the knee), giving it a unique mechanical advantage for lower limb movement. 

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from a line on the external surface of the body of the pubis, the inferior pubic ramus, and the adjoining part of the ramus of the ischium. |
| **Insertion** | Inserts into the upper part of the medial surface of the proximal shaft of the tibia. At its insertion, it is situated behind the sartorius tendon and in front of the semitendinosus tendon. |

> [!warning] Diagram Alert
> Origin and insertion of the gracilis muscle on the anterior view of the pelvis and medial aspect of the tibia

#### 2. Nerve and Blood Supply
*   **Nerve Supply:** The gracilis is innervated by the anterior division of the [[obturator nerve]] (ventral rami of spinal nerves L2, L3).
*   **Blood Supply:** It receives its vascular supply primarily through the muscular branches of the obturator artery and the medial circumflex femoral artery. 

#### 3. Actions
Because it crosses both the hip and knee joints, the gracilis acts on both regions:
*   **At the Hip Joint:** It acts as an adductor of the thigh. It is considered a relatively weak adductor compared to the adductor longus and magnus.
*   **At the Knee Joint:** It flexes the leg at the knee joint. 
*   **Rotation:** It assists in the medial rotation of the thigh and leg when the knee is flexed.

#### 4. Clinical Anatomy and Functional Importance
*   **Muscle Transplantation Grafts:** Because it is a relatively weak adductor of the thigh and its loss does not produce a significant functional deficit, the gracilis muscle is frequently harvested by surgeons for muscle transplantation procedures (e.g., replacing damaged muscles in the hand, face, or perineal sphincters).
*   **The "Guy Ropes" of the Pelvis:** The tendons of the sartorius, gracilis, and semitendinosus merge to insert on the upper medial surface of the tibia. Together, they act as "guy ropes" that stabilize the bony pelvis on the femur and tibia. 
*   **Anserine Bursitis:** The combined tendinous insertion of the sartorius, gracilis, and semitendinosus is known as the pes anserinus (goose's foot). A complicated bursa (the anserine bursa) separates these three tendons from the [[tibial collateral ligament]]. Inflammation of this bursa causes a painful clinical condition known as *anserine bursitis*.

> **Mnemonic for the "Guy Ropes" / Pes Anserinus Insertion:**
> **S**ay **G**race before **T**ea 
> * **S**artorius (Anterior compartment - Femoral nerve)
> * **G**racilis (Medial compartment - Obturator nerve)
> * **T**ea = Semi**T**endinosus (Posterior compartment - Tibial nerve)
> *(This also recalls their anterior-to-posterior insertion order on the medial tibia).*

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

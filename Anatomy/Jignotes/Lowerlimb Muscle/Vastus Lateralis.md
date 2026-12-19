---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 881
---

# Vastus Lateralis

The **vastus lateralis** is the largest and most powerful component of the four-headed [[Quadriceps femoris]] muscle group. It is located in the *anterior compartment of the thigh* and serves as a major extensor of the leg at the knee joint.

#### Muscle Attachments

The muscle has an extensive origin from the lateral aspect of the femur and inserts distally via the common extensor tendon. 

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | • Upper part of the intertrochanteric line<br>• Anterior and inferior aspects of the Greater trochanter<br>• Lateral margin of the gluteal tuberosity<br>• Upper half of the lateral lip of the linea aspera |
| **Insertion** | • Base and lateral border of the [[Patella]]<br>• Aponeurotic expansions to the capsule of the knee joint, the lateral tibial condyle, and the iliotibial tract |

> [!warning] Diagram Alert
> anterior view of the right thigh displaying the extensive origin of the vastus lateralis from the femur and its insertion into the patella

#### Nerve Supply and Blood Supply

*   **Nerve Supply:** It is innervated by the **[[Femoral nerve]]** *(L2, L3, L4)*. The muscular branch to the vastus lateralis descends along with the descending branch of the lateral circumflex femoral artery.
*   **Blood Supply:** Primarily supplied by the **lateral circumflex femoral artery** (a branch of the profunda femoris artery) and perforating branches of the profunda femoris.

#### Actions and Functional Significance

1. **Extension of the Knee:** It acts synergistically with the other quadriceps muscles to powerfully extend the knee joint. 
2. **Dynamic Stability:** It plays a crucial role in standing, walking, and running by resisting knee flexion induced by gravity. 
3. **Patellar Tracking:** The vastus lateralis pulls the patella laterally during knee extension. *Note: This lateral pull is counterbalanced by the horizontal fibers of the vastus medialis (vastus medialis obliquus) to prevent patellar dislocation.*

#### Clinical Anatomy

*   **Intramuscular Injection Site:** The thick, fleshy belly of the vastus lateralis in the *anterolateral region of the thigh* is the preferred site for intramuscular injections in infants and young children. This site is chosen because it lacks major nerves and blood vessels, minimizing the risk of iatrogenic injury (such as sciatic nerve damage in gluteal injections).
*   **Vastus Lateralis Flap:** Due to its reliable blood supply and significant muscle mass, it can be utilized in reconstructive surgeries as a muscle or musculocutaneous flap.

#### Fun Mnemonic!

To remember the bony origins of the Vastus Lateralis from the lateral femur, use the mnemonic:
**"I Go Get Lateral!"**
*   **I** = **I**ntertrochanteric line (upper part)
*   **G** = **G**reater trochanter (anterior/inferior aspects)
*   **G** = **G**luteal tuberosity (lateral margin)
*   **L** = **L**inea aspera (lateral lip)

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

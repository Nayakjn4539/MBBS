---
status: pending
tags: []
subject: Anesthesia
topic: Regional Anesthesia
up: 162
---

# Popliteal Blocks

# Popliteal Sciatic Nerve Block

## Overview and Indications
The **Popliteal Block** targets the sciatic nerve as it enters the popliteal fossa, exactly at or just proximal to the point where it bifurcates into its two major branches: the **tibial nerve** and the **common peroneal nerve**. 

*   **Primary Indications:** It is commonly and ideally used for surgical procedures involving the foot, ankle, and distal lower leg.
*   **Major Advantage:** Unlike proximal sciatic nerve blocks (e.g., subgluteal or parasacral approaches), the popliteal approach **spares much of the hamstring motor function**. This sparing allows the patient to lift their foot by flexing the knee, which significantly eases postoperative ambulation and the use of crutches.

---

## Anatomy of the Popliteal Fossa
Understanding the anatomical relationships in the popliteal fossa is crucial for safe needle placement and avoiding vascular injury.

*   **Borders:** The upper popliteal fossa is bounded **laterally** by the biceps femoris tendon and **medially** by the semitendinosus and semimembranosus tendons.
*   **Vascular Relationships:** Proximal to the knee flexion crease, the popliteal artery lies immediately lateral to the semitendinosus tendon. The popliteal vein is located lateral to the artery. 
*   **Nerve Location:** The tibial and common peroneal nerves lie **superficial and lateral** to the popliteal vein, and medial to the biceps tendon. They are typically found 2 to 6 cm deep to the skin.

**Mnemonic for Popliteal Fossa arrangement (from deep/medial to superficial/lateral):**
**A-V-N** -> **A**rtery, **V**ein, **N**erve. 
*The artery is the deepest, the vein is in the middle, and the nerve is the most superficial and lateral structure, making it easily accessible for blockade before the vessels are encountered.*

---

## Block Coverage & Supplementation

The sciatic nerve supplies nearly all motor and sensory innervation below the knee, with **one major exception**.

| Nerve Target | Area of Anesthesia/Analgesia | Clinical Notes |
| :--- | :--- | :--- |
| **Sciatic Nerve (Tibial & Common Peroneal branches)** | Posterior knee, posterior calf, anterolateral leg, dorsum of foot, and sole of the foot. | Provides excellent surgical anesthesia for the foot and ankle.<br><br><ul><li>*Spares hamstring muscles* allowing early mobility.</li></ul> |
| **Saphenous Nerve (branch of Femoral Nerve)** | Cutaneous medial aspect of the leg and medial ankle joint capsule. | **Not blocked by a popliteal block!**<br><br><ul><li>For complete below-the-knee anesthesia, a supplemental Saphenous or Femoral nerve block is strictly required.</li></ul> |

**Memory Pearl:** *“The Sciatic covers the sole and the shoe, but the Saphenous sneaks down the medial view.”* Always remember to supplement the popliteal block with a saphenous block if the surgical incision involves the medial malleolus or medial leg.

---

## Ultrasound-Guided Technique

Ultrasound guidance is the gold standard, frequently utilized either alone or combined with nerve stimulation. 

### 1. Patient Positioning
*   **Lateral Position (Preferred):** Patient lies on the non-operative side with the block leg elevated and the knee extended.
*   **Prone Position:** Allows excellent visualization of the posterior anatomy.
*   **Supine Position:** The leg must be up-raised and supported on pillows. This is generally more technically challenging for the operator.

### 2. Equipment
*   **Transducer:** A high-frequency linear ultrasound transducer is used (provides high resolution for relatively superficial nerves).
*   **Needle:** A 5 to 7-cm echogenic block needle.

### 3. Procedural Steps
1.  **Scanning:** Place the linear transducer in a transverse orientation (short-axis) over the popliteal fossa.
2.  **Identification:** Identify the femur, biceps femoris muscle, and the popliteal vessels. The sciatic nerve (or its divided branches) will appear as a hyperechoic, honeycomb-like structure superficial and lateral to the vessels, often abutting the medial edge of the biceps femoris.
3.  **Tracing the Bifurcation:** Slide the transducer cephalad and caudad to pinpoint the exact bifurcation of the sciatic nerve into the tibial and common peroneal nerves.
4.  **Needle Insertion:** Use an **in-plane approach**, inserting the needle from lateral to medial, traversing the biceps femoris muscle.
5.  **Injection Goal:** Administer local anesthetic to completely surround both nerve components. The classic successful endpoint is the **"donut sign"**, indicating circumferential spread of local anesthetic around each nerve.

---

## Advanced Concept: Subparaneural Injection

The sciatic nerve is enveloped by a common paraneural sheath before it splits. 
*   **Mechanism:** Injecting local anesthetic directly *within* this paraneural sheath (subparaneural block) rather than outside of it traps the medication close to the nerve fibers.
*   **Benefits:** It significantly hastens the onset of the block and reduces the total volume of local anesthetic needed to achieve surgical anesthesia.
*   **Warning:** Extreme care must be taken to ensure the needle is *subparaneural* but **NOT intrafascicular**. Intrafascicular injection into the nerve bundles themselves can result in devastating, irreversible axonal injury. If surgical anesthesia is not strictly required (e.g., placing a block solely for postoperative analgesia), the subparaneural technique offers limited added benefit and a simple perivascular/perineural spread is acceptable.

---

## Complications and Clinical Pearls

| Complication | Pathophysiology & Prevention |
| :--- | :--- |
| **Vascular Puncture** | The primary site-specific risk is puncture of the popliteal artery or vein due to their close proximity to the nerve.<br><br><ul><li>*Prevention:* Use ultrasound to track the needle tip constantly. Remember the A-V-N medial-to-lateral relationship.</li></ul> |
| **Local Anesthetic Systemic Toxicity (LAST)** | Direct intravascular injection or rapid systemic absorption.<br><br><ul><li>*Prevention:* Frequent aspiration during injection; limit total dose; visualize local anesthetic spread on ultrasound.</li></ul> |
| **Neurological Injury** | Direct mechanical trauma to the nerve or high-pressure intrafascicular injection causing ischemia/necrosis.<br><br><ul><li>*Prevention:* Stop injection immediately if the patient reports severe pain or high resistance to injection is felt. Avoid deliberate intrafascicular placement.</li></ul> |
| **Incomplete Blockade** | Failure to bathe both the tibial and common peroneal nerves, or failure to account for tourniquet pain.<br><br><ul><li>*Prevention:* Look for the "donut sign" around both nerve branches. Note that a popliteal block *does not* cover thigh tourniquet pain (requires more proximal blocks or general anesthesia).</li></ul> |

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

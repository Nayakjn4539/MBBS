---
status: pending
tags: []
subject: Anesthesia
topic: Regional Anesthesia
up: 161
---

# Sciatic Nerve Block

# SCIATIC NERVE BLOCK: EXAM-READY NOTES

### Basic Anatomy & Physiology
The sciatic nerve is the largest branch of the sacral plexus and is vital for providing anesthesia to the lower extremities.
*   **Nerve Roots:** Arises from the lumbosacral trunk, composed of the ventral rami of **L4, L5, S1, S2, and S3**.
*   **Anatomic Pathway:** 
    *   Exits the pelvis through the greater sciatic foramen.
    *   Travels down the posterior thigh, lying anterior to the gluteus maximus and biceps femoris muscles, and posterior to the adductor magnus muscle.
*   **Bifurcation:** As it enters the popliteal fossa, it divides into two major terminal branches: the **tibial nerve** and the **common peroneal nerve**.
*   **Motor Innervation:** Supplies the hamstring muscles and *all* motor innervation distal to the knee.
*   **Sensory Innervation:** Provides sensation to the posterior thigh, posterior knee, and the entire lower leg, ankle, and foot—**with one major exception**.
    *   *Crucial Exam Concept:* The sciatic nerve **does not** innervate the medial aspect of the lower leg and ankle joint capsule. This territory is supplied by the **saphenous nerve** (a terminal branch of the femoral nerve).

> **Mnemonic for Lower Limb Sensation:** 
> **S**ciatic supplies the **S**ole and the **S**ide (lateral), but **S**kips the **S**aphenous (medial). 
> *To get a completely numb lower leg, you must block both!*

---

### Clinical Indications
Sciatic nerve blocks are primarily utilized for surgeries involving the posterior thigh, knee, lower leg, ankle, and foot. 
*   **Below-Knee Amputations:** Requires a combination of a sciatic block and a femoral/adductor canal block for complete coverage.
*   **Ankle & Foot Surgery:** Highly effective for ankle arthroplasty, fusions, open reduction internal fixation (ORIF), metatarsal ORIF, and hallux valgus correction.
*   **Knee Surgery:** Often combined with a femoral nerve or lumbar plexus block to improve posterior knee analgesia (e.g., total knee arthroplasty, tibial plateau ORIF).

---

### Approaches to the Sciatic Nerve Block

| Approach | Key Landmarks & Positioning | Clinical Advantages & Characteristics | Disadvantages |
|---|---|---|---|
| **Parasacral Block** | **Position:** Lateral decubitus.<br> **Insertion:** 6 cm inferior to the posterior superior iliac spine (PSIS) along a line connecting the PSIS to the ischial tuberosity. | Only peripheral block that reliably anesthetizes *all* terminal branches of the sacral plexus, including the posterior femoral cutaneous nerve (PFCN). | Deep block.<br> High risk of injury to pelvic viscera due to needle depth and trajectory. |
| **Subgluteal / Transgluteal** | **Position:** Lateral decubitus (Sim's position) or prone.<br> **Insertion:** Midpoint between the greater trochanter and the ischial tuberosity. | Excellent for posterior thigh coverage and when the PFCN needs to be anesthetized.<br> Good location for continuous catheter placement away from surgical tourniquets. | Produces hamstring weakness.<br> Deep block, which can cause procedural discomfort for the patient.<br> Causes foot drop. |
| **Popliteal** | **Position:** Prone or lateral decubitus with the leg elevated.<br> **Insertion:** Apex of the popliteal fossa, lateral to the popliteal vessels. | **Spares hamstring motor function**, allowing the patient to lift the foot via knee flexion, heavily facilitating postoperative ambulation.<br> Excellent for isolated foot/ankle surgery. | Carries a site-specific risk of vascular puncture due to tight proximity to the popliteal artery and vein. |

---

### Ultrasound-Guided Techniques

#### 1. Subgluteal Approach
*   **Transducer:** A low-frequency curvilinear transducer is typically used due to the depth of the nerve, though a linear probe may suffice in very thin patients.
*   **Image Acquisition:** Placed transversely between the greater trochanter and ischial tuberosity.
*   **Nerve Appearance:** Seen as a hyperechoic, polyfascicular, triangular structure deep to the gluteus maximus muscle and superficial to the quadratus femoris muscle.
*   **Needle Trajectory:** In-plane approach, directed from lateral to medial and posterior to anterior. 
*   **Endpoint:** The goal is to deposit local anesthetic below the fascial plane of the gluteus maximus, surrounding the nerve. Nerve stimulation may be a useful adjunct in obese patients or amputees with altered anatomy.

#### 2. Popliteal Approach
*   **Transducer:** High-frequency linear ultrasound transducer placed in a transverse orientation.
*   **Image Acquisition:** Identify the popliteal artery and vein. The sciatic nerve lies just superficial and lateral to the vein, bordered medially by the semitendinosus/semimembranosus tendons and laterally by the biceps femoris.
*   **Nerve Bifurcation:** By sliding the transducer cephalad and caudad, locate the exact point where the sciatic nerve splits into the tibial and common peroneal nerves.
*   **Needle Trajectory:** In-plane approach from the lateral thigh, traversing the biceps femoris muscle.
*   **Endpoint (The "Donut" Sign):** Local anesthetic should be distributed around *both* components of the nerve, creating a dark "donut" of fluid around each nerve for surgical anesthesia. 
*   **Subparaneural Injection:** Injecting within the paraneural sheath hastens the onset of the block and reduces the required volume. *Warning:* Extreme care must be taken to avoid intrafascicular injection, which causes irreversible axonal injury. 

---

### Complications and Clinical Pearls

*   **Complementary Blocks:** Always remember that a sciatic nerve block leaves the medial leg unanesthetized. For total leg/ankle anesthesia (e.g., ankle fusion), you must supplement with a saphenous nerve block, femoral nerve block, or adductor canal block.
*   **Vascular Puncture:** The popliteal approach places the needle in very close proximity to the popliteal vessels, requiring excellent needle tip visualization to avoid inadvertent intravascular injection or hematoma.
*   **Fall Risk:** Proximal blocks (subgluteal/transgluteal) cause hamstring weakness and foot drop. Patients must be carefully counseled on fall risks and should not bear weight unassisted until block resolution. Popliteal blocks are preferred for enhanced recovery as they spare the hamstrings, allowing knee flexion during ambulation with crutches. 
*   **Procedural Discomfort:** Due to the deep anatomic location of the proximal sciatic nerve, the needle insertion can be quite painful; appropriate procedural sedation is highly recommended.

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

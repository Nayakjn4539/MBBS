---
status: pending
tags: []
subject: Anesthesia
topic: Regional Anesthesia
up: 155
---

# Lumbar Plexus Block

# Lumbar Plexus Block (Psoas Compartment Block)

The lumbar plexus block, also commonly referred to as the *Psoas Compartment Block*, is a deep peripheral nerve block utilized to provide anesthesia and analgesia to the anterior and medial aspects of the lower extremity. 

### Anatomical Foundations
The lumbosacral plexus provides the primary innervation to the lower extremities. 
* The lumbar plexus is formed by the ventral rami of the **L1 to L4** spinal nerves, with an occasional contribution from **T12**. 
* The nerve roots emerge from the vertebral foramina and travel deep within the compartment of the **psoas major muscle** before exiting as terminal nerves. 
* The three major lower extremity nerves arising from the lumbar plexus are the **femoral nerve (L2-L4)**, the **lateral femoral cutaneous nerve (L2-L3)**, and the **obturator nerve (L2-L4)**.
* These nerves collectively provide motor and sensory innervation to the anterior thigh, sensory innervation to the medial leg, and motor innervation to the adductors of the hip.

**Mnemonic for Branches of the Lumbar Plexus:**
*To remember the nerves from superior to inferior, remember:* **I Twice Get Laid On Fridays**
* **I**: Iliohypogastric nerve
* **I**: Ilioinguinal nerve
* **G**: Genitofemoral nerve
* **L**: Lateral femoral cutaneous nerve
* **O**: Obturator nerve
* **F**: Femoral nerve

### Clinical Indications & Disadvantages
* **Indications:** Excellent for surgical procedures involving areas innervated by the femoral, lateral femoral cutaneous, and obturator nerves, such as surgeries of the **hip, knee, and anterior thigh**. 
* **Disadvantages:** A lumbar plexus block alone will *not* provide complete surgical anesthesia for the knee or lower leg. It must always be supplemented with a **sacral plexus (sciatic nerve) block** to ensure complete coverage of the posterior thigh and regions below the knee.

### Patient Positioning
* **Landmark-Based Technique:** Lateral decubitus position, with the operative side facing *up* (non-dependent position).
* **Ultrasound-Guided Technique:** Can be performed in the lateral, sitting, or prone positions.

### Block Techniques

**1. Landmark-Based & Nerve Stimulator Approach**
* **Surface Landmarks:** 
  * Palpate the midline spinous processes and draw a line connecting them. 
  * Draw the intercrestal line (connecting both iliac crests) to approximate the **L4** level.
  * Palpate the Posterior Superior Iliac Spine (PSIS) and draw a line cephalad, parallel to the midline. Alternatively, mark a point 3 cm lateral and 3 cm caudal from the midpoint of the spinous process.
* **Needle Insertion:** A long insulated nerve block needle (10-15 cm) is inserted at the intersection of the intercrestal line and the junction of the lateral and middle thirds of the sagittal lines. 
* **Target Response:** The needle is advanced anteriorly until a **femoral motor response (quadriceps contraction)** is elicited. 
* **Bone Contact:** If the transverse process is contacted, withdraw the needle slightly and *walk off* the bone in a caudad direction, maintaining a parasagittal plane. 
* **Safety Stop:** *Never* insert the needle more than 3 cm past the depth at which the transverse process was originally contacted, to avoid exiting the psoas muscle anteriorly. 

**2. Ultrasound-Guided Approach**
* **Probe Selection:** A large **curvilinear ultrasound probe** is required due to the depth of the target structures.
* **Identification:** Place the probe in the midsagittal plane to identify lumbar spinous processes, then move laterally to visualize the transverse processes of L2, L3, and L4. This creates a classic acoustic shadowing pattern known as the **"Trident Sign"**.
* **Target:** The psoas muscle is visible between the transverse process shadows (striated muscle appearance). The lumbar plexus is seen as a hyperechoic density in the posterior part of the psoas muscle.
* **Needle Path:** The long needle is advanced using an in-plane approach between the L3 and L4 transverse processes.

### Local Anesthetic Dosing
* **Volume:** Typically **20 mL** of local anesthetic is injected into the plane containing the lumbar plexus nerve roots. 
* **High Volume Warning:** Injecting volumes greater than 20 mL significantly increases the risk of bilateral epidural spread and contralateral limb involvement. 

### Complications & Risks
The posterior lumbar plexus block carries one of the highest complication rates among all peripheral nerve blocks due to the required needle length and proximity to central neuraxial and retroperitoneal structures. 

| Complication | Explanation & Clinical Context |
|---|---|
| **Intravascular Injection** | • Highly vascular area near lumbar vessels and inferior vena cava.<br>• Leads to Local Anesthetic Systemic Toxicity (LAST). |
| **Neuraxial Spread** | • Drug can spread medially through the intervertebral foramina.<br>• Results in accidental **epidural** or **intrathecal (subarachnoid)** space injection, causing total spinal anesthesia or bilateral block. |
| **Renal Injury** | • The kidneys lie strictly in the retroperitoneal space (T12-L3 levels).<br>• Deep needle advancement can cause renal capsular puncture, leading to a retroperitoneal **renal hematoma**. |
| **Retroperitoneal Hematoma** | • Unrecognized vascular injury in the retroperitoneal space can cause massive, hidden hemorrhage.<br>• Strict aspiration prior to injection is mandatory. |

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

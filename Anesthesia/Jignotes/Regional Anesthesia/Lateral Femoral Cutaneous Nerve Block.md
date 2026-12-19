---
status: pending
tags: []
subject: Anesthesia
topic: Regional Anesthesia
up: 158
---

# Lateral Femoral Cutaneous Nerve Block

# Lateral Femoral Cutaneous Nerve Block (LFCN Block)

The Lateral Femoral Cutaneous Nerve (LFCN) block is a highly specific, purely sensory regional anesthesia technique utilized primarily for superficial surgeries and postoperative analgesia of the lateral thigh. Because it lacks a motor component, it is an excellent option for providing pain relief without compromising patient mobility.

### Anatomy & Physiology

Understanding the anatomical course of the LFCN is critical for both landmark-based and ultrasound-guided techniques.

| Anatomical Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the lumbar plexus, specifically the ventral rami of the **L2 and L3** nerve roots. |
| **Nerve Type** | **Purely sensory**; it contains absolutely no motor fibers. |
| **Anatomical Course** | Departs the psoas muscle, courses anterolaterally along the surface of the iliacus muscle, and emerges into the thigh **inferior and medial to the Anterior Superior Iliac Spine (ASIS)**. |
| **Sensory Distribution** | Provides cutaneous sensory innervation to the skin of the **lateral thigh**. |

*Mnemonic to remember the ultrasound landmarks:* The LFCN is sandwiched between two muscles. Just remember **S**tay **T**o **F**eel **L**ateral! 
*   **S**tarting muscle: **S**artorius (Posterior border)
*   **T**erminating muscle: **T**ensor **F**asciae **L**atae (Anterior border)

### Clinical Indications

The LFCN block is rarely used as a standalone anesthetic for major surgeries, but it is highly effective as an analgesic adjunct or for superficial procedures. 

*   **Skin Graft Harvesting:** It is an excellent target to provide analgesia for a split-thickness skin graft donor site on the lateral thigh. 
*   **Surgical Adjunct:** Used in combination with a femoral nerve block to ensure complete coverage of the anterior and lateral thigh (e.g., for cannulated pin insertion in hip fractures).
*   **Superficial Surgeries:** Isolated block for limited surgical anesthesia of the lateral or anterior thigh.

### Technique & Execution

The LFCN can be blocked using traditional anatomical landmarks or, more commonly and safely, via ultrasound guidance.

#### 1. Ultrasound-Guided Technique
Ultrasound is the preferred modality as it allows direct visualization of the nerve and the surrounding fascial planes, ensuring precise local anesthetic spread.

*   **Patient Positioning:** Place the patient in the supine position.
*   **Transducer Selection:** Use a high-frequency **linear ultrasound transducer** (ideal for superficial structures).
*   **Probe Placement:** Place the transducer transversely just distal to the inguinal ligament. 
*   **Identification:** 
    *   Locate the **sartorius muscle**.
    *   Find the intermuscular space (fascial plane) between the posterior border of the sartorius muscle and the anterior border of the tensor fasciae latae muscle.
    *   The LFCN will appear in the short axis as a small hyperechoic (bright) or honeycomb structure within this fascial plane.
*   **Needle Insertion & Injection:** 
    *   Insert a short **22-gauge block needle** lateral to the probe (in-plane approach).
    *   Advance the needle tip directly into the intermuscular plane between the sartorius and tensor fasciae latae.
    *   Aspirate to confirm negative blood return, then inject **5 to 10 mL of local anesthetic**. You should observe the hydrodissection of the fascial plane separating the two muscles.

#### 2. Landmark-Based Technique
When ultrasound is unavailable, anatomical landmarks can reliably guide the practitioner.

*   Identify the Anterior Superior Iliac Spine (ASIS).
*   The injection site is located **2 cm medial and 2 cm caudal (inferior)** to the ASIS.
*   A fan-like injection of local anesthetic is administered in a cephalad direction from this point to ensure the nerve is bathed as it crosses the inguinal ligament.
*   *Note:* Because the LFCN is a purely sensory nerve, a peripheral nerve stimulator cannot be used to elicit a motor twitch for localization. 

### Complications and Clinical Considerations

| Complication / Risk | Clinical Explanation |
| :--- | :--- |
| **Overall Safety** | Complications are **exceedingly rare** because there are very few vital structures (major blood vessels or other critical nerves) in the immediate proximity of the LFCN. |
| **Surgical Positioning Neuropathy** | The LFCN is highly susceptible to strain and compression injuries during prolonged surgical positioning, particularly in the **lithotomy position**.<br><ul><li>The nerve can be injured due to excessive flexion of the hip or direct pressure.</li><li>Presents postoperatively as pain, paresthesia, and sensory deficit over the lateral thigh, notably without any motor weakness.</li><li>Symptoms typically resolve spontaneously within a few months.</li></ul> |
| **Block Failure** | Anatomical variability in how the nerve exits the pelvis (e.g., piercing the inguinal ligament directly or passing through the sartorius muscle) can occasionally lead to incomplete blocks if the local anesthetic does not spread adequately along the fascial plane. |

*Exam Tip:* Always remember that a pure LFCN block will *never* cause a patient's knee to buckle when they attempt to stand, because it does not block the motor fibers of the quadriceps (unlike a femoral nerve block). This makes it an ideal analgesic choice when early postoperative ambulation is desired.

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

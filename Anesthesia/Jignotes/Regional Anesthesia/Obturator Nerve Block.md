---
status: pending
tags: []
subject: Anesthesia
topic: Regional Anesthesia
up: 159
---

# Obturator Nerve Block

### Anatomical Foundations

The obturator nerve is a major mixed (motor and sensory) nerve of the lower extremity, primarily responsible for adduction of the thigh and providing sensory innervation to the hip and knee joints. 

*   **Origin:** Arises from the anterior divisions of the ventral rami of the **L2, L3, and L4** spinal nerves (part of the Lumbar Plexus).
*   *Mnemonic for Roots:* **2, 3, 4, Close the Door!** (The obturator nerve controls the adductor muscles, which pull the legs together or "close the door").
*   **Course:** It descends through the psoas major muscle, emerges from its medial border, and travels along the lateral wall of the pelvis. It then exits the pelvis through the obturator canal to enter the medial compartment of the thigh.
*   **Branching:** As it enters the medial thigh, it splits into two distinct branches:
    *   **Anterior Branch:** Travels between the *Adductor Longus* and *Adductor Brevis* muscles.
    *   **Posterior Branch:** Travels between the *Adductor Brevis* and *Adductor Magnus* muscles.
*   *Mnemonic for Muscle Layers:* **A L**ong **B**reakfast **M**atters 
    *   **A L**ong (Adductor Longus)
    *   *--- Anterior Branch ---*
    *   **B**reakfast (Adductor Brevis)
    *   *--- Posterior Branch ---*
    *   **M**atters (Adductor Magnus)

### Innervation Profile

*   **Motor:** Adductor muscles of the hip (Adductor longus, brevis, magnus, gracilis, and obturator externus).
*   **Sensory:** Articular branches supply both the *hip joint* and the *knee joint*. It also provides a highly variable area of cutaneous sensation to the medial aspect of the middle/lower thigh.

### Clinical Indications

The obturator nerve block is rarely performed as a standalone anesthetic technique. It is most effectively utilized in the following scenarios:

1.  **Transurethral Resection of Bladder Tumors (TURBT):** This is a classic, high-yield exam scenario. When the surgeon uses electrocautery on the lateral wall of the bladder, the electrical current can stimulate the nearby obturator nerve. This triggers a sudden, violent adductor muscle spasm (the "obturator reflex"), which can cause the surgeon to accidentally perforate the bladder wall. Blocking the nerve prevents this spasm if nondepolarizing muscle relaxants are not being used.
2.  **Complete Knee Anesthesia/Analgesia:** Because the obturator nerve supplies articular branches to the knee, it is often combined with femoral and sciatic nerve blocks to achieve total anesthesia for major knee surgeries.
3.  **Adductor Spasticity:** Used therapeutically to relieve painful adductor muscle spasms in patients with neurologic conditions (e.g., paraplegia, multiple sclerosis).

### Ultrasound-Guided Technique

Ultrasound has revolutionized the obturator nerve block, allowing for precise visualization of the interfascial planes where the nerve branches reside.

*   **Positioning:** Patient is supine with the leg slightly abducted and externally rotated (frog-leg position).
*   **Transducer:** High-frequency linear transducer.
*   **Placement:** Place the probe transversely on the medial thigh, approximately 1 to 2 cm distal to the inguinal crease.
*   **Identification:** Identify the three key adductor muscles layered on top of each other (Adductor Longus, Brevis, and Magnus). The nerve branches appear as slender, hyperechoic, fusiform structures residing in the fascial planes between these muscles.
*   **Needle Insertion:** In-plane approach from lateral to medial (or medial to lateral depending on ergonomics).
*   **Injection:** Deposit **8 to 10 mL** of local anesthetic into the fascial plane between the adductor longus and brevis (Anterior Branch) and another 8 to 10 mL between the adductor brevis and magnus (Posterior Branch). The goal is to hydrodissect the muscle layers apart.

### Landmark / Nerve Stimulator Technique

Before ultrasound, this technique relied on bony landmarks and electrical stimulation to find the nerve as it exits the obturator canal.

*   **Landmarks:** Identify the **Pubic Tubercle**. 
*   **Insertion Point:** Insert the needle **2 cm lateral and 2 cm caudal (inferior)** to the pubic tubercle.
*   **Needle Path:** 
    1. Advance the needle perpendicular to the skin until it contacts the inferior pubic ramus (bone).
    2. Withdraw slightly, then redirect the needle laterally and caudally to "walk off" the bone into the obturator canal.
*   **Endpoint:** Elicitation of a distinct motor response (twitching/contraction of the adductor muscles of the thigh) at a current of 0.2 to 0.5 mA. 
*   **Injection:** After negative aspiration, inject 10 to 15 mL of local anesthetic.

### Comparison of Block Techniques

| Feature | Ultrasound-Guided Approach | Landmark / Stimulator Approach |
| --- | --- | --- |
| **Site of Blockade** | Medial thigh (Distal to obturator canal) | Obturator canal (Proximal) |
| **Target Structure** | Fascial planes between Adductor muscles <br> (*Anterior & Posterior branches*) | Main trunk of Obturator nerve <br> (*Before it splits*) |
| **Volume of Local Anesthetic** | 8 - 10 mL per interfascial plane | 10 - 15 mL total |
| **Key Advantage** | Direct visualization of neurovascular structures; <br> Avoids vascular puncture | Blocks the nerve before it branches; <br> Requires less equipment |
| **Primary Challenge** | Identifying thin fascial planes in obese patients | Discomfort during bone contact; <br> Risk of intravascular injection |

### Important Clinical Pearls and Pitfalls

*   **The "3-in-1 Block" Myth:** Historically, it was taught that injecting a large volume of local anesthetic into the femoral canal while holding distal pressure (the 3-in-1 block) would force the drug cephalad to block the femoral, lateral femoral cutaneous, and obturator nerves simultaneously. Modern studies show that *the obturator nerve is rarely, if ever, successfully anesthetized using this technique*. A dedicated obturator block is required.
*   **Lumbar Plexus Block (Psoas Compartment Block):** This posterior approach to the lumbar plexus *does* reliably block the obturator nerve (along with the femoral and lateral femoral cutaneous nerves), but it carries a higher risk profile (retroperitoneal hematoma, epidural spread, renal injury) due to the depth of the injection.
*   **Vascular Proximity:** The obturator nerve travels with the obturator artery and vein. When using the landmark technique near the obturator canal, the risk of vascular puncture and subsequent hematoma or Local Anesthetic Systemic Toxicity (LAST) is significantly higher than with the ultrasound-guided distal approach. Always aspirate carefully prior to injection.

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

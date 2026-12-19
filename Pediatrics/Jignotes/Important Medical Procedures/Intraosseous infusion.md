---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 572
---

### Intraosseous Infusion

An intraosseous infusion (IO) is a life-saving, emergency procedure used to gain rapid vascular access when peripheral intravenous cannulation is difficult or impossible. The bone marrow cavity functions as a non-collapsible vascular space even in the setting of profound [[Postural Hypotension|hypotension]] or cardiopulmonary arrest. 

#### Indications
*   **Failed Intravenous Access:** Emergency situations (e.g., decompensated shock, [[cardiac arrest]], severe dehydration, [[Treatment of Epilepsies#Status Epilepticus|status epilepticus]]) where intravenous access cannot be achieved rapidly (typically after 3 attempts or 90 seconds).
*   **Fluid and Drug Administration:** Almost any medication that can be given via a central or peripheral vein can be safely infused into the bone marrow. This includes crystalloid solutions, colloids, blood products, hypertonic solutions, and resuscitation drugs (like [[epinephrine]]).

#### Contraindications
| Type | Conditions |
| :--- | :--- |
| **Absolute Contraindications** | - Fracture of the target bone (fluid will leak into the fracture site causing [[compartment syndrome]]).<br>- Ipsilateral fracture of a proximal long bone. |
| **Relative Contraindications** | - Overlying skin infection or [[cellulitis]] at the insertion site.<br>- [[Osteogenesis imperfecta]] or severe [[osteoporosis]] (high risk of iatrogenic fractures). |
*Note: Unhealthy skin conditions or loss of skin (e.g., severe [[burns]]) are generally **not** considered contraindications in life-threatening emergencies.*

#### Anatomical Sites for Insertion
> [!warning] Diagram Alert
> Illustration showing the anatomical landmarks for intraosseous needle insertion including the proximal tibia, distal tibia, and distal femur

1.  **Proximal Tibia (Preferred in infants and young children):** 
    *   Located on the flat anteromedial surface of the tibial shaft, approximately 1 to 2 cm below and medial to the tibial tuberosity.
2.  **Distal Tibia (Preferred in older children):** 
    *   Located at the junction of the medial malleolus and the shaft of the tibia.
3.  **Distal Femur:** 
    *   Located in the distal one-third of the femur, slightly superior to the femoral condyles.

#### Equipment Required
*   Appropriate size sterile gloves and antiseptic solution (e.g., povidone-iodine or chlorhexidine).
*   Local anesthetic (e.g., 1% [[lidocaine]]) for conscious patients.
*   Intraosseous needle (or a standard bone marrow needle).
*   5 mL and 20 mL syringes.
*   Normal saline flush.
*   Intravenous tubing, three-way stopcock, and adhesive tape or splint for securing.

#### Step-by-Step Procedure
1.  **Preparation:** Position the patient and support the chosen limb (e.g., place a rolled-up towel behind the knee for proximal tibial access). **Do not put your fingers behind the limb** directly in the path of the advancing needle.
2.  **Asepsis and Anesthesia:** Clean the site using an aseptic technique. If the child is conscious, infiltrate the skin and periosteum with 1% lidocaine and wait briefly for the anesthetic effect.
3.  **Needle Insertion:**
    *   Hold the intraosseous needle firmly in the dominant hand, using the index finger as a guard to prevent over-penetration.
    *   Insert the needle at a 90-degree angle to the bone surface (or angled 10–15 degrees away from the joint space to avoid the epiphyseal growth plate).
    *   Apply firm downward pressure using a twisting, to-and-fro or boring motion.
4.  **Entering the Marrow:** A sudden "give" or loss of resistance is felt as the needle passes through the bone cortex and enters the marrow cavity.
5.  **Securing and Flushing:** Remove the stylet. Connect a syringe and attempt to aspirate. Send any aspirated bone marrow for laboratory investigations (inform the lab it is marrow, not venous blood). Flush the needle with normal saline to clear the needle tip. 
6.  **Stabilization:** Connect the three-way stopcock and infusion tubing. Secure the needle firmly with tape and splint the limb to prevent dislodgement. 

#### Confirmation of Correct Placement
Proper placement in the bone marrow is indicated by:
*   A sudden loss of resistance ("give-away" sensation) during insertion.
*   The needle stands upright and is firmly fixed in the bone without support.
*   Successful aspiration of bone marrow blood into the syringe.
*   Free flow of the saline flush and infusion without resistance.
*   Absence of swelling or subcutaneous infiltration in the surrounding tissues during the flush.

#### Complications
While generally safe, prolonged use or improper technique can lead to severe complications:
*   **Extravasation / Subcutaneous infiltration:** Leads to severe swelling if the needle is misplaced or pierces the opposite cortex.
*   **Compartment syndrome:** Caused by fluid leaking into the surrounding muscle compartments.
*   **Infections Of Bone:** Infection of the bone, risk increases significantly if the needle is left in place for >24 hours.
*   **Tibial fracture or Epiphyseal trauma:** Damage to the growth plate causing future growth disturbances.
*   **[[Fat embolism]]:** Rare but potentially fatal complication where marrow fat enters the systemic circulation.
*   **Skin necrosis:** From extravasation of hyperosmolar fluids or vasoactive drugs (e.g., [[Dopamine Precursor - Levodopa|dopamine]], epinephrine).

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

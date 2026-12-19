---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 568
---

# Central venous cannulation

### Indications
The primary indications for central venous cannulation include:
*   **Inability to establish peripheral access:** When peripheral venous access is not feasible or fails.
*   **Administration of specific drugs and fluids:** Required for agents that must be administered centrally, such as vasopressors, hyperalimentation fluids (total parenteral nutrition), and certain contrast medications.
*   **Hemodynamic monitoring:** To measure and monitor central venous pressure (CVP).
*   **Extracorporeal therapies:** Providing vascular access for hemodialysis, plasmapheresis, or continuous renal replacement therapies.

### General Principles and Procedure
Regardless of the site chosen, the following principles apply to all central venous catheter procedures:
1.  **Asepsis:** Strict attention to aseptic techniques. Many centers utilize a **central line bundle** approach during insertion to improve adherence to asepsis and minimize the risk of central line infection.
2.  **Seldinger Technique:** Placement over a guidewire is standard. This technique involves placing a needle into the vessel, inserting an internal guidewire, removing the needle over the wire, dilating the track, and threading the cannula along the wire into the lumen. This minimizes trauma and hematoma formation and enhances successful cannulation.
3.  **Sedation:** Adequate sedation and [[analgesia]] should be administered to minimize patient movement during the procedure.
4.  **Tip Location:** Care must be taken to ensure the appropriate location of the catheter tip, avoiding high-risk sites such as the ventricles and the left atrium. The tip position must always be verified with a post-procedure chest radiograph.
5.  **Imaging Guidance:** Use of ultrasound guidance is highly recommended whenever available to increase success rates and decrease complications.
6.  **Bleeding Risk:** Avoid placement in the presence of an uncorrected bleeding diathesis or [[Clotting Factors|coagulopathy]], if possible. 
7.  **Monitoring:** Continuous monitoring of vital signs and oxygen saturation throughout the procedure.

*Note: For long-term therapy (e.g., chemotherapy or TPN), a subcutaneously tunneled line should be used. An alternative for intermittent therapy is a subcutaneously placed port (e.g., Portacath).*

### Choice of Cannulation Site
The preferred site of access depends heavily on the clinical indication and the patient's condition.

**Table: Preferred Choices for Placement of Central Line**

| Indication | First Choice | Second Choice |
| :--- | :--- | :--- |
| **Emergency airway management or cardiopulmonary resuscitation** | Femoral vein | Subclavian vein |
| **Long-term parenteral nutrition** | Subclavian vein | Internal jugular vein |
| **Acute hemodialysis or plasmapheresis** | Internal jugular vein | Femoral vein |
| **Coagulopathy** | Femoral vein | External jugular vein |
| **Other purposes (access for surgery or medications)** | Internal jugular vein | Femoral vein or Subclavian vein |

#### 1. Internal Jugular Vein
*   **Advantages:** Provides an excellent approach to the central circulation with a high success rate and minimal complications.
*   **Landmarks:** The junction of the sternal and clavicular heads of the sternocleidomastoid muscle, just anterior and lateral to the carotid artery. The needle is aimed towards the ipsilateral nipple.
*   **Complications:** Carotid artery puncture and [[pneumothorax]] are the most common complications. **Left-sided cannulation** carries a potential risk for injury to the thoracic duct and a higher risk for pneumothorax because the apex of the left lung is situated higher than the right lung. 

#### 2. Subclavian Vein
*   **Advantages:** This is the preferred site for patients with long-term catheter requirements due to a higher level of patient comfort and ease of catheter maintenance. In states of hypovolemia, the subclavian vein does not collapse as readily as other major vessels.
*   **Complications:** Major procedural complications include pneumothorax, subclavian artery puncture, and hemothorax. The chief long-term risk associated with this site is subclavian vein stenosis.

#### 3. Femoral Vein
*   **Advantages:** It is the most common site for central vein cannulation in emergencies because it is easily accessible and does not interfere with airway management or CPR. It is also a preferred site in patients with coagulopathy since the site is compressible. 
*   **Landmarks:** One fingerbreadth below the midpoint of the inguinal ligament, situated just medial to the femoral artery.
*   **Complications:** Main risks include arterial puncture, higher rates of infection compared to upper body sites, and rarely, [[deep vein thrombosis]] (which is more common with long-dwelling catheters in adolescents).

#### 4. External Jugular Vein
*   **Advantages:** The vein can be identified easily. Complications are minimal because of the superficial position of the vein, making it easy to compress the vein to prevent or control hemorrhage.

### Complications
Central venous access carries both immediate procedural risks and delayed risks:
*   **Mechanical/Procedural:** Pneumothorax, hemothorax, hydrothorax, [[air embolism]], catheter embolism, and brachial plexus injury. Cervical hematomas are common with jugular access; although bleeding is usually trivial, a large hematoma can cause occlusion of the airway.
*   **Infectious:** Central line-associated bloodstream infection is the most significant delayed risk. The risk of sepsis increases after 5–10 days of indwelling time, which is why some intensive care units have policies to routinely change temporary central lines. Infection usually mandates the removal of the line.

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

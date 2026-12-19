---
status: pending
tags: []
subject: Radiology
topic: Interventional Radiology
up: 212
---

# Seldinger Technique

# The Seldinger Technique in Interventional Radiology

The Seldinger technique is a fundamental and widely utilized method for the percutaneous introduction of a catheter into a blood vessel or other hollow organ. Introduced by Sven Ivar Seldinger in Stockholm in 1953, this technique revolutionized angiography and interventional radiology by replacing the more hazardous and less versatile direct needle puncture methods. It allows for the safe introduction of large catheters into palpable, superficial vessels through a much smaller initial needle puncture.

## Core Principle and Step-by-Step Procedure

The essence of the Seldinger technique relies on using a guide-wire to secure access to the vessel lumen, allowing the initial needle to be removed and replaced by a catheter. 

**Mnemonic to Remember the Steps:**
**N**o **W**orries, **N**ow **C**atheterize **W**ell!
1. **N**eedle inserted.
2. **W**ire passed through.
3. **N**eedle withdrawn.
4. **C**atheter passed over the wire.
5. **W**ire withdrawn.

**Detailed Procedural Steps:**
1. **Initial Puncture:** A specialized needle is inserted percutaneously into the target artery or vein. 
2. **Guide-Wire Insertion:** A flexible guide-wire is passed through the lumen of the needle and advanced safely into the vessel. 
3. **Needle Removal:** While holding the guide-wire securely in place to maintain vascular access, the needle is carefully withdrawn and removed. 
4. **Catheter Introduction:** A catheter (often with an inner dilator) is threaded over the guide-wire and advanced through the skin tract into the blood vessel. 
5. **Guide-Wire Removal:** The guide-wire is withdrawn, leaving the catheter securely positioned within the vessel lumen for the planned diagnostic or interventional procedure. 

## Pre-Procedural Preparation

Meticulous patient preparation is mandatory before attempting the Seldinger technique to minimize the risk of complications.

* **Consent and Baseline Status:** Informed consent must be obtained after discussing potential complications. A routine biochemical and hematological profile, particularly a clotting screen, is essential for patients with known liver disease or those on anticoagulation.
* **Medication Management:** Diabetic medications require adjustment. Metformin should be stopped for 48 hours post-procedure to prevent lactic acidosis in case of contrast-induced renal impairment, while other oral hypoglycemics are withheld on the morning of the procedure. Patients must be taken off anticoagulant drugs until their prothrombin time normalizes.
* **Patient Monitoring:** Continuous monitoring of oxygen saturation, blood pressure, respiratory rate, and heart rate (ECG) is required.
* **Aseptic Technique:** The patient is positioned supine on the angiographic table, the puncture site is exposed, and the skin is cleansed with a 0.5 to 1% chlorhexidine solution using a strict sterile technique. Local anesthetic is infiltrated into the skin and subcutaneous tissues prior to puncture.
* **Equipment Preparation:** All catheters and guide-wires must be flushed with heparinized saline prior to use to prevent thrombus formation.

## Common Access Sites

* **Common Femoral Artery (Most Common):** The standard retrograde approach involves puncturing the common femoral artery. It is absolutely critical to never puncture above the inguinal ligament, as it becomes impossible to compress the external iliac artery post-procedure, risking massive retroperitoneal hemorrhage.
* **Alternative Arterial Sites:** If femoral access is impossible due to severe peripheral vascular disease, occlusions, or extreme tortuosity, alternative access can be gained via the brachial, axillary, or radial arteries. Radial punctures are increasingly popular because the vessel is superficial and runs over a prominent bone, making post-procedure compression very easy.
* **Venous Access:** The technique is also used for venous access (e.g., for central venous catheters, transjugular intrahepatic portosystemic shunts, or IVC filters). Common access points include the internal jugular, common femoral, subclavian, or basilic veins. 

## Complications and Management

Despite its safety compared to surgical cut-downs, the Seldinger technique carries distinct risks.

| Complication Category | Specific Complications | Management and Prevention |
| --- | --- | --- |
| **Puncture Site Complications** | Hemorrhage, hematoma, false aneurysm (pulsating hematoma), arteriovenous (AV) fistula, local thrombosis, and nerve damage. | <ul><li>Use short-beveled, small needles and well-tapered catheters.</li><li>Apply firm manual pressure until all oozing stops.</li><li>False aneurysms can be treated by ultrasound-guided compression or direct thrombin injection.</li></ul> |
| **Systemic and Embolic Hazards** | Catheter clot embolus, cholesterol embolization, air embolus, septicemia, and vagal inhibition. | <ul><li>Administer systemic heparin (e.g., 3000 units) upon aortic catheterization to counter clot formation.</li><li>Always ensure syringes point downwards during injection to trap air bubbles and prevent fatal air emboli.</li></ul> |
| **Contrast Media Reactions** | Minor (sneezing, urticaria) to severe (hypotension, cardiopulmonary collapse, pulmonary edema, bronchospasm). | <ul><li>Ensure excellent pre-procedural hydration.</li><li>Promptly treat severe reactions with intravenous dexamethasone (10-20 mg), oxygen, and positive pressure ventilation.</li></ul> |

## Hemostasis and Closure Methods

Achieving absolute hemostasis after catheter removal is critical to prevent hematomas and pseudoaneurysms. 

* **Manual Compression:** The gold standard involves applying firm, direct manual pressure over the puncture site for at least 10 minutes, followed by strict bed rest.
* **Mechanical Clamp Devices:** Devices like the Femstop can be used to apply sustained, measurable mechanical pressure onto the puncture site.
* **Vascular Closure Devices (VCDs):** To improve patient comfort and reduce bed-rest time, specialized closure devices are frequently deployed over the guide-wire before it is completely removed:
  * *Angio-Seal:* Uses a resorbable collagen plug positioned on the outer vessel wall, anchored by an intra-arterial polymer footprint, and secured tightly with a slip knot.
  * *StarClose:* Utilizes an extraluminal Nitinol clip to directly pinch the arteriotomy closed without leaving any component inside the vessel lumen.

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

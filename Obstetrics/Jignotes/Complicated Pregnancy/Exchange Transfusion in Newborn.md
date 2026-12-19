---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Pregnancy
up: 163
---

# Exchange Transfusion in Newborn

### Delivery Room Preparation for Suspected Cases
When anticipating the birth of an infant affected by [[Hemolytic Disease of the Newborn]] (such as in an immunized Rh-negative mother), immediate and precise steps must be taken during delivery to prepare for a potential [[Neonatal Jaundice#Exchange Transfusion|exchange transfusion]]:

*   **Rapid Cord Clamping:** The umbilical cord must be clamped as quickly as possible. This minimizes the risk of even minute amounts of maternal antibodies crossing into the fetal circulation.
*   **Optimal Cord Length:** The obstetrician should purposely leave the umbilical cord long (approximately 15–20 cm). This provides essential vascular access for the neonatologist to perform the transfusion.
*   **Safe Blood Collection:** About 5 mL of cord blood (2 mL oxalated and 3 mL clotted) should be collected from the placental end of the cut cord. *Crucial technique:* The cord must **not** be squeezed during collection, to avoid contaminating the sample with Wharton’s jelly.

### Pre-Procedure Assessment and Execution
A successful exchange transfusion requires strict adherence to biochemical tracking and metabolic stabilization.

*   **Baseline Estimation:** The clinician must accurately estimate the hemoglobin concentration and [[Bilirubin|serum bilirubin]] levels immediately prior to the procedure to set a baseline, and then again after the transfusion to measure efficacy.
*   **Expert Supervision:** The entire procedure must be strictly supervised by an expert neonatal team due to the rapid shifts in hemodynamics and blood volume.
*   **Metabolic Correction:** Because donor blood is often citrated (which chelates calcium), 1 mL of 10% calcium gluconate must be administered during the transfusion to prevent tetany.

| Preparation Action | Primary Rationale |
| :--- | :--- |
| **Immediate cord clamping** | Prevents continued transfer of destructive Rh antibody |
| **Leaving 15-20 cm of cord** | Secures a viable vascular conduit for the umbilical catheter |
| **No squeezing during cord blood draw** | Prevents sample contamination with Wharton’s jelly |
| **Administering 10% calcium gluconate** | Prevents tetany by counteracting the effects of citrated donor blood |

### Post-Transfusion Care Protocol
The period immediately following an exchange transfusion is critical. The newborn is vulnerable to metabolic shifts and localized complications. Strict monitoring parameters must be initiated.

1.  **Thermoregulation:** The baby must be placed immediately under a radiant warmer to maintain a stable core body temperature.
2.  **Hemorrhage Watch:** The umbilicus must be inspected frequently for any evidence of bleeding or oozing at the catheter insertion site.
3.  **Bilirubin Surveillance:** Serum bilirubin must be estimated exactly 4 hours after the transfusion and repeated as clinically required. Occasionally, the level of [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] may remain elevated, necessitating the continuation of [[phototherapy]].
4.  **Glycemic Control:** The infusion of donor blood can trigger increased insulin secretion in the newborn. Consequently, the infant must be closely monitored for [[Hypoglycemia in neonate|hypoglycemia]] via blood glucose estimation every 4 hours post-transfusion.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise delivery room preparation, procedural actions, and 4-hourly post-transfusion monitoring protocol for a newborn undergoing exchange transfusion

### Post-Transfusion Monitoring Timeline

| Timeframe | Clinical Action | Pathophysiological Focus |
| :--- | :--- | :--- |
| **Continuous** | Nursing under radiant warmer | Prevention of hypothermia |
| **Continuous / Frequent** | Inspection of the umbilicus | Detection of vascular leakage / bleeding |
| **At 4 hours post-procedure** | Re-evaluate serum bilirubin | Assess need to continue phototherapy |
| **Every 4 hours** | Blood glucose estimation | Detect hypoglycemia driven by hyperinsulinemia |

### Easy-to-Remember Mnemonic
To easily recall the major components of post-transfusion care, remember the mnemonic **WARM BUG**:
*   **W** - **W**armer (radiant warmer is essential)
*   **A** - **A**ssess Bilirubin (at 4 hours)
*   **R** - **R**epeat Bilirubin checks as required
*   **M** - **M**onitor Glucose (every 4 hours)
*   **B** - **B**leeding checks frequently
*   **U** - **U**mbilicus inspection
*   **G** - **G**luconate (calcium gluconate prevents tetany during the procedure)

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

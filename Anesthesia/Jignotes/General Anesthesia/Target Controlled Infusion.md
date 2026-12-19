---
status: pending
tags: []
subject: Anesthesia
topic: General Anesthesia
up: 104
---

# Target Controlled Infusion

# Target Controlled Infusion (TCI) in General Anesthesia

## Concept and Definition
Target Controlled Infusion (TCI) is an advanced method of administering intravenous anesthetic agents using a computerized infusion pump. Instead of manually calculating and adjusting drip rates (e.g., mcg/kg/min), the clinician selects a desired target concentration of the drug, either in the blood plasma or at the effect site (the brain). The TCI system employs specialized software and hardware to continuously calculate and titrate the infusion rate based on built-in pharmacokinetic modeling to achieve and maintain that exact concentration. 

## Core Components of a TCI System
To accurately predict and achieve the target concentration, the TCI system requires three main elements:
1. **Hardware:** A microprocessor-controlled syringe pump that physically delivers the medication.
2. **Software (Pharmacokinetic Models):** TCI relies on complex mathematical algorithms, most commonly the *three-compartment pharmacokinetic model*, to predict how the drug distributes into various tissues, metabolizes, and is eliminated from the body.
3. **User Inputs:** The anesthesia provider must input specific patient variables to individualize the pharmacokinetic model. These typically include the patient's *age, weight, and the desired target concentration*.

## Mechanism of Action: How TCI Works
TCI systems simplify the complex pharmacokinetics of anesthetic drugs into a seamless delivery process:
* **Initial Bolus (Front-End Kinetics):** To achieve the target concentration rapidly, the TCI pump automatically calculates and delivers an initial loading dose (bolus) to fill the central compartment (plasma).
* **Maintenance Infusion:** Following the bolus, the pump continuously adjusts the infusion rate to replace the drug that is cleared by hepatic or renal metabolism, or redistributed to peripheral tissue compartments like muscle and fat.
* **Effect-Site vs. Plasma Targeting:** 
  * *Plasma Targeting:* The pump targets the drug concentration strictly within the blood.
  * *Effect-Site Targeting:* The pump accounts for the *biophase* (the time delay or hysteresis between plasma concentration changes and the actual clinical effect in the brain) to directly target the concentration at the receptors.
* **Offset and Recovery (Back-End Kinetics):** By utilizing the *Context-Sensitive Half-Time (CSHT)*—the time required for a 50% decrease in drug concentration after stopping a steady-state infusion—the TCI software can accurately predict how long it will take for the patient to wake up once the infusion is terminated.

## Drugs Commonly Administered via TCI
TCI is the cornerstone of modern *Total Intravenous Anesthesia (TIVA)*. 
* **Propofol:** Propofol is the most common induction and maintenance agent used in TCI. A widely recognized TCI device for propofol is the **Diprifusor**, which is extensively used globally but is currently not available in the United States. Typical target propofol concentrations for maintenance during cardiac surgery are 1.5 to 2.0 mcg/mL.
* **Opioids:** Short-acting opioids, particularly **Remifentanil** and **Alfentanil**, are frequently combined with propofol in TCI-enabled TIVA. Remifentanil is especially suited for TCI because its unique esterase metabolism ensures a rapid and predictable offset (short context-sensitive half-time) regardless of the infusion duration.

*Mnemonic to remember the ideal drugs for TIVA/TCI:* **PAR**
* **P**ropofol (Hypnotic)
* **A**lfentanil (Opioid analgesic)
* **R**emifentanil (Opioid analgesic)

## Advantages and Limitations of TCI

<table>
<tr>
<th><strong>Advantages</strong></th>
<th><strong>Limitations & Considerations</strong></th>
</tr>
<tr>
<td><ul><li><strong>Hemodynamic Stability:</strong> Prevents the peaks and troughs in drug concentration seen with manual bolusing, leading to smoother cardiovascular parameters.</li><br><li><strong>Rapid and Predictable Emergence:</strong> Because the pump avoids overdosing and factors in tissue redistribution, wake-up times are highly predictable, facilitating fast-track recovery (e.g., early extubation in cardiac surgery).</li><br><li><strong>Reduced Postoperative Nausea and Vomiting (PONV):</strong> TIVA utilizing TCI propofol is associated with significantly less PONV compared to volatile anesthetics, and often leaves patients with a feeling of euphoria.</li><br><li><strong>Ease of Use:</strong> The clinician simply dials the desired depth of anesthesia (concentration) rather than manually calculating and frequently adjusting complex infusion titration rates.</li></ul></td>
<td><ul><li><strong>Availability:</strong> Specific TCI devices, like the Diprifusor, are not approved for use in the United States.</li><br><li><strong>Requires Pharmacokinetic Knowledge:</strong> The clinician must be intimately familiar with the specific pharmacokinetic models utilized by the pump to ensure safe delivery.</li><br><li><strong>No Real-Time Concentration Feedback:</strong> Unlike volatile anesthetics where end-tidal concentrations can be measured breath-by-breath, TCI relies on calculated mathematical predictions, meaning true blood levels are not actively measured.</li><br><li><strong>Special Populations:</strong> Standard algorithms may incorrectly dose extreme outliers, such as the morbidly obese, requiring the careful use of scaled weights.</li></ul></td>
</tr>
</table>

## Clinical Considerations in Special Populations
* **Obesity:** The pharmacokinetics and volumes of distribution of propofol and remifentanil are altered in obese patients. If the TCI pump is programmed using the patient's Total Body Weight (TBW), it may result in substantial over-dosing and excessively high plasma concentrations. Therefore, alternative scaled weights—such as *Ideal Body Weight (IBW)*, *Lean Body Mass (LBM)*, or *Corrected Body Weight (CBW)*—are utilized in TCI algorithms to prevent excessive drug administration in this population.
* **Age:** Pharmacodynamic sensitivity and pharmacokinetic clearance change significantly with advancing age. TCI algorithms automatically incorporate the patient's age to accurately reduce the targeted dose for the elderly, maintaining safety and preventing delayed emergence.

## Target-Controlled Inhalational Anesthesia
While TCI typically refers to intravenous drug delivery, the concept has also been adapted for volatile anesthetics. Advanced anesthesia workstations equipped with electronically controlled vaporizers and flow valves can implement target-controlled inhalational anesthesia. 
* **Mechanism:** The clinician sets a target for the *end-tidal anesthetic agent* and the *end-tidal oxygen concentration*.
* **Benefit:** The system's proprietary algorithms automatically adjust fresh gas flows and vaporizer output to achieve the target, which minimizes the need for continuous manual adjustments and significantly reduces the consumption and waste of volatile anesthetic agents.
* **Status:** Similar to certain IV TCI devices, target-controlled inhalational systems are not currently approved by the U.S. Food and Drug Administration.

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

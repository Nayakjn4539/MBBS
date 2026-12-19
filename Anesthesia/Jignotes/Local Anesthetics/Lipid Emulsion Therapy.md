---
status: pending
tags: []
subject: Anesthesia
topic: Local Anesthetics
up: 132
---

# Lipid Emulsion Therapy

# Lipid Emulsion Therapy in Local Anesthetic Systemic Toxicity (LAST)

Lipid emulsion therapy, commonly referred to as **Lipid Rescue**, is a lifesaving, first-line intravenous treatment used to reverse severe cardiovascular and central nervous system complications resulting from Local Anesthetic Systemic Toxicity (LAST). It is a mandatory emergency therapeutic agent that must be immediately available in any clinical setting where regional anesthesia or large doses of local anesthetics are administered.

### Pathophysiology and Mechanism of Action
The exact mechanism of lipid emulsion therapy is continuously researched, but it is primarily understood through the **"Lipid Sink" Theory**. 

When an excessive dose of a lipophilic local anesthetic (such as bupivacaine or ropivacaine) inadvertently enters the systemic circulation, it avidly binds to sodium channels in the brain and myocardium, causing seizures, profound myocardial depression, and refractory arrhythmias. 
*   **The Lipid Sink:** By infusing a 20% lipid emulsion (like Intralipid) directly into the bloodstream, a new, highly lipid-rich intravascular compartment is created. 
*   **Extraction:** This lipid reservoir rapidly extracts the lipophilic local anesthetic molecules away from the aqueous plasma and highly perfused target organs (the heart and brain). 
*   **Recovery:** As the effective free concentration of the toxic drug drops, the cardiac sodium channels are freed, allowing the myocardium to recover its contractility and normal conduction.

*Exam Tip:* **Bupivacaine** is the most notorious agent for catastrophic LAST. It is highly lipid-soluble, highly protein-bound, and acts as a **"fast-in, slow-out"** drug on cardiac sodium channels. This makes bupivacaine-induced cardiac arrest exceptionally resistant to standard resuscitation, making early lipid rescue absolutely critical.

### ASRA Guidelines: Dosage and Administration Protocol
The American Society of Regional Anesthesia and Pain Medicine (ASRA) provides a strict checklist for administering 20% lipid emulsion during a LAST crisis. 

| Treatment Phase | Dosage & Administration | Clinical Rationale & Exam Notes |
| --- | --- | --- |
| **1. Initial Bolus** | <ul><li>Administer **1.5 mL/kg** of 20% lipid emulsion intravenously over 2 to 3 minutes.</li><br><li>*Note:* For adults weighing >70 kg, a flat **100 mL** bolus is typically used.</li></ul> | <ul><li>Initiate at the first sign of cardiovascular collapse or rapidly progressing CNS symptoms (e.g., seizures).</li><br><li>Quickly establishes the "lipid sink" in the plasma.</li></ul> |
| **2. Continuous Infusion** | <ul><li>Immediately follow the bolus with an infusion at **0.25 mL/kg/min**.</li></ul> | <ul><li>Maintains the lipid reservoir while the body metabolizes and clears the sequestered local anesthetic.</li></ul> |
| **3. Refractory Symptoms** | <ul><li>If cardiovascular stability is not restored, the initial bolus can be **repeated every 5 minutes**.</li><br><li>The continuous infusion rate may also be doubled.</li><br><li>Maximum total dose: **10 mL/kg**.</li></ul> | <ul><li>Do not abandon resuscitation early; recovery from bupivacaine toxicity can be extremely prolonged.</li><br><li>If lipid rescue completely fails, prepare for **Cardiopulmonary Bypass (CPB)**.</li></ul> |

### Critical Modifications to Standard ACLS
A heavily tested concept for medical students is how standard Advanced Cardiac Life Support (ACLS) must be altered during a LAST event. Because the heart is poisoned by a sodium-channel blocker, standard ACLS drugs can actually worsen the toxicity or lead to fatal outcomes. 

To remember the modifications, use the mnemonic **B-C-A-V-E** (Think: The heart is trapped in a *cave* of local anesthetics, so avoid these!):

*   **B - Beta-blockers:** Strictly **AVOID**. They further depress an already failing myocardium and worsen bradycardia and conduction blocks.
*   **C - Calcium channel blockers:** Strictly **AVOID**. They compound the negative inotropic effects of local anesthetics, leading to irreversible cardiovascular collapse.
*   **A - Antiarrhythmics (Lidocaine):** Strictly **AVOID**. Lidocaine is a local anesthetic! Giving it to treat ventricular arrhythmias during LAST will simply add to the total systemic toxicity. *Alternative:* Use **Amiodarone** as the primary agent for local anesthetic-induced ventricular arrhythmias.
*   **V - Vasopressin:** Strictly **AVOID**. 
*   **E - Epinephrine (Micro-doses only):** While epinephrine is used to support blood pressure, standard massive ACLS doses (1 mg) can cause severe, refractory arrhythmias in an already irritable heart. Use very small, incremental doses (**less than 1 mcg/kg**).

### Prophylaxis and Safe Practice
While lipid emulsion therapy is highly effective, it is not 100% foolproof and should never substitute for rigorous preventive measures. To minimize the risk of needing lipid rescue, always adhere to the following principles:
1.  **Fractionated Dosing:** Always inject local anesthetics in small, incremental 5 mL doses, pausing for 1 to 2 minutes between injections. Every dose is a test dose!
2.  **Aspiration:** Always aspirate the syringe prior to every injection to check for accidental intravascular placement.
3.  **Use Intravascular Markers:** Adding epinephrine (1:200,000) to the local anesthetic provides an early warning system. An accidental intravascular injection will produce a sudden tachycardia (heart rate increase) or hypertension, alerting you before a toxic dose is given.
4.  **Ultrasound Guidance:** Visualizing the needle tip and local anesthetic spread greatly reduces, but does not completely eliminate, the risk of intravascular injection.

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

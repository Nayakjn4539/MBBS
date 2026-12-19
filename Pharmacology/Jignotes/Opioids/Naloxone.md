---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 549
---

# Naloxone

**Overview & Mechanism of Action**
Naloxone is a pure, competitive opioid antagonist that blocks the effects of endogenously and exogenously administered opioids. 
* It binds to all three classical [[opioid receptors]] but possesses the highest affinity for the mu-opioid receptor ($\mu > \kappa \ge \delta$). 
* By displacing opioid agonists from the mu-opioid receptor, it rapidly reverses the physiological effects of opioids, most notably respiratory depression, [[sedation]], and [[analgesia]].
* It has virtually no pharmacological effect when administered alone to an individual who has not taken opioids, though it may cause [[hyperalgesia]] under conditions of stress or [[inflammation]].

**Pharmacokinetics**

| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Poor oral bioavailability (1-3%) due to extensive first-pass metabolism in the liver. Must be given parenterally or intranasally. |
| **Onset of Action** | Extremely rapid (within 1-2 minutes via IV route). |
| **Duration / Half-life** | Very short half-life of approximately 60 to 90 minutes. Overall duration of action is roughly 1 hour. |
| **Metabolism** | Metabolized extensively by the liver. |

*Clinical Pearl:* The duration of action of naloxone is significantly shorter than that of most abused opiates (like [[fentanyl]], [[methadone]], or [[morphine]]). Therefore, a patient may initially recover but slip back into life-threatening respiratory depression once the naloxone wears off.

**Therapeutic Indications**
1. **Acute Opioid Overdose:** It is the absolute drug of choice to reverse severe opioid toxicity. It rapidly restores breathing in patients experiencing opioid-induced respiratory failure.
2. **Neonatal Resuscitation:** Administered to reverse respiratory depression in newborns if the mother received [[opioid analgesics]] during labor (Note: contraindicated if the mother is suspected to be an opioid addict, as it will precipitate withdrawal in the neonate).
3. **Abuse-Deterrent Formulations:** Often combined in a fixed-dose tablet or film with [[buprenorphine]] for the maintenance treatment of opioid use disorder. When taken sublingually as prescribed, the naloxone remains largely unabsorbed. However, if the patient illicitly dissolves and injects the medication, the naloxone becomes 100% bioavailable, thereby blocking the euphoric "high" or triggering immediate withdrawal.

**Dosage and Administration**
* **Intravenous (IV) / Intramuscular (IM):** The standard adult dose is 0.4 to 0.8 mg IV, repeated every 2 to 3 minutes until respiration improves. In severe cases, doses up to 10 mg may be used. Due to its short half-life, multiple doses or a continuous intravenous infusion (e.g., 2.5 $\mu$g/kg/h) are often necessary.
* **Pediatric Dose:** Standard emergency dose is 10 $\mu$g/kg.
* **Community Use:** Available as an autoinjector and a nasal spray (4 mg or 8 mg formulations). The nasal inhaler is widely distributed for at-home emergency rescue by laypersons. 

> [!warning] Diagram Alert
> flowchart for the emergency management and sequential dosing of a suspected opioid overdose using naloxone

**Adverse Effects and Precautions**
* **Precipitated Withdrawal:** In patients who are physically dependent on opioids, administration immediately precipitates a severe opioid withdrawal syndrome (characterized by dysphoria, nausea, vomiting, muscle aches, rhinorrhea, lacrimation, and [[Sweating Mechanism|sweating]]).
* **Cardiovascular Complications:** Sudden reversal of opioid intoxication can lead to severe sympathetic overactivity, resulting in [[Systemic hypertension|hypertension]], [[tachycardia]], [[Hemodynamic Pulmonary Edema\|pulmonary edema]], and ventricular dysrhythmias.
* **Pain Rebound:** Reversing the analgesic effect of opioids will cause an abrupt return of severe pain and hyperalgesia in post-operative or trauma patients.

**Mnemonic to Remember Naloxone's Key Features:**
**N.A.L.O.X.O.N.E.**
* **N** - **N**o oral use (destroyed by extensive first-pass effect)
* **A** - **A**ntagonist at classical opioid receptors
* **L** - **L**ife-saving rescue for opioid overdose
* **O** - **O**utlasted by opioids (short half-life requires continuous monitoring)
* **X** - **X**-out (reverses) respiratory depression
* **O** - **O**pioid withdrawal precipitated in dependent patients
* **N** - **N**asal spray available for community and home use
* **E** - **E**mergency administration (IV, IM, SC, Intranasal)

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

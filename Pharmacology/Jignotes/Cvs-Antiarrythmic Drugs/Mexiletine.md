---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 598
---

# Mexiletine

**Mexiletine** is a Class IB antiarrhythmic drug that acts primarily as a sodium channel blocker. It is structurally and pharmacologically similar to [[lidocaine]] but has the distinct advantage of being highly effective when administered via the oral route. 

### Classification and Mechanism of Action
* **Class:** Class IB antiarrhythmic drug 
* **Target:** Blocks voltage-gated sodium channels predominantly in their closed or inactivated states.
* **Duration of Blockade:** Exhibits a very rapid onset and offset of block (recovery time < 1 second). 
* **Electrophysiological Effects:** 
  * Decreases the duration of the cardiac action potential by promoting early repolarization.
  * Causes minimal to no significant delay in depolarization.
  * Leaves the [[PR interval]] normal and typically does not prolong the [[QT interval]].
  * **Special Indication Mechanism:** Helps correct the aberrant late inward Na+ current seen in type 3 congenital Long QT syndrome (LQTS).

> [!warning] Diagram Alert
> normal cardiac action potential curve overlaid with a modified curve showing class Ib antiarrhythmics shortening the repolarization phase and decreasing action potential duration

### Pharmacokinetics
Mexiletine exhibits favorable pharmacokinetic properties that allow for reliable chronic oral dosing, circumventing the extensive first-pass metabolism that renders lidocaine ineffective orally.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Bioavailability** | High (>80%); well-absorbed after oral administration. |
| **Metabolism** | Extensive hepatic metabolism primarily via the CYP2D6 isoenzyme into inactive metabolites. It is inducible by drugs like [[phenytoin]]. |
| **Excretion** | Excreted mainly via the biliary route. |
| **Elimination Half-life** | 9 to 15 hours. |
| **Therapeutic Range** | 0.5 – 2 μg/mL. |

### Clinical Indications
* **Chronic Ventricular Arrhythmias:** Used orally for the long-term suppression of ventricular tachycardia and ventricular fibrillation.
* **Post-Myocardial Infarction:** Parenteral administration can be used as an alternative to lidocaine for sinister [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]] post-infarction (though it has not been shown to improve overall survival in high-risk patients).
* **Combination Therapy:** Often used in combination with amiodarone, Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine, or sotalol. This combination strategy can increase antiarrhythmic efficacy while allowing for dose reductions, thereby minimizing adverse effects.
* **Genetic Arrhythmias:** Suggested role in managing type 3 congenital Long QT syndrome.

### Adverse Effects
Mexiletine has a narrow therapeutic index. Its dose-related adverse effects are primarily divided into neurological and gastrointestinal categories.

* **Neurological Toxicity (Central Nervous System):** 
  * Tremor (most common early sign of toxicity)
  * Dizziness and confusion
  * Ataxia 
  * Blurred vision
* **Gastrointestinal Toxicity:** 
  * Nausea and vomiting (very common; can be mitigated by taking the drug with meals).

*Mnemonic to remember Mexiletine Adverse Effects:* **"MEXI"**
* **M** - Motor tremors & Muscle ataxia
* **E** - Emesis (Nausea/Vomiting)
* **X** - X-tra confusion & dizziness
* **I** - Impaired (blurred) vision

### Dosage and Administration
* **Oral Dosage:** 
  * Typically initiated at 400 mg.
  * Maintenance is usually 100–300 mg every 8 hours (q8h) or 150–200 mg three times a day (TDS). 
  * *Clinical Pearl:* Can be dosed every 12 hours (q12h) to improve patient compliance. Always administer with meals to reduce gastric irritation.
* **Intravenous Dosage:** 
  * 100–250 mg administered via IV bolus over 10 minutes.
  * Followed by a continuous infusion at 1 mg/min.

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

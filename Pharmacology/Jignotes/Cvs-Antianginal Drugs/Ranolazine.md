---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 611
---

# Ranolazine

### Classification
Ranolazine is a novel antianginal drug typically utilized as a second-line or adjunctive therapy in the management of chronic stable angina. 

### Mechanism of Action (MOA)
> [!warning] Diagram Alert
> flowchart showing ranolazine blocking late inward sodium current leading to decreased intracellular calcium overload and reduced myocardial oxygen demand

*   During myocardial ischemia, there is an abnormal increase in the late inward sodium current ($I_{Na}$).
*   **Blockade of $I_{Na}$:** Ranolazine selectively blocks this late inward sodium current in myocardial cells.
*   **Prevention of Sodium Accumulation:** This blockade prevents the intracellular accumulation of sodium ions ($Na^+$).
*   **Reduction of Calcium Overload:** Lower intracellular sodium reduces the activity of the sodium-calcium exchanger (NCX). Consequently, less [[calcium]] ($Ca^{2+}$) is brought into the cell, successfully preventing intracellular calcium overload.
*   **Decreased Oxygen Demand:** The reduction in intracellular calcium decreases myocardial wall tension (especially during diastole) and normalizes myocardial contraction, which directly decreases myocardial oxygen demand ($O_2$ demand).
*   **Hemodynamic Independence:** Unlike traditional antianginals, its action is completely independent of hemodynamic effects.

### Pharmacological Properties & Clinical Features

| Feature | Clinical Implication |
| :--- | :--- |
| **Hemodynamic Profile** | Has **no clinically significant effect** on heart rate or [[blood pressure]]. It does not induce [[Postural Hypotension\|hypotension]] or [[bradycardia]]. |
| **Metabolic Benefit** | Has been shown to improve glycemic control in patients with concurrent [[diabetes mellitus]]. |
| **Drug Compatibility** | Safe to be administered with phosphodiesterase-5 inhibitors (e.g., sildenafil used for [[erectile dysfunction]]), which is a major therapeutic advantage over organic nitrates. |

### Clinical Indications
*   **Chronic Stable Angina:** Recommended as an add-on or second-line treatment for patients whose [[angina pectoris]] is inadequately controlled by first-line agents (such as beta-blockers, [[calcium channel blockers]], or nitrates), or in patients who cannot tolerate these conventional drugs due to low blood pressure or low heart rate.
*   *Important Note:* It is **not indicated** for the treatment of an acute attack of angina (acute attacks require fast-acting agents like sublingual nitroglycerin).

### Adverse Effects
*   **Cardiovascular:** Prolongs the [[QT interval]] on an electrocardiogram (ECG). Caution is advised as it can theoretically increase the risk of [[cardiac arrhythmias]] such as Torsades de pointes. 
*   **Central Nervous System:** Dizziness, headache.
*   **Gastrointestinal:** Nausea, [[constipation]].

### Mnemonic
**Mnemonic to remember Ranolazine's high-yield facts: "RANO"**
*   **R** - **R**educes oxygen demand without altering heart rate or blood pressure
*   **A** - **A**dd-on therapy for stable angina
*   **N** - **N**a+ channel blocker (specifically blocks the late inward current)
*   **O** - pr**O**longs QT interval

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

---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 599
---

# Propafenone

### Classification
* Propafenone belongs to **Class IC** of the Vaughan Williams classification of **antiarrhythmic drugs**.
* It shares this class with other agents like **[[flecainide]]** and **encainide**.

### Mechanism of Action
* **Primary Action**: It acts as a potent **sodium channel blocker**. 
  * It binds preferentially to the **open state** of the **voltage-gated sodium channels** on the cardiac cell membrane.
  * It exhibits a very slow rate of recovery from the sodium channel block (duration > 10 seconds), which is the defining characteristic of Class IC agents.
* **Secondary Action**: Unlike flecainide, propafenone possesses clinically significant **beta-adrenergic blocking properties**.
* **Use-Dependent Blockade**: It binds poorly to the resting state of the channel but strongly to activated/inactivated states. Therefore, it blocks more effectively in rapidly firing cardiac fibers.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of class ic antiarrhythmic drugs on the cardiac action potential

### Electrophysiological Effects
| Parameter | Effect of Propafenone |
| :--- | :--- |
| **Phase 0 Depolarization** | **Maximum delay**; it markedly decreases conduction velocity in the cardiac tissue |
| **Phase 3 Repolarization** | Insignificant delay; minimal effect on **potassium channels** |
| **[[PR interval]]** | **Prolonged**; due to the blocked propagation of the **[[action potential]]** through the **AV node** |
| **[[QT interval]]** | **Normal**; it has no significant effect on the overall duration of repolarization |

### Therapeutic Indications
* **[[Atrial Fibrillation]] (AF)**: 
  * Used mainly for maintaining **sinus rhythm** in patients with paroxysmal or persistent AF.
  * Advocated as a "pill-in-the-pocket" strategy for the self-treatment of acute attacks of paroxysmal AF.
* **Paroxysmal Supraventricular Tachycardia (PSVT)**: Highly useful for the prophylaxis of PSVT that involves the **AV node** or an accessory pathway (e.g., **Wolff-Parkinson-White syndrome**).
* **Ventricular Arrhythmias**: Can be utilized to treat **ventricular extrasystoles (VES)** and **ventricular tachycardia (VT)**.

### Adverse Effects & Precautions
* **Proarrhythmic Effect**: Like other Class IC agents, propafenone has proarrhythmic potential and may paradoxically worsen some reentrant **ventricular tachycardias**.
* **Risk in [[Atrial Flutter]]**: Propafenone can slow the atrial rate just enough to allow 1:1 AV transmission, which can dangerously increase the ventricular rate. *Precaution*: It must always be combined with an **AV node blocking drug** (such as a separate beta-blocker or calcium channel blocker) in these patients.
* **Structural Heart Disease**: It should be avoided in patients with structural heart disease, previous **[[Myocardial Infarction)\|myocardial infarction]]**, or **[[Heart failure|congestive heart failure]]** due to the increased risk of mortality associated with Class IC drugs.

### Dosage
* **Standard Dose**: 150 mg twice daily (BD) to 300 mg thrice daily (TDS) administered orally.

*Mnemonic to remember Class IC Antiarrhythmics:*
"**C**an **F**ries **P**lease **E**veryone?"
* **C**lass I**C**
* **F**lecainide
* **P**ropafenone
* **E**ncainide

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

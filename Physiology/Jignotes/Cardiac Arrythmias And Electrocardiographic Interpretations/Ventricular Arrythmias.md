---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 283
---

# Ventricular Arrythmias

### Ventricular Arrhythmias

[[Ventricular Arrythmias#Ventricular Arrhythmias|Ventricular Arrhythmias]] originate in the ventricles below the Bundle of His. Because these abnormal impulses do not follow the normal [[conducting system of the heart]], they drastically alter the sequence of ventricular depolarization and repolarization, directly compromising [[cardiac output]] and posing a high risk for [[sudden cardiac death]].

#### 1. Ventricular Premature Beats (VPBs) / Premature Ventricular Contractions (PVCs)
A Premature Ventricular Contraction occurs when an ectopic focus in the ventricular myocardium discharges an impulse before the next expected normal beat from the Sinoatrial node (SA node).

**Etiology:**
*   Myocardial ischemia or Myocardial infarction
*   Mechanical irritation (e.g., calcified plaques)
*   Toxic irritation due to caffeine, [[nicotine]], or sympathomimetic drugs
*   Electrolyte imbalance (e.g., [[hypokalemia]])

**ECG Characteristics:**
*   **Prolonged QRS complex:** The impulse travels through the slow-conducting ventricular muscle fibers rather than the specialized, fast-conducting Purkinje system.
*   **High Voltage QRS complex:** The depolarization wave travels in one predominant direction across the ventricles. The electrical vectors do not neutralize each other as they normally would when both ventricles depolarize simultaneously.
*   **Inverted [[T wave]]:** Because the muscle depolarizes slowly, the first area to depolarize is also the first to repolarize, reversing the normal repolarization vector.
*   **Compensatory Pause:** The ectopic beat is followed by a prolonged delay before the next normal beat. The ventricular muscle is still in its refractory period when the next normal SA node impulse arrives, or the ectopic impulse conducts retrogradely and resets the SA node.

> **Mnemonic for PVC ECG Features:** **WHIC**
> **W**ide QRS
> **H**igh voltage QRS
> **I**nverted T wave
> **C**ompensatory pause

> [!warning] Diagram Alert
> ECG tracing showing a normal sinus rhythm interrupted by a wide, bizarre, high-voltage QRS complex with an inverted T wave, followed by a compensatory pause

#### 2. Ventricular Tachycardia (VT)
Ventricular Tachycardia is defined as a rapid sequence of ventricular contractions originating from an ectopic focus or a reentry circuit within the ventricles. 

**Pathophysiology & Clinical Significance:**
*   Often arises due to ischemic damage creating areas of slow conduction and promoting reentry mechanisms.
*   Severely curtails ventricular diastole, restricting ventricular filling time and dropping cardiac output dangerously low.
*   It is a medical emergency because it frequently degenerates into lethal Ventricular Fibrillation.

**Treatment:**
*   Antiarrhythmic drugs (e.g., amiodarone, [[lidocaine]]) to slow conduction or prolong the refractory period.
*   Synchronized electrical cardioversion if the patient is hemodynamically unstable.

#### 3. Ventricular Fibrillation (VFib)
Ventricular Fibrillation is the most lethal cardiac arrhythmia and is the most frequent cause of sudden death following an acute myocardial infarction. The ventricular muscle fibers contract in a totally irregular, rapid, and uncoordinated manner (often described visually as a "quivering bag of worms").

**Mechanism:**
*   Driven by multiple, chaotic circus movements or reentry circuits traveling simultaneously through the myocardium.
*   Frequently triggered when an extrasystole strikes during the **vulnerable period** of the cardiac cycle. This period coincides with the downslope of the T wave, a time when some myocardial fibers are repolarized and excitable while adjacent fibers remain in their refractory period.

**ECG Characteristics & Consequences:**
*   Highly irregular, bizarre, and continuously shifting low-voltage fluctuations.
*   Complete absence of recognizable P waves, QRS complexes, or T waves.
*   Cardiac output falls entirely to zero, leading to immediate loss of consciousness and death within minutes if not aborted.

> [!warning] Diagram Alert
> ECG tracing displaying chaotic, irregular, and shapeless baseline undulations typical of Ventricular Fibrillation

**Management:**
*   **Defibrillation:** A strong, high-voltage direct current applied through the chest. This shock simultaneously depolarizes the entire ventricular myocardium, plunging all fibers into absolute refractoriness at the same time. This halts the circus movements and allows the SA node to re-establish a normal sinus rhythm.
*   **[[Cardiopulmonary Resuscitation]] (CPR):** Must be initiated immediately to maintain minimal cerebral blood flow and coronary blood flow until a defibrillator is available.

#### 4. Long QT Syndrome (LQTS) and Torsades de Pointes
Long QT Syndrome represents a disorder of repolarization characterized by a prolonged [[QT interval]] on the ECG. It predisposes patients to highly dangerous ventricular arrhythmias.

**Etiologies:**
*   **Congenital Channelopathies:** Genetic mutations affecting potassium channels (delayed repolarization) or [[Ion channels and pores|sodium channels]] (prolonged depolarization).
*   **Acquired:** Induced by antiarrhythmic drugs, or electrolyte disturbances (e.g., [[hypocalcemia]], hypokalemia, [[hypomagnesemia]]).

**Torsades de Pointes:**
*   A highly specific form of polymorphic Ventricular Tachycardia that occurs in the setting of LQTS.
*   **ECG Feature:** The amplitude of the QRS complexes cyclically increases and decreases, giving the visual illusion that the complexes are "twisting" around the isoelectric line.
*   It can cause [[syncope]] and may self-terminate or deteriorate into Ventricular Fibrillation.

> [!warning] Diagram Alert
> ECG tracing showing a prolonged QT interval transforming into the shifting, twisting QRS pattern of Torsades de Pointes

**Management:**
*   Acute episodes: Intravenous [[magnesium sulfate]].
*   Chronic congenital management: Beta-adrenergic blockers and insertion of an Implantable Cardioverter-Defibrillator (ICD) to automatically shock the heart if lethal [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] arise.

### Comparison of Key Ventricular Tachyarrhythmias

| Feature | Ventricular Tachycardia | Ventricular Fibrillation |
| :--- | :--- | :--- |
| **Mechanism** | Single ectopic focus or distinct reentry circuit | Multiple, chaotic circus movements |
| **Pumping Effectiveness** | Greatly reduced but may temporarily sustain life | Zero; no blood is pumped |
| **ECG Presentation** | Wide, rapid, regular or slightly irregular QRS complexes | Undulating, completely chaotic baseline; no recognizable waves |
| **Primary Intervention**| Antiarrhythmic agents or Cardioversion | Immediate Defibrillation and [[Fertility Indicators\|CPR]] |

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

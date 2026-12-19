---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 589
---

# Class I Antiarrythmics

### Class I Antiarrhythmic Drugs

Class I antiarrhythmic drugs primarily act by blocking voltage-sensitive sodium channels on the myocardial cell membrane. They bind more rapidly to open or inactivated [[Ion channels and pores|sodium channels]] than to channels that are fully repolarized. This unique property is known as use dependence or state dependence, which enables these agents to preferentially block cells that are discharging at an abnormally high frequency without significantly interfering with the normal beating of the [[heart]]. Additionally, they reduce the rate of phase 4 depolarization in automatic pacemaker cells.

> [!warning] Diagram Alert
> subject of the cardiac action potential showing phases 0 through 4 and illustrating the specific site of action of Class Ia, Ib, and Ic antiarrhythmic drugs on phase 0 and phase 3

Based on their rate of recovery from the drug-induced block and their relative effects on repolarization and action potential duration, Class I antiarrhythmic drugs are further subdivided into three subclasses: **Ia**, **Ib**, and **Ic**.

*(Note: The following mnemonic is a standard medical education memory aid and is not explicitly found in the provided sources)* 
**Mnemonic for Class I Drugs:**
**D**ouble **Q**uarter **P**ounder, **L**ettuce **M**ayo, **F**ries **P**lease
*   **Class Ia:** **D**isopyramide, **Q**uinidine, **P**rocainamide
*   **Class Ib:** **L**idocaine, **M**exiletine (and Phenytoin)
*   **Class Ic:** **F**lecainide, **P**ropafenone

---

#### 1. Class Ia Antiarrhythmics
These drugs possess a moderate affinity for the open state of sodium channels and exhibit an intermediate rate of recovery from block (1 to 10 seconds). 

*   **Mechanism of Action:** They delay repolarization and increase the action potential duration by concurrently blocking potassium channels. On an electrocardiogram (ECG), this manifests as a prolonged [[QT interval]].
*   **Key Drugs:** Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine, [[Procainamide]], and [[Disopyramide]].
*   **Therapeutic Uses:** Indicated for both atrial and [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]], including the prevention of recurrent paroxysmal atrial fibrillation triggered by vagal overactivity.
*   **Adverse Effects:**
    *   **Quinidine:** Associated with cinchonism (characterized by [[tinnitus]], headache, dizziness, and blurred vision), diarrhea, and profound [[Postural Hypotension|hypotension]] due to alpha-adrenergic receptor blockade. Crucially, it can provoke torsades de pointes due to its QT prolongation effect.
    *   **Procainamide:** Long-term use can induce a reversible [[systemic lupus erythematosus]] (SLE)-like syndrome and [[agranulocytosis]].
    *   **Disopyramide:** Exerts prominent anticholinergic effects, leading to dry mouth, [[urinary retention]], and exacerbation of [[glaucoma]]. It also has a significant negative inotropic effect, making it dangerous for patients with [[heart failure]].

#### 2. Class Ib Antiarrhythmics
These agents have a mild blocking effect, preferentially binding to the closed/inactivated state of sodium channels with a very rapid rate of recovery (<1 second).

*   **Mechanism of Action:** They uniquely shorten repolarization and decrease the overall action potential duration. They have minimal effects on normal myocardial cells but are highly effective in treating rapidly depolarizing or ischemic tissue. 
*   **Key Drugs:** [[Lidocaine]] (given intravenously due to extensive first-pass metabolism), [[Mexiletine]] (oral), and [[Phenytoin]].
*   **Therapeutic Uses:** Primarily used for the acute treatment of ventricular tachycardia and ventricular fibrillation, especially in the setting of myocardial ischemia or [[Myocardial Infarction)|myocardial infarction]]. Lidocaine or Phenytoin is also highly effective for ventricular arrhythmias induced by digitalis toxicity. *They do not markedly slow conduction and have little to no efficacy in atrial or atrioventricular (AV) junction arrhythmias*.
*   **Adverse Effects:**
    *   **Lidocaine:** Primarily causes dose-dependent CNS toxicity; [[nystagmus]] is the earliest clinical sign, which can rapidly progress to paresthesia, tremors, drowsiness, hallucinations, and [[seizures]].

#### 3. Class Ic Antiarrhythmics
These drugs exhibit the most potent blockade of the open state of sodium channels with a very slow rate of recovery (>10 seconds).

*   **Mechanism of Action:** They markedly slow conduction velocity across the heart without significantly affecting repolarization or action potential duration. On the electrocardiogram, this is seen as a prolonged [[PR interval]] and a broadened QRS complex.
*   **Key Drugs:** [[Flecainide]] and [[Propafenone]].
*   **Therapeutic Uses:** Effective for chronic treatment to prevent paroxysmal supraventricular tachycardia (PSVT) and [[atrial fibrillation]]. They are also the drugs of choice for managing Wolff-Parkinson-White syndrome (WPW) because they powerfully depress conduction in accessory pathways.
*   **Adverse Effects:** They possess significant proarrhythmic potential. Because of the high risk of fatal arrhythmias, these drugs are strictly contraindicated in patients with underlying structural heart disease or a history of myocardial infarction. 

---

### Summary Comparison of Class I Antiarrhythmics

| Feature | Class Ia Antiarrhythmics | Class Ib Antiarrhythmics | Class Ic Antiarrhythmics |
| :--- | :--- | :--- | :--- |
| **Na+ Channel Block** | Moderate | Mild | Marked (Strongest) |
| **Rate of Recovery** | Intermediate (1 - 10 sec) | Rapid (< 1 sec) | Slow (> 10 sec) |
| **Action Potential Duration** | Increased (Prolonged) | Decreased (Shortened) | Unchanged |
| **ECG Changes** | Prolonged QT interval | No significant change | Prolonged PR interval, Broadened QRS complex |
| **Primary Indication** | Atrial & Ventricular arrhythmias | Ventricular arrhythmias (post-MI) | Refractory arrhythmias, Wolff-Parkinson-White syndrome |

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

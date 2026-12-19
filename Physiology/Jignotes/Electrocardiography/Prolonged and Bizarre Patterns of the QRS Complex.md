---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 262
---

# Prolonged and Bizarre Patterns of the QRS Complex

### Prolonged and Bizarre Patterns of the QRS Complex (Bundle Branch Blocks)

The QRS complex on an electrocardiogram (ECG) represents the rapid and simultaneous depolarization of both ventricles. Whenever the conduction of the cardiac impulse is delayed or disrupted, the duration of the QRS complex is prolonged, and its morphological pattern becomes bizarre and deformed. 

#### Pathophysiology of Bundle Branch Blocks
Normally, the lateral walls of the two ventricles depolarize at almost the exact same instant because the left bundle branch and right bundle branch of the Purkinje system transmit the cardiac impulse simultaneously. 
*   **Interrupted Conduction:** If one of the major bundle branches is blocked, the cardiac impulse passes normally down the intact side first.
*   **Muscle-to-Muscle Spread:** After activating the normal ventricle, the excitation sweeps back through the ordinary ventricular muscle tissue to activate the blocked side.
*   **Prolongation:** Because impulse conduction through regular [[cardiac muscle]] is much slower than through the specialized Purkinje fibers, the depolarization process takes significantly longer, resulting in a greatly prolonged and deformed QRS complex.
*   **Ventricular Rate:** Despite the conduction delay within the ventricles, the overall ventricular rate remains normal.

> [!warning] Diagram Alert
> ECG tracing showing a normal QRS complex side-by-side with a greatly prolonged and deformed QRS complex typical of a bundle branch block

#### Loss of Neutralization and Axis Deviation
In a healthy heart, the nearly simultaneous depolarization of both ventricles means that their generated electrical potentials mostly neutralize each other. 
*   In a bundle branch block, this synchronous depolarization does not occur.
*   The failure of these potentials to neutralize each other leads to a pronounced axis deviation on the ECG.

#### Types of Bundle Branch Blocks
*   **Left Bundle Branch Block (LBBB):** The cardiac impulse spreads through the right ventricle first, and then slowly travels to the left ventricle. This condition is characterized by a greatly prolonged QRS complex and a marked left axis deviation.
*   **Right Bundle Branch Block (RBBB):** The impulse activates the left ventricle normally but must detour through slow muscle tissue to reach the right ventricle. 

#### Fascicular Blocks (Hemiblocks)
The left bundle branch further divides into an anterior and a posterior fascicle. Conduction blocks can occur selectively in these smaller branches, a condition known as a fascicular block or hemiblock.
*   **Left Anterior Hemiblock:** Blockage of the anterior fascicle produces an abnormal left axis deviation.
*   **Left Posterior Hemiblock:** Blockage of the posterior fascicle produces an abnormal right axis deviation.
*   **Combinations:** It is not uncommon for a patient to present with combinations of branch and fascicular blocks, such as a bifascicular block or trifascicular block.

> **Mnemonic for Hemiblock Axis Deviations:** 
> **LAL** = **L**eft **A**nterior hemiblock leads to **L**eft axis deviation.
> **LPR** = **L**eft **P**osterior hemiblock leads to **R**ight axis deviation.

#### Other Causes of Bizarre QRS Patterns
Aside from classical bundle branch blocks, other cardiac pathologies can lead to abnormal, prolonged, and bizarre QRS complexes:
*   **Myocardial Infarction (Old):** Local loss of cardiac muscle and localized points of signal conduction block can cause very bizarre QRS patterns, such as the appearance of especially prominent Q waves.
*   **Voltage Changes:** These localized blocks and muscle losses can also lead to decreased overall voltage in the ECG trace alongside the QRS prolongation.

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

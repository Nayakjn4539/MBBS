---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 216
---

# Syncope
Syncope is a brief, sudden loss of consciousness accompanied by a loss of postural tone, followed by rapid and spontaneous recovery. It is caused principally by insufficient cerebral blood flow. This critical drop in cerebral perfusion typically occurs when the mean arterial pressure falls below 60 mm Hg. 

The etiologies of syncope in the context of cardiovascular physiology can be broadly divided into two major categories: cardiogenic and non-cardiogenic.

### Cardiogenic Syncope
Cardiogenic syncope originates directly from structural or electrical abnormalities of the [[heart]]. 

*   **[[Cardiac arrhythmias]]**: Rhythm disturbances drastically reduce [[cardiac output]] and fail to maintain adequate brain perfusion.
    *   Examples include sinus arrest and complete heart block (also known as third-degree AV block).
    *   **[[Stokes-Adams syndrome]]**: A specific type of syncope resulting from a sudden, transient episode of complete heart block. 
*   **[[Aortic stenosis]]**: Narrowing of the aortic valve limits the ability of the left ventricle to increase cardiac output to meet demands (such as during exercise), leading to exertion-induced syncope.
*   **Myocardial infarction**: The severely compromised pumping ability of the damaged myocardium rapidly drops systemic perfusion.

> **Mnemonic for Cardiogenic Syncope Causes:** Remember **MAC**
> *   **M**yocardial infarction
> *   **A**rrhythmias (e.g., Stokes-Adams syndrome, complete heart block)
> *   **C**onstricted valve (Aortic stenosis)

### Non-Cardiogenic Syncope
Non-cardiogenic syncope stems from systemic, neurologic, or reflex abnormalities rather than primary structural heart disease. 

> **Mnemonic for Non-Cardiogenic Syncope Causes:** Remember **CAMP**
> *   **C**arotid sinus syncope
> *   **A**utonomic / Vasovagal reflex
> *   **M**etabolic causes
> *   **P**ostural (Orthostatic)

*   **[[Adverse events following immnunization\|Vasovagal syncope]] (Neurocardiogenic Syncope)**: Occurs due to a vasovagal reflex that causes sudden [[Postural Hypotension|hypotension]] and [[bradycardia]]. It is frequently triggered by prolonged upright posture. 
    *   *Pathophysiology*: Prolonged standing results in the pooling of blood in the lower extremities and a diminished intracardiac blood volume. The drop in blood volume is initially sensed by carotid sinus baroreceptors, which attempt to trigger autonomic signals to increase heart rate and myocardial contractility. However, pressure receptors in the wall of the left ventricle respond abnormally by sending signals that trigger paradoxical bradycardia and decreased contractility. This sudden marked hypotension leads to lightheadedness and a brief episode of loss of consciousness.
*   **Postural syncope (Orthostatic)**: Induced by rapid transitions to an upright position where blood pools in the lower extremities, leading to inadequate [[venous return]] and failure of normal autonomic compensation.
*   **Carotid sinus syncope**: Caused by hypersensitivity of the carotid sinus, leading to an inappropriate reflex bradycardia and vasodilation when pressure is applied to the neck.
*   **Metabolic syncope**: Episodes driven by altered blood chemistry, most notably hyperventilation (which drives out CO2, causing cerebral vasoconstriction) and [[Hypoglycemia in neonate|hypoglycemia]] (depriving the brain of glucose).

> [!warning] Diagram Alert
> flowchart showing the pathophysiological mechanism of vasovagal syncope from prolonged standing to paradoxical bradycardia and loss of consciousness

### Treatment and Management of Neurogenic/Vasovagal Syncope
The management of reflex-mediated syncope centers around expanding circulating volume and blunting the inappropriate autonomic reflex. 

*   **Lifestyle & Dietary Modifications**:
    *   Avoid triggers and ensure adequate hydration to prevent dehydration.
    *   Increase dietary salt intake to expand intravascular [[Blood Volume Measurement|blood volume]].
*   **Pharmacotherapy**:
    *   **[[Mineralocorticoids]]**: Administered to promote renal sodium and water retention, expanding blood volume.
    *   **Beta-adrenoceptor antagonists**: Used to blunt the initial paradoxical sympathetic surge that triggers the abnormal reflex.
    *   **[[Disopyramide]]**: An antiarrhythmic sodium channel blocker that helps stabilize the myocardium and prevent the reflex.
*   **Device Therapy**:
    *   **Cardiac pacemakers**: Implanted in severe, refractory cases to stabilize the heart rate during episodes that normally trigger profound bradycardia.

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

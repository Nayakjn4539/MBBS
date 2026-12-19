---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 277
---

# Paroxysmal Tachycardia

### Overview of Paroxysmal Tachycardia

Paroxysmal tachycardia refers to a sudden, rapid, and regular heartbeat that begins and ends abruptly. It is typically caused by a sudden discharge from an ectopic focus (a group of cells firing faster than the sinoatrial node) or by a circus movement establishing a reentry loop that overrides the normal cardiac pacemaker. Because of the rapid rhythm, the irritable focus takes over as the pacemaker of the heart.

Episodes can last from a few seconds to many hours, and they are generally subdivided based on their anatomical site of origin:
1. **Paroxysmal Atrial Tachycardia** (PAT)
2. **Paroxysmal AV Nodal Tachycardia** (also known as Junctional Tachycardia)
3. **Paroxysmal Ventricular Tachycardia** (PVT)

*Note: Because atrial and AV nodal tachycardias are often clinically indistinguishable on a standard Electrocardiogram (ECG), they are collectively referred to as Paroxysmal Supraventricular Tachycardia (PSVT).*

> [!warning] Diagram Alert
> A standard ECG strip comparing normal sinus rhythm with the sudden onset of a narrow-complex supraventricular tachycardia and a wide-complex ventricular tachycardia

---

### Paroxysmal Supraventricular Tachycardia (PSVT)

This umbrella term encompasses both atrial and AV nodal paroxysmal tachycardias. In PSVT, the impulse often circles a reentry loop that includes atrial and AV junctional tissue. 

#### 1. Paroxysmal Atrial Tachycardia
*   **Origin:** Ectopic foci within the atria.
*   **Heart Rate:** The atrial impulse rate reaches up to 150–200 beats per minute (bpm).
*   **AV Conduction:** Often features a 1:1 atrioventricular ratio (every atrial impulse reaches the ventricles).
*   **ECG Findings:** 
    *   An abnormally shaped [[P wave]] appears before each QRS complex.
    *   The [[PR interval]] may be altered (shortened in conditions like Wolf-Parkinson-White syndrome, where an aberrant Bundle of Kent bypasses the AV node).
    *   The QRS complex is usually normal and narrow because ventricular activation proceeds over the normal His-Purkinje system.

#### 2. Paroxysmal AV Nodal (Junctional) Tachycardia
*   **Origin:** Ectopic focus or reentry circuit located in the AV node or AV junctional tissues.
*   **ECG Findings:**
    *   The P wave is frequently entirely missing or inverted because atrial depolarization occurs simultaneously with or slightly after ventricular depolarization, burying the P wave inside the QRS complex.
    *   The QRS complex is normal and narrow, identical to that in atrial tachycardia.

---

### Paroxysmal Ventricular Tachycardia (PVT)

PVT is a much more serious and potentially lethal cardiac arrhythmia originating from an ectopic focus within the ventricles. 

*   **Pathophysiology:** It is typically driven by a circus movement within the ventricular muscle. It rarely occurs unless there is considerable ischemic damage to the myocardium.
*   **ECG Findings:**
    *   Displays a series of rapid, regular ventricular depolarizations without any normal beats interspersed.
    *   Repeated wide, bizarre, slurred, or notched QRS complexes (duration > 0.12 seconds).
    *   P waves are generally not observed (they are either buried or dissociated from the ventricular rhythm).
    *   Looks like a continuous run of ventricular premature beats (ventricular extrasystoles).
*   **Clinical Significance:** PVT drastically reduces [[cardiac output]] due to decreased ventricular filling time. It is highly ominous because it frequently deteriorates into ventricular fibrillation—a chaotic, uncoordinated quivering of the ventricles that halts blood pumping and leads to [[sudden cardiac death]] if not immediately treated.
*   **Variant:** Torsades de pointes is a specific form of PVT characterized by a polymorphic QRS morphology that twists around the isoelectric baseline. It is often associated with [[hypokalemia]], [[bradycardia]], and Long QT syndrome.

---

### Differentiating PSVT from PVT

The critical clinical distinction is between supraventricular and ventricular origins, as PVT requires immediate, aggressive intervention. Aside from QRS width on a standard Electrocardiogram, a His bundle electrogram (HBE) is definitively diagnostic.

| Feature | Paroxysmal Supraventricular Tachycardia (PSVT) | Paroxysmal Ventricular Tachycardia (PVT) |
| :--- | :--- | :--- |
| **Origin of Impulse** | Above the Bundle of His (Atria or AV node) | Below the Bundle of His (Ventricles) |
| **QRS Complex** | Narrow and normal configuration | Wide, bizarre, and slurred |
| **P Waves** | Abnormal shape or buried in QRS | Dissociated from QRS or buried |
| **His Bundle Deflection (H wave)** | **Present** (impulse travels through His bundle) | **Absent** (impulse originates below His bundle) |
| **Clinical Severity** | Usually benign, though can cause palpitations | Highly ominous; precursor to ventricular fibrillation |

> **Mnemonic for QRS Width in Tachycardias:**
> **SVT** is **S**uper **V**ery **T**hin (Narrow QRS, normal pathway).
> **PVT** is **P**retty **V**ery **T**hick (Wide QRS, abnormal muscle-to-muscle pathway).

---

### Physiological Basis of Treatment

Management of these arrhythmias aims to slow conduction, depress ectopic automaticity, or disrupt reentry pathways.

1.  **Pharmacological Therapy (Antiarrhythmic Drugs):**
    *   **Na+ Channel Blockers** (e.g., Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine, [[Lidocaine]]): Shorten refractoriness or slow conduction to extinguish the reentry loop.
    *   **K+ Channel Blockers** (e.g., Amiodarone, Sotalol): Prolong refractoriness, delaying the ability of the tissue to conduct the next abnormal beat.
    *   **Ca2+ Channel Blockers** (e.g., Verapamil, Diltiazem) & **Beta-Blockers** (e.g., Propranolol): Specifically slow the SA node pacemaker and AV node conduction, making them highly effective for terminating PSVT.
2.  **Electrical Intervention:**
    *   **Electrical Cardioversion / Defibrillation:** Used in emergencies (especially in PVT) to simultaneously push all ventricular muscle into an Refractory Period, terminating the circus movement and allowing the SA node to resume pacemaking.
    *   **Implantable Cardioverter-Defibrillator (ICD):** Surgically placed in patients with a history of PVT to automatically detect and shock the heart back to normal rhythm.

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

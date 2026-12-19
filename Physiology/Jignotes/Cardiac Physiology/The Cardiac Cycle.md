---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 159
---

# The Cardiac Cycle

### Definition and Duration
The Cardiac cycle is defined as the succession of coordinated electrical and mechanical events that take place from the beginning of one heartbeat to the next. 

*   **Duration:** At a normal Heart rate of 75 beats/minute, the duration of one complete Cardiac cycle is 0.8 seconds (60 seconds / 75). 
*   **Heart Rate Variations:** During tachycardia (e.g., during exercise), the duration of both Systole and Diastole decreases to maintain [[Cardiac output]], but the reduction in the duration of Diastole is much greater than that of Systole.

> [!warning] Diagram Alert
> wiggers diagram showing pressure volume ecg and phonocardiogram changes during the cardiac cycle

### Phases of the Cardiac Cycle
The Cardiac cycle is broadly divided into Systole (contraction and emptying) and Diastole (relaxation and filling), which are further subdivided into specific physiological phases. 

*Mnemonic to remember the sequence of phases:* **A**ll **I**ntelligent **R**esidents **R**eally **I**nvestigate **R**apid **D**iseases
(**A**trial systole, **I**sovolumetric contraction, **R**apid ejection, **R**educed ejection, **I**sovolumetric relaxation, **R**apid filling, **D**iastasis)

#### 1. Atrial Systole
*   **Event:** This is the last rapid filling phase of ventricular Diastole. The atria contract to pump the remaining blood into the ventricles, contributing to the final portion of ventricular filling.
*   **Valves:** Atrioventricular valves (mitral and tricuspid) are open; Semilunar valves (aortic and pulmonary) are closed.
*   **ECG Correlation:** Follows the P wave (atrial depolarization).
*   **JVP Correlation:** Coincides with the prominent 'a' wave of the [[Jugular Venous Pulse]].
*   **Heart Sound:** Corresponds to the Fourth heart sound (S4), which is usually heard in pathological states.

#### 2. Isovolumetric Contraction (IVC)
*   **Event:** Ventricular contraction begins, causing the intraventricular pressure to drastically increase above atrial pressure. Because the Semilunar valves have not yet opened, the ventricles contract as closed chambers, and ventricular volume remains constant.
*   **Valves:** All valves (AV and Semilunar) are closed. The closure of the Atrioventricular valves marks the beginning of this phase.
*   **ECG Correlation:** Coincides with the QRS complex (ventricular depolarization).
*   **JVP Correlation:** Coincides with the 'c' wave, caused by the bulging of the AV valves into the atria due to rising ventricular pressure.
*   **Heart Sound:** Produces the First heart sound (S1) due to the sudden closure of the AV valves.

#### 3. Rapid Ejection Phase
*   **Event:** Once the intraventricular pressure exceeds the pressure in the great vessels (e.g., left ventricular pressure > 80 mmHg for the aorta), the Semilunar valves are pushed open. Blood is rapidly ejected from the ventricles into the aorta and pulmonary artery.
*   **Valves:** Atrioventricular valves are closed; Semilunar valves are open.
*   **Volume:** Ventricular volume decreases sharply.

#### 4. Reduced (Slow) Ejection Phase
*   **Event:** As the ventricles begin to repolarize and relax, the rate of blood ejection slows down before the pressure drops completely.
*   **Valves:** Semilunar valves remain open.
*   **ECG Correlation:** Occurs just before the T wave.

#### 5. Isovolumetric Relaxation (IVR)
*   **Event:** The ventricles relax completely. As ventricular pressure falls below the pressure in the aorta and pulmonary artery, blood attempts to flow back, which snaps the Semilunar valves closed. The ventricles relax as closed chambers, meaning pressure drops rapidly but volume stays the same.
*   **Valves:** All valves are closed.
*   **ECG Correlation:** Follows the T wave (ventricular repolarization).
*   **Heart Sound:** The closure of the Semilunar valves produces the Second heart sound (S2).

#### 6. First Rapid Filling Phase
*   **Event:** When ventricular pressure drops below atrial pressure, the Atrioventricular valves open. Blood that had accumulated in the atria during ventricular systole rushes rapidly into the ventricles.
*   **Valves:** Atrioventricular valves open; Semilunar valves are closed.
*   **JVP Correlation:** Corresponds to the downslope of the 'v' wave.
*   **Heart Sound:** The rapid rush of blood into the ventricles can produce the Third heart sound (S3).

#### 7. Diastasis (Slow Filling)
*   **Event:** The slow, continuous phase of ventricular filling. Blood returning from the systemic and pulmonary veins flows directly through the open atria into the ventricles.
*   **Valves:** Atrioventricular valves are open; Semilunar valves closed.

### Ventricular Volumes and Pressures

> [!warning] Diagram Alert
> pressure volume loop of the left ventricle

The mechanical effectiveness of the Cardiac cycle is frequently evaluated by measuring specific ventricular volumes:

| Parameter | Definition | Normal Range |
| :--- | :--- | :--- |
| **End-diastolic volume (EDV)** | The volume of blood in the ventricle at the end of diastole (just before systole). | 110-130 ml |
| **End-systolic volume (ESV)** | The volume of blood remaining in the ventricle at the end of systole. | 40-60 ml |
| **Stroke volume (SV)** | The amount of blood ejected by the ventricle per beat. Calculated as: $SV = EDV - ESV$. | 50-70 ml |
| **Ejection fraction (EF)** | The percentage of the EDV that is ejected with each beat. Formula: $(SV/EDV) * 100$. It is an important index for left ventricular contractility. | 50-65% |

### Jugular Venous Pulse (JVP) Waves
Changes in the right atrial pressure are reflected in the internal jugular vein as the Jugular Venous Pulse. It consists of three positive waves:
1.  **'a' wave:** Produced by Atrial systole. *Pathological correlation:* A prominent 'a' wave is seen in conditions like tricuspid stenosis or pulmonary stenosis; an absent 'a' wave indicates atrial fibrillation; and a "cannon 'a' wave" is seen in complete heart block.
2.  **'c' wave:** Produced during Isovolumetric contraction due to the bulging of the tricuspid valve back into the right atrium.
3.  **'v' wave:** Produced by atrial filling ([[Venous return]]) against a closed tricuspid valve during ventricular systole.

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

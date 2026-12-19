---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 279
---

# Electrical Defibrillation

### Definition and Core Principle

Electrical Defibrillation is a life-saving therapeutic intervention used to terminate lethal [[cardiac arrhythmias]], most notably ventricular fibrillation and pulseless paroxysmal ventricular tachycardia. The core principle involves passing a strong, high-voltage electrical current through the ventricular myocardium for a fraction of a second. This intense shock simultaneously stimulates essentially all parts of the ventricles, throwing the entire cardiac muscle mass into a state of simultaneous refractoriness. 

### Mechanism of Defibrillation

During ventricular fibrillation, the heart resembles a quivering "bag of worms" due to multiple, chaotic re-entrant wave fronts (a chain reaction of impulses) that prevent coordinated ventricular contraction. Electrical Defibrillation halts this chaotic activity through the following sequence:

1. **Mass Depolarization:** A high-voltage direct current is delivered to the heart, penetrating most of the cardiac muscle fibers.
2. **Simultaneous Refractoriness:** All [[Action Potential|action potentials]] stop because the entire myocardium is forced into an Refractory Period at the same time.
3. **Electrical Quiescence:** The heart remains completely quiescent (flatlined) for approximately 3 to 5 seconds.
4. **Pacemaker Reset:** Following the pause, the sinus node (or another natural pacemaker) recovers and typically begins to fire again, taking over to restore a normal sinus rhythm.

*Note: If the original re-entrant focus or underlying ischemic trigger that initiated the fibrillation remains intensely active, the heart may immediately revert to ventricular fibrillation.*

> [!warning] Diagram Alert
> mechanism of electrical defibrillation showing chaotic fibrillatory waves resetting to a flatline followed by normal sinus rhythm

### Waveform Types

Defibrillators utilize different electrical waveforms to deliver the shock, which greatly impacts the required energy and potential tissue damage.

| Waveform Type | Characteristics | Clinical Impact |
| :--- | :--- | :--- |
| **Monophasic Waveform** | Delivers the electrical current in only one direction through the heart. | Requires higher energy levels; carries a greater risk for skin burns and myocardial damage. |
| **Biphasic Waveform** | Alternates the direction of the current pulse through the heart during the shock. | Substantially reduces the electrical energy needed for successful defibrillation; significantly decreases the risk of cardiac damage and [[burns]]. Standard in modern devices. |

### Delivery Methods

Electrical Defibrillation can be delivered externally or internally, depending on the clinical setting:

* **External Defibrillation:** Typically performed during a cardiac arrest code. Large electrodes (or paddles) are placed on the chest wall. A large electrical capacitor is charged to several thousand volts and discharged for a few thousandths of a second through the chest wall to reach the heart.
* **Internal (Direct) Defibrillation:** Performed during open-heart surgery. Electrodes are applied directly to the two sides of the heart. Because the chest wall is bypassed, much lower voltage (typically around 1000 volts of direct current) is required to stop the fibrillation.

### Implantable Cardioverter-Defibrillator (ICD)

For patients identified as having a high risk for ventricular fibrillation or [[sudden cardiac death]], an Implantable Cardioverter-Defibrillator (ICD) provides continuous, automated rhythm monitoring and intervention.

* **Placement:** The device is usually implanted subcutaneously in the left subclavicular region of the chest wall. 
* **Leads and Sensors:** Electrode wires are typically passed through the venous system and lodged in the right ventricle (and sometimes the right atrium). 
* **Function:** The ICD continuously monitors the electrocardiogram. If a lethal arrhythmia is detected, the internal defibrillation coil delivers a localized, strong electrical current directly to the ventricles to revert the rhythm.
* **Subcutaneous ICDs:** Advanced devices now allow for completely subcutaneous placement outside the rib cage, avoiding the need to thread wires directly into the cardiac chambers.

> [!warning] Diagram Alert
> placement of implantable cardioverter-defibrillator device and its leads in the heart

### Mnemonic for the Mechanism of Defibrillation

To remember how a defibrillator works, think of the acronym **RESET**:
* **R**efractoriness is induced simultaneously in all fibers.
* **E**lectrical current (high voltage) is applied.
* **S**tops all chaotic action potentials.
* **E**ntire syncytium becomes totally quiescent for 3-5 seconds.
* **T**akes over: The sinus node takes over as the normal pacemaker.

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

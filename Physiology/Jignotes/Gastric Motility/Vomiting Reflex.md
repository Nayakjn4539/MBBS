---
status: pending
tags: []
subject: Physiology
topic: Gastric Motility
up: 685
---

# Vomiting Reflex

### Definition and Associated Features
Vomiting is a protective reflex mechanism by which the upper [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] forcefully expels its contents to the exterior in response to excessive irritation, overdistension, or overexcitability. 

Before the actual vomiting act begins, the process is typically preceded by a prodromal phase. This phase is characterized by an intense feeling of nausea, [[tachycardia]], [[Sweating Mechanism|sweating]], pallor, dizziness, and pupillary dilatation. It is also strongly associated with the mechanical act of retching.

### Central Integrating Centers
The vomiting reflex is centrally coordinated by two distinct but highly interconnected regions in the brainstem:

1. **Vomiting center**: 
   * This is a diffuse, scattered group of neurons located within the reticular formation of the medulla oblongata.
   * It serves as the primary integrating center that orchestrates the complex sequence of motor impulses required for the physical act of vomiting.
2. **Chemoreceptor trigger zone (CTZ)**: 
   * Located in the area postrema on the lateral walls of the fourth ventricle, near the obex.
   * As one of the circumventricular organs, the CTZ lies outside the Blood-Brain Barrier. 
   * It functions as a direct chemical sensor that detects circulating emetic substances, toxins, Functional Organization Of The Human Body And Control Of Internal Environment (e.g., during pregnancy), and drugs (such as apomorphine, [[morphine]], digitalis derivatives, and chemotherapeutic agents).
   * Stimulation of the CTZ relays secondary signals to the vomiting center to initiate the reflex.

> [!warning] Diagram Alert
> flow chart detailing the afferent inputs, central integrating centers, and efferent motor pathways of the vomiting reflex

### Afferent Inputs (Sensory Pathways)
The vomiting center receives powerful sensory stimuli from multiple sources to initiate the reflex:
* **Gastrointestinal Receptors**: Irritation or distension of the [[pharynx]], esophagus, stomach, and upper portions of the small intestine send signals via vagal and sympathetic afferent nerve fibers.
* **Vestibular nuclei**: Overstimulation of the labyrinth in the inner ear transmits signals via the CTZ, primarily responsible for [[motion sickness]].
* **Higher Brain Centers**: The [[limbic system]] and cerebral cortex can trigger vomiting in response to strong emotions, distressing sights, or anticipation of pain.
* **Peripheral Pain Receptors**: Severe pain, such as a painful injury to the genitourinary tract, can reflexively induce vomiting.

### Efferent Motor Pathways
Once the vomiting center is adequately stimulated, motor commands are dispatched via specific nerve pathways to execute the physical expulsion:
* **Upper GI Tract & Pharynx**: Motor impulses travel through cranial nerves V (Trigeminal), VII (Facial), IX (Glossopharyngeal), X (Vagus), and XII (Hypoglossal).
* **Lower GI Tract**: Signals are carried via vagal and sympathetic nerves.
* **Abdomen & Diaphragm**: Spinal nerves transmit impulses to the diaphragm and abdominal muscles.

> **Mnemonic for Cranial Nerves of the Vomiting Act:**
> **T**he **F**ood **G**oes **V**ery **H**igh 
> (**T**rigeminal [V], **F**acial [VII], **G**lossopharyngeal [IX], **V**agus [X], **H**ypoglossal [XII])

### Sequence of Events: The Vomiting Act
The physical act of vomiting is a highly coordinated, rigid sequence of physiologic events:

1. **Reverse peristalsis**: The process initiates with reverse peristaltic contractions starting from the middle of the jejunum. This rapidly sweeps the contents of the upper intestine and [[Parts of GI System|duodenum]] backward toward the stomach.
2. **Sphincter Relaxation**: The pyloric sphincter completely relaxes, allowing the intestinal chyme to enter the stomach.
3. **Deep Inspiration**: The individual reflexively takes a deep breath, and the breath is held in mid-inspiration.
4. **Airway Protection**: 
   * The hyoid bone and [[larynx]] are raised, which mechanically pulls the [[upper esophageal sphincter]] open.
   * The glottis snaps completely shut to prevent the fatal aspiration of vomitus into the [[trachea]] and lungs.
   * The soft palate is lifted to effectively close off the posterior nares (preventing vomitus from entering the nasal cavity).
5. **Pressure Generation**: A forceful, simultaneous downward contraction of the diaphragm and inward contraction of the abdominal wall muscles occurs. This violently squeezes the stomach between the diaphragm and the abdominal wall, drastically elevating the intragastric pressure.
6. **Expulsion**: Finally, the [[lower esophageal sphincter]] and the body of the esophagus undergo complete relaxation, allowing the sudden high pressure to eject the gastric contents violently upward through the esophagus and out of the mouth.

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

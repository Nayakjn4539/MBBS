---
status: pending
tags: []
subject: Physiology
topic: Vestibular Apparatus
up: 1316
---

# Vertigo

### Definition and Overview
Vertigo is defined as the illusion of motion—usually a sensation of rotation—when no actual physical rotation is occurring. It is a prominent symptom indicative of a disorder within the [[inner ear]] or the vestibular system, especially when a labyrinth becomes inflamed or otherwise dysfunctional. 

### Classification and Etiology of Vertigo
Depending on the anatomical site of the lesion or the physiological trigger, vertigo can be classified into four primary categories:

1. **Physiological Vertigo**:
   * Occurs when a healthy vestibular system is subjected to unfamiliar or intense stimuli.
   * **Example**: [[Motion sickness]], which arises when conflicting sensory information is fed into the vestibular system and other sensory systems (e.g., visual and proprioceptive mismatch). While mild forms are purely physiological, severe motion sickness is considered pathological.
2. **Benign Paroxysmal Positional Vertigo (BPPV)**:
   * The most common vestibular disorder, typically occurring in the elderly.
   * It is triggered by assuming a particular position of the head, such as rolling over in bed or bending over.
3. **Peripheral Vertigo (Labyrinthine Vertigo)**:
   * Caused by diseases directly affecting the vestibular apparatus.
   * **Examples**: Ménière disease, labyrinthitis.
4. **Central Positional Vertigo**:
   * Originates from lesions or pathology within the [[central nervous system]].
   * **Causes**: Lesions of the eighth cranial nerve or vertebrovascular insufficiency.

### Major Vertigo Syndromes

#### Benign Paroxysmal Positional Vertigo (BPPV)
* **Pathophysiology**: Otoconia (calcium carbonate crystals) detach from the otolith membrane of the [[utricle]] and become abnormally lodged within the canal or cupula of a semicircular canal. When the head changes position relative to gravity, these dislodged crystals cause abnormal deflections of the hair cells, sending false rotational signals to the brain.
* **Clinical Presentation**: Brief, intense episodes of vertigo completely dependent on specific head movements.
* **Treatment**: Often resolved safely and effectively using canalith repositioning maneuvers. These involve simple, slow movements of the head designed to guide the otoconia out of the [[semicircular canals]] and back into the vestibule.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of otoconia displacement in BPPV and the resulting abnormal stimulation of hair cells in the semicircular canal

#### Ménière Disease
* **Pathophysiology**: An abnormality of the inner ear characterized by fluid retention and imbalances within the membranous labyrinth.
* **Clinical Presentation**: Sudden, recurring episodes that typically last for several hours. 
* *Mnemonic for the clinical presentation of Ménière Disease*: **HATS**
  * **H**earing loss (often fluctuating)
  * **A**ural fullness (a sensation of severe pressure or pain in the affected ear)
  * **T**innitus (ringing in the ear)
  * **S**pinning (severe dizziness or vertigo)
* **Treatment**: There is currently no definitive cure. Management focuses on controlling the fluid volume to prevent attacks:
  * **Dietary modifications**: Strict low-salt diet, and absolute avoidance of caffeine and alcohol.
  * **Pharmacological intervention**: Diuretics or vestibulosuppressants to manage symptoms.

### Summary of Key Vestibular Disorders
| Feature | Benign Paroxysmal Positional Vertigo (BPPV) | Ménière Disease | Motion Sickness | Central Vertigo |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Cause** | Dislodged otoconia in the semicircular canal | Fluid imbalance/retention in the inner ear | Sensory conflict (vestibular system vs. vision) | Central nervous system lesion or vertebrovascular insufficiency |
| **Symptom Duration** | Brief (seconds to minutes) triggered by head movement | Hours (sudden, severe, and recurring) | Correlates with the duration of motion exposure | Variable, often constant |
| **Associated Hearing Loss** | No | Yes (fluctuating) | No | Rare |
| **Treatment Approach** | Canalith repositioning maneuvers | Low-salt diet, limit caffeine and alcohol, medications | Avoidance of trigger, vestibular adaptation | Treat underlying CNS pathology |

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

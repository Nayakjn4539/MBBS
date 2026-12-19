---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 375
---

# Stages of Anaesthesia

# Stages of General Anaesthesia 

General anaesthetics cause an irregularly descending depression of the [[central nervous system]]. The higher cognitive functions are lost first, while the vital centers located in the medulla oblongata are paralysed last as the depth of anaesthesia increases. These sequential stages were originally defined by Arthur Guedel in 1920 using ether anaesthesia.

> [!warning] Diagram Alert
> Flowchart illustrating the progressive descending CNS depression across Guedel's 4 stages of anesthesia, correlated with physiological markers like respiration rate, pupil size, and reflex activity

### **Mnemonic to remember the stages:**
> **A** **D**og **S**aw **M**ice
> * **A**nalgesia (Stage I)
> * **D**elirium / Excitement (Stage II)
> * **S**urgical Anaesthesia (Stage III)
> * **M**edullary Paralysis (Stage IV)

---

### I. Stage of Analgesia (Stage I)
* This stage starts from the beginning of the inhalation of the anesthetic up to the loss of consciousness.
* Pain sensation is progressively abolished, which results from the interference with sensory transmission in the spinothalamic tract.
* The patient remains conscious, can converse, and feels a dream-like state, but progresses towards drowsiness.
* Amnesia and reduced awareness of pain occur by the end of this stage as the patient approaches the next level.
* Both reflexes and respiration remain completely normal during this phase.

### II. Stage of Delirium / Stage of Excitement (Stage II)
* Extends from the loss of consciousness to the beginning of regular respiration and surgical anesthesia.
* Characterized by apparent excitement, where the patient displays delirium, shouting, struggling, and potentially combative behavior.
* A rise and irregularity in [[blood pressure]] and respiration are observed, and the patient may exhibit breath-holding.
* Increased [[muscle tone]] leads to tightly closed jaws and an elevated risk of laryngospasm.
* Heart rate increases and pupils dilate due to marked sympathetic stimulation.
* *Clinical Note:* To shorten or completely eliminate this undesirable and potentially dangerous stage, rapid-acting intravenous agents are given before inhalation anesthesia is administered.

### III. Stage of Surgical Anaesthesia (Stage III)
* Extends from the onset of regular, spontaneous breathing to the complete cessation of spontaneous breathing.
* This is the ideal stage for conducting surgery, characterized by a gradual loss of muscle tone and reflexes as the central nervous system undergoes further depression.
* It is further divided into 4 specific planes to carefully gauge depth:
  1. **Plane 1**: Characterized by roving eyeballs; this plane ends when the eyes become fixed.
  2. **Plane 2**: Marked by the progressive loss of corneal reflexes and laryngeal reflexes.
  3. **Plane 3**: The pupil starts dilating significantly, and the light reflex is eventually lost.
  4. **Plane 4**: Exhibits intercostal paralysis leading to shallow abdominal respiration and a fully dilated pupil.
* As anesthesia progresses to deeper planes, blood pressure falls, heart rate increases, and thoracic respiration visually lags behind abdominal respiration.

### IV. Stage of Medullary Paralysis (Stage IV)
* This stage is a sign of extreme overdose and toxicity.
* Represents severe depression of the vasomotor center and respiratory center located in the medulla.
* Characterized by complete cessation of breathing and eventual circulatory failure.
* The patient presents with widely dilated pupils, completely flabby skeletal muscles, and a thready or imperceptible pulse alongside very low blood pressure.
* Without immediate cessation of the anesthetic and rapid resuscitative support, it progresses to death.

---

### **Summary of Stages**

| **Stage** | **Name** | **Key Characteristics** | **Status of Consciousness** |
| :--- | :--- | :--- | :--- |
| **Stage I** | Stage of Analgesia | Loss of pain sensation, normal reflexes/respiration | Conscious to drowsy |
| **Stage II** | Stage of Delirium | Excitement, irregular breathing, high risk of laryngospasm | Unconscious |
| **Stage III** | Stage of Surgical Anaesthesia | Regular respiration, loss of reflexes, muscle relaxation | Unconscious (4 planes) |
| **Stage IV** | Stage of Medullary Paralysis | Respiratory and circulatory failure, severe depression | Deep coma / Dying |

*Clinical application note:* These classic, demarcated stages were originally defined for older agents like General Anaesthetics which had a slow onset. With the use of modern intravenous anesthetics and multi-drug regimens, the stages merge rapidly, masking the distinct transitions historically observed.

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

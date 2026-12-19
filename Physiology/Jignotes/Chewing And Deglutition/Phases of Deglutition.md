---
status: pending
tags: []
subject: Physiology
topic: Chewing And Deglutition
up: 676
---
# Phases of Deglutition

### [[Deglutition]] (Swallowing)

Deglutition is the physiological process of transferring a Bolus of food from the [[Oral Cavity]] to the Stomach. It is a rigidly ordered sequence of events that begins voluntarily but is completed via involuntary reflex mechanisms.

#### Phases of Deglutition
The swallowing process is broadly divided into three major stages based on the anatomical region the Bolus is traversing:

**1. Oral Phase (Buccal Phase)**
*   **Nature:** Completely voluntary.
*   **Mechanism:** 
    *   The [[Tongue]] separates a Bolus of food from the remaining foodstuff in the mouth.
    *   The tip of the Tongue presses against the Hard Palate, followed sequentially by the body of the tongue.
    *   This coordinated rolling action pushes the food backward in the Oral Cavity and forces the Bolus into the [[Pharynx]].

**2. Pharyngeal Phase**
*   **Nature:** Involuntary reflex.
*   **Trigger:** Initiated when the Bolus touches receptors near the pharyngeal opening.
*   **Sequential Events:**
    *   The Tongue thrusts up and back to prevent food from re-entering the mouth.
    *   The [[Nasopharynx]] is closed tightly to prevent regurgitation into the nasal cavity.
    *   The [[Larynx]] is elevated (moves forward and upward against the [[Epiglottis]]) and the Vocal Cords pull together to close the laryngeal opening, protecting the respiratory passage.
    *   Respiration is temporarily arrested, a phenomenon known as Deglutition Apnea.
    *   The [[Upper Esophageal Sphincter]] opens to allow food entry.
    *   A wave of involuntary contraction in the pharyngeal muscles sweeps the material into the Esophagus.

**3. Esophageal Phase**
*   **Nature:** Involuntary.
*   **Primary [[Peristalsis]]:** A peristaltic ring contraction forms directly behind the Bolus and sweeps down the Esophagus at a velocity of approximately 3–5 cm/s.
*   **Transit Time:** It takes about 10 seconds for the food bolus to pass through the entire esophagus. In the upright position, liquids and semisolid foods often fall rapidly by gravity to the lower esophagus ahead of the peristaltic wave.
*   **Secondary Peristalsis:** If the primary peristaltic wave is ineffective and food material is left behind in the esophagus, a secondary peristaltic wave is reflexively initiated to clear the remaining contents.

---

#### Neurological Control: The Deglutition Reflex
Although initiated voluntarily, swallowing rapidly becomes an autonomic reflex driven by cranial nerves and brainstem centers. 

> [!warning] Diagram Alert
> Flowchart showing the reflex arc of deglutition from pharyngeal receptors to the swallowing center in the medulla, and efferent pathways to the pharyngeal and esophageal musculature

| Reflex Arc Component | Anatomical Structures / Nerves Involved |
| :--- | :--- |
| **Sensory (Afferent) Limbs** | [[Trigeminal Nerve]] (CN V), [[Glossopharyngeal Nerve]] (CN IX), and Vagus Nerve (CN X). Stimulated by touch receptors in the pharynx. |
| **Integration Center** | The Swallowing Center located in the medulla and lower pons. Specifically integrates in the Nucleus of the Tractus Solitarius and Nucleus Ambiguus. |
| **Motor (Efferent) Limbs** | Trigeminal Nerve (CN V), [[Facial Nerve]] (CN VII), Glossopharyngeal Nerve (CN IX), Vagus Nerve (CN X), and [[Hypoglossal Nerve]] (CN XII) innervate the pharyngeal musculature, tongue, and upper esophagus. |

> **Mnemonic for the Cranial Nerves of Swallowing:** 
> **"5, 7, 9, 10, 12 make the bolus delve!"**
> *(CN V, VII, IX, X, XII all participate in the motor and sensory coordination of deglutition).*

---

#### Applied Physiology & Clinical Correlates

*   **Choking & Aspiration:** Because the laryngeal opening is closed by the vocal cords pulling together and the Larynx moving against the Epiglottis during swallowing, it is highly dangerous to speak or cough while eating. Speaking or coughing keeps the laryngeal outlet open, creating a high risk of food particles entering the respiratory passage and causing severe choking or respiratory arrest.
*   **[[Achalasia Cardia]]:** A condition translating to "failure to relax". When the Bolus reaches the distal esophagus, the [[Lower Esophageal Sphincter]] (LES) normally relaxes. In Achalasia, the resting tone of the LES is abnormally high, and it fails to relax completely during deglutition. This leads to massive esophageal dilation and food accumulation.
*   **Loss of Swallowing Reflex:** Paralysis of the 9th or 10th cranial nerves (often due to medullary lesions) or anesthesia of the pharynx can abolish the Deglutition Reflex, leading to food aspiration into the trachea or regurgitation into the nose.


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

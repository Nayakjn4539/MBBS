---
status: pending
tags: []
subject: Physiology
topic: Chewing And Deglutition
up: 675
---

# Deglutition

### **Deglutition (Swallowing)**

Deglutition is a rigidly ordered sequence of reflex events that propel a food bolus from the mouth to the stomach while inhibiting respiration to protect the airway. The process relies heavily on both voluntary actions and involuntary reflex arcs coordinated by the [[central nervous system]].

> [!warning] Diagram Alert
> Sequence of anatomical events during the oral, pharyngeal, and esophageal phases of swallowing

#### **Stages of Deglutition**
Swallowing is physiologically divided into three distinct phases based on the anatomical location of the bolus.

| Stage | Control | Key Anatomical Events |
| :--- | :--- | :--- |
| **Oral phase** (Buccal phase) | Voluntary | The [[tongue]] separates a bolus from the foodstuff and presses against the hard palate to push the food backward into the [[pharynx]]. |
| **Pharyngeal phase** | Involuntary | The bolus is rapidly pushed through the pharynx while the airway is sealed off. |
| **Esophageal phase** | Involuntary | [[Peristalsis]] propels the food down the esophagus and into the stomach. |

---

#### **Detailed Mechanics of the Phases**

**1. Oral Phase**
*   It is initiated when the tongue isolates a bolus of food.
*   The tip of the tongue presses against the hard palate, followed by the body of the tongue pressing upward.
*   This action forces the food bolus backward into the pharynx.
*   Once the food touches the receptors at the pharyngeal opening, the involuntary swallowing reflex is triggered.

**2. Pharyngeal Phase**
*   The primary objective is to propel the bolus into the esophagus without letting it enter the respiratory passage.
*   **Airway Protection:**
    *   The soft palate is pulled upward, closing off the [[nasopharynx]] to prevent food from refluxing into the nasal cavity.
    *   The vocal cords are pulled together (approximated).
    *   The [[larynx]] moves forward and upward against the [[epiglottis]], effectively sealing the laryngeal opening.
*   **Food Propulsion:**
    *   The [[upper esophageal sphincter]] (UES) opens/relaxes.
    *   The pharyngeal muscles contract sequentially, pushing the food into the esophagus.
*   **Deglutition Apnea:** Respiration is temporarily arrested during this phase to prevent aspiration.

**3. Esophageal Phase**
*   **Primary peristalsis:** A continuation of the pharyngeal contraction wave that sweeps down the esophagus. It travels at a rate of 3–5 cm/s, allowing the food bolus to reach the stomach in approximately 10 seconds.
*   **Secondary peristalsis:** If the primary wave is ineffective and food remains lodged, a secondary peristaltic wave is initiated to clear the esophagus.
*   The [[lower esophageal sphincter]] (LES) relaxes to allow the bolus to enter the stomach.

---

#### **The Deglutition Reflex Arc**

The involuntary phases of swallowing are rigidly controlled by a specific neural reflex arc located in the brainstem. 

*   **Receptors:** Located around the pharyngeal opening.
*   **Afferent Pathway:** Impulses travel via the [[Trigeminal nerve]] (CN V), [[Glossopharyngeal nerve]] (CN IX), and Vagus nerve (CN X).
*   **Control Centers:** The swallowing center comprises the nucleus tractus solitarius and the nucleus ambiguus located in the medulla.
*   **Efferent Pathway:** Motor impulses are transmitted via the Trigeminal nerve (CN V), Glossopharyngeal nerve (CN IX), Vagus nerve (CN X), and [[Hypoglossal nerve]] (CN XII) to the muscles of the pharynx and tongue.

> **Mnemonic for Cranial Nerves in Swallowing:** 
> *"**V**ery **G**ood **V**agus **H**elps!"*
> (**V** = Trigeminal, **G** = Glossopharyngeal, **V** = Vagus, **H** = Hypoglossal)

> [!warning] Diagram Alert
> Neural pathways of the deglutition reflex showing afferent cranial nerves, the medullary swallowing center, and efferent motor nerves

---

#### **Clinical & [[Epinephrine#Applied Physiology|Applied Physiology]]**

*   **Speaking While Eating (Choking Hazard):** 
    *   During normal deglutition, the respiratory passage is safely sealed. 
    *   Speaking or coughing while swallowing forces the laryngeal outlet to remain open, allowing food particles to enter the [[trachea]]. 
    *   This can cause sudden bronchospasm, severe choking, or fatal respiratory arrest.
*   **Paralysis of the Swallowing Mechanism:** 
    *   Damage to cranial nerves V, IX, or X, or lesions in the medulla (such as in [[poliomyelitis]] or [[Rabies|encephalitis]]), can paralyze the swallowing reflex. 
    *   Neuromuscular junction disorders like [[myasthenia gravis]] or botulism, and muscle diseases like muscle dystrophy, also prevent normal swallowing.
*   **[[Achalasia Cardia]]:** 
    *   A motor disorder where the lower esophageal sphincter (LES) has a high resting tone and fails to relax during deglutition. 
    *   It is caused by a deficiency in the myenteric plexus at the LES, resulting in defective release of relaxing neurotransmitters like Vasoactive intestinal polypeptide (VIP) and [[Nitric oxide]] (NO). 
    *   Consequently, food accumulates, leading to massive dilation of the esophagus. 
    *   *Treatment* includes pneumatic dilatation, surgical myotomy, or injection of [[botulinum toxin]] into the LES to inhibit [[acetylcholine]] release.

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

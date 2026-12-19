---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1235
---

# Withdrawal Reflex

### Withdrawal Reflex (Flexor Reflex)

The withdrawal reflex, also commonly referred to as the flexor reflex or flexor withdrawal reflex, is a rapid, involuntary polysynaptic reflex integrated at the level of the spinal cord. Its primary function is to protect the body from tissue damage by rapidly withdrawing a body part away from a noxious stimulus (painful stimulus). 

#### Components of the Reflex Arc
1. **Receptor:** [[Nociceptors]] (pain receptors or free nerve endings) detect the tissue-damaging stimulus (e.g., stepping on a pin or touching a hot stove).
2. **Afferent Pathway:** Sensory nerve fibers (primarily fast-conducting A-delta fibers and slow-conducting Sensation Of Pain, Itch And Temperature) carry the action potential to the dorsal horn of the spinal cord.
3. **Integrating Center:** The signal diverges within the spinal cord and synapses on multiple [[spinal interneurons]].
4. **Efferent Pathway:** [[Alpha motor neurons]] carry the outgoing command from the ventral horn to the peripheral muscles.
5. **Effector:** Skeletal muscles execute the movement. Flexor muscles are stimulated to contract, while antagonistic extensor muscles are inhibited.

> [!warning] Diagram Alert
> Reflex arc of the withdrawal reflex showing the afferent pain fiber entering the dorsal horn, synapsing on multiple spinal interneurons, leading to ipsilateral flexor contraction and ipsilateral extensor relaxation

#### Mechanism of Action: Reciprocal Inhibition
The withdrawal reflex relies heavily on a neural mechanism known as [[reciprocal inhibition]] (or reciprocal innervation). 
* Incoming pain signals activate excitatory interneurons that stimulate the alpha motor neurons supplying the ipsilateral flexor muscles.
* Simultaneously, the pain signals activate inhibitory interneurons (such as Renshaw cells or Golgi bottle neurons) that suppress the alpha motor neurons supplying the ipsilateral extensor muscles. 
* **Result:** The limb flexes and sharply withdraws from the painful source without resistance from opposing muscles.

#### The Crossed Extensor Reflex
In weight-bearing limbs (like the legs), a strong withdrawal reflex is almost always accompanied by a [[crossed extensor reflex]] to maintain postural balance.
* While the ipsilateral leg flexes to escape the pain, branches of the afferent sensory fibers cross the midline of the spinal cord to synapse on contralateral interneurons.
* These interneurons **excite** the alpha motor neurons of the contralateral extensor muscles and **inhibit** the contralateral flexor muscles.
* **Result:** The opposite leg stiffens and extends to support the entire weight of the body while the injured leg is lifted.

> **Mnemonic:** 
> Remember the action of the lower limbs during a painful stimulus with **FICE**:
> **F**lex **I**psilateral, **C**ross **E**xtends!

#### Special Characteristics of the Withdrawal Reflex
* **Polysynaptic Nature:** The sensory fiber does not synapse directly onto the motor neuron; it involves one or more interneurons, resulting in a longer synaptic delay compared to monosynaptic reflexes.
* **[[Afterdischarge]]:** The reflex muscle contraction continues for a fraction of a second to several seconds *after* the noxious stimulus is removed. This is caused by reverberating circuits among the spinal interneurons that continue to fire, keeping the limb held safely away from the danger zone until higher brain centers can consciously react.
* **Prepotency:** The withdrawal reflex is a **prepotent reflex**. It will override and suppress any other ongoing reflex activity (such as a [[stretch reflex]] or postural reflex) in that spinal segment because protection from damage takes the highest physiological priority.
* **Irradiation:** A stronger noxious stimulus will activate a wider pool of interneurons, spreading the reflex response to adjacent spinal segments. A mild prick might only cause finger withdrawal, whereas a severe burn might cause the entire arm and shoulder to violently pull back.
* **Local Sign:** The exact pattern of muscle flexion is highly specific to the anatomical site of the stimulus. The [[central nervous system]] calculates the exact trajectory needed to pull the tissue directly *away* from the pinpointed source of pain.

#### Comparison: Stretch Reflex vs. Withdrawal Reflex

| Feature | Stretch Reflex | Withdrawal Reflex |
| :--- | :--- | :--- |
| **Type of Reflex** | Monosynaptic (only one synapse) | Polysynaptic (multiple synapses) |
| **Receptor** | [[Muscle spindle]] | Nociceptors |
| **Adequate Stimulus** | Muscle stretch / lengthening | Noxious stimulus (Pain, extreme temperature) |
| **Primary Function** | Maintenance of posture and [[muscle tone]] | Protection from tissue damage |
| **Afterdischarge** | Absent (reflex stops when stretch stops) | Present (reflex continues after stimulus is removed) |
| **Prepotency** | Not prepotent | Highly prepotent (overrides other reflexes) |
| **Local Sign** | Highly specific to the stretched muscle | Response spreads depending on stimulus location and intensity |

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

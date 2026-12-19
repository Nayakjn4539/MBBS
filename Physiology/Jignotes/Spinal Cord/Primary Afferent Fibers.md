---
status: pending
tags: []
subject: Physiology
topic: Spinal Cord
up: 1155
---

# Primary Afferent Fibers

### Primary Afferent Fibers of the Spinal Cord

Primary afferent fibers are the sensory nerve fibers that transmit information from peripheral [[sensory receptors]] to the [[central nervous system]]. In the context of the spinal cord, these fibers enter via the posterior aspect, adhering to the Bell-Magendie Law, which states that the dorsal root of the spinal nerve is entirely sensory, while the ventral root is motor. 

The cell bodies of these pseudounipolar neurons are located in the [[dorsal root ganglion]] (DRG).

> [!warning] Diagram Alert
> Cross-section of the spinal cord showing the dorsal root ganglion, entry of primary afferent fibers into the dorsal horn, and their division into medial and lateral bundles

#### Classification of Primary Afferent Fibers
Afferent fibers in peripheral nerves are broadly categorized by their diameter, degree of myelination, and conduction velocity. These properties directly determine the type of sensory information they carry.

| Letter Classification | Numerical Classification | Fiber Characteristics | Receptors / Function |
| :--- | :--- | :--- | :--- |
| **Aα fibers** | **Type Ia & Ib** | Large, heavily myelinated, very fast conduction (70-120 m/s). | Muscle spindles (annulospiral endings) and Golgi tendon organs. Mediate proprioception. |
| **Aβ fibers** | **Type II** | Large, myelinated, fast conduction (30-70 m/s). | [[Mechanoreceptors]] (e.g., [[Pacinian corpuscles]], Meissner's corpuscles). Mediate fine touch, pressure, and vibration. |
| **Aδ fibers** | **Type III** | Small, thinly myelinated, intermediate conduction (12-30 m/s). | [[Nociceptors]] and [[thermoreceptors]]. Mediate "fast pain" (sharp, pricking) and cold sensations. |
| **[[Sensation Of Pain, Itch And Temperature\|C fibers]]** | **Type IV** | Small, unmyelinated, slow conduction (0.5-2 m/s). | Nociceptors and thermoreceptors. Mediate "slow pain" (dull, aching, burning) and warm sensations. |

#### Structural Organization at the Dorsal Root Entry Zone
As the primary afferent fibers enter the spinal cord through the dorsal root, they segregate anatomically based on their size and function:

1. **Medial Division (Large Fibers):**
   * Composed of heavily myelinated **Aα fibers** and **Aβ fibers**.
   * These fibers assume a medial position upon entry.
   * *Pathway:* Many bifurcate and ascend directly in the ipsilateral dorsal white column (forming the [[fasciculus gracilis]] and [[fasciculus cuneatus]]) toward the medulla. Others give off collaterals that terminate in the spinal cord gray matter to mediate local spinal reflexes (e.g., [[stretch reflex]]).
2. **Lateral Division (Small Fibers):**
   * Composed of lightly myelinated **Aδ fibers** and unmyelinated **C fibers**.
   * These fibers take a lateral position.
   * *Pathway:* They ascend or descend 1-2 segments in the tract of Lissauer before entering the dorsal horn to synapse on second-order neurons.

#### Termination in Spinal Cord Laminae
The gray matter of the spinal cord is divided into architectural layers known as Rexed laminae. Afferent fibers terminate in highly specific laminae within the dorsal horn:

* **Lamina I (Marginal Zone):** Receives input primarily from **Aδ fibers** and **C fibers**. Responds to noxious (painful) stimuli.
* **Lamina II ([[Substantia gelatinosa]]):** Receives major input from unmyelinated **C fibers**. Critical for processing slow pain and temperature.
* **Laminae III and IV:** Receive input mainly from large **Aβ fibers**. Process non-noxious mechanical stimuli (touch and pressure).
* **Lamina V:** Contains wide-dynamic range neurons (WDR neurons). Receives converging input from Aβ fibers, Aδ fibers, and visceral sensory fibers. Plays a major role in the phenomenon of [[referred pain]].

#### Segmental Distribution and Dermatomes
* The area of skin innervated by the primary afferent fibers from a single spinal cord segment is called a **dermatome**.
* Due to significant overlap between adjacent spinal nerve roots, the transection of a single dorsal root causes minimal sensory loss. Complete anesthesia of a dermatome requires the interruption of at least three adjacent dorsal roots.

#### Major Ascending Pathways for Afferent Signals
The information carried by primary afferent fibers is routed to the brain via two primary systems:
1. **[[Dorsal Column-Medial Lemniscal System]]:** Transmits signals from large, fast **Aβ fibers** (fine touch, vibration, conscious proprioception). Ascends ipsilaterally and decussates in the medulla.
2. **[[Anterolateral System]] (including the spinothalamic tract):** Transmits signals from small **Aδ fibers** and **C fibers** (pain, temperature, crude touch). Fibers synapse in the dorsal horn, and the second-order neurons decussate immediately in the spinal cord via the anterior white commissure.

#### Helpful Mnemonics

* **To remember fiber speed and pain types:**
  * "**A-Delta** acts like a **Dart**" (Fast, sharp, pricking pain - myelinated).
  * "**C** fibers are **Crawlers**" (Slow, dull, aching pain - unmyelinated).
* **To remember the Bell-Magendie Law:**
  * "**S**A**M**E **D**A**V**E" = **S**ensory is **A**fferent, **M**otor is **E**fferent; **D**orsal is **A**fferent, **V**entral is **E**fferent.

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

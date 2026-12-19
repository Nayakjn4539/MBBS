---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 357
---

# Anterior Interosseous Nerve

### Origin
The anterior interosseous nerve (AIN) is the largest branch of the [[median nerve]]. It arises just proximal to the tendinous arcade of the [[flexor digitorum superficialis]] muscle in the anterior compartment of the forearm. 

### Course and Relations
* After branching from the median nerve, the AIN dives deeply into the anterior compartment of the forearm.
* It descends vertically along the anterior surface of the interosseous membrane.
* Throughout its descent, it is closely accompanied by the anterior interosseous vessels, which includes the anterior interosseous artery.
* It travels in the anatomical plane between the [[flexor pollicis longus]] laterally and the [[flexor digitorum profundus]] medially.
* Distally, the nerve passes posterior to the [[pronator quadratus]] muscle, terminating by supplying this muscle via its deep surface.

> [!warning] Diagram Alert
> course and branches of the anterior interosseous nerve in the deep anterior compartment of the forearm alongside the interosseous membrane

### Distribution
The anterior interosseous nerve is fundamentally a motor nerve for the deep flexor muscles of the forearm, carrying no cutaneous (skin) sensory fibers. 

**Motor Innervation**
The AIN supplies **2½ muscles** of the deep anterior forearm:
1. **Flexor pollicis longus**.
2. **Flexor digitorum profundus (lateral/radial half)**: This half is responsible for flexing the index finger and middle finger.
3. **Pronator quadratus**.

**Articular Innervation**
Although it lacks a cutaneous distribution, it provides important sensory (proprioceptive and nociceptive) branches to several joints:
* Distal radio-ulnar joint
* [[Radiocarpal joint]] (wrist joint)
* Carpal joints

| Nerve Branch Type | Target Structure | Function |
| :--- | :--- | :--- |
| **Muscular** | Flexor pollicis longus | Motor |
| | Flexor digitorum profundus (radial half) | Motor |
| | Pronator quadratus | Motor |
| **Articular** | Distal radio-ulnar joint, Radiocarpal joint, Carpal joints | Joint sensation / Proprioception |
| **Cutaneous** | None | N/A |

### Clinical Anatomy and Applied Significance

* **[[Supracondylar fracture of humerus]]**: The anterior interosseous nerve is the most commonly affected nerve in this type of fracture, even more frequently than the main trunk of the median nerve. 
* **Anterior Interosseous Nerve Syndrome (AIN Syndrome)**:
  * *Etiology*: Entrapment or compression of the nerve, most commonly as it passes below the tendinous arch of the flexor digitorum superficialis.
  * *Clinical Presentation*: Patients present with a failure of the pinch grip (the "OK" sign). Because of the weakness in the flexor pollicis longus and the radial portion of the flexor digitorum profundus, the patient loses the ability to flex the interphalangeal joint of the thumb and the distal interphalangeal joint of the index finger.
  * *Sensory Findings*: Because the AIN has no cutaneous branches, patients with AIN syndrome will *not* experience cutaneous sensory loss, differentiating it from high median nerve lesions.
* **Pointing finger Deformity**:
  * If the branch of the AIN to the lateral half of the flexor digitorum profundus is injured in the middle of the forearm, the index finger is primarily affected. 
  * When the patient attempts to make a fist, the index finger remains extended and keeps pointing forwards, despite the fact that the remaining fingers successfully flex towards the palm.

**Mnemonic for Anterior Interosseous Nerve Muscle Supply:**
*“**F**or **P**erfect **F**lexion”*
* **F**lexor pollicis longus
* **P**ronator quadratus
* **F**lexor digitorum profundus (lateral half)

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

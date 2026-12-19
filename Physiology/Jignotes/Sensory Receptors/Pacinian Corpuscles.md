---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1139
---

# Pacinian Corpuscles

Pacinian corpuscles are highly specialized sensory receptors classified as encapsulated [[mechanoreceptors]]. They are the largest of the cutaneous mechanoreceptors and are essential for detecting specific mechanical stimuli in both superficial and deep tissues. 

#### Location
* Found in the dermis of both glabrous skin (non-hairy) and hairy skin.
* Also located immediately beneath the skin and deep in the fascial tissues of the body.

#### Structure and Anatomy
> [!warning] Diagram Alert
> cross section of a pacinian corpuscle demonstrating the concentric lamellar layers resembling an onion with a central nerve fiber and the first node of ranvier
* **Size:** They are the largest mechanoreceptors, measuring 0.5 to 2 mm in length and 0.7 to 1 mm in diameter.
* **Capsule:** The receptor consists of a body composed of concentric layers, or lamellae, arranged much like an onion. There are typically 20 to 70 lamellae in each corpuscle.
* **Nerve Ending:** A central nerve fiber extends through the core of the corpuscle. A myelinated portion of the sensory nerve along with the first node of Ranvier is located inside the receptor, while the second node of Ranvier is usually near the point where the nerve fiber exits the corpuscle. The actual ending within the concentric lamellae is unmyelinated.

#### Function and Modality
* **Stimulus Detection:** They primarily respond to **fast vibration** and **deep pressure**.
* **Tissue Monitoring:** Because of their location and extreme sensitivity, they are particularly important for detecting tissue vibration or other rapid changes in the mechanical state of the tissues.

#### Adaptation
* Pacinian corpuscles are **rapidly adapting receptors** (also known as phasic receptors).
* They adapt to a constant stimulus in just a few hundredths of a second, meaning they are stimulated only by rapid local compression of the tissues rather than sustained pressure.

#### Innervation and Signal Transmission
* Signals from Pacinian corpuscles are transmitted to the [[central nervous system]] via large, myelinated **type Aβ nerve fibers**.
* These fibers have rapid transmission velocities ranging from 30 to 70 m/sec.

#### Mechanism of Sensory Transduction
1. **Deformation:** When mechanical pressure is applied to the outside of the corpuscle, it compresses, elongates, or indents the central nerve fiber.
2. **Generator Potential:** This mechanical deformation opens ion channels, inducing a nonpropagated depolarizing potential called a [[receptor potential]] (or generator potential) that resembles an excitatory postsynaptic potential.
3. **Action Potential Initiation:** The receptor converts the mechanical energy into an electrical response. When the magnitude of this generator potential reaches a threshold of about 10 mV, an [[action potential]] is produced at the first node of Ranvier.
4. **Frequency Coding:** The node converts the graded response of the receptor into action potentials. The frequency of these action potentials is directly proportional to the magnitude of the applied stimulus.

#### Mnemonic
**Pacinian = P.A.C.**
* **P**ressure (Deep)
* **A**dapts rapidly
* **C**ontinuous fast vibration
* *Visual memory aid:* A **P**acinian corpuscle looks like a **P**eeled onion!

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

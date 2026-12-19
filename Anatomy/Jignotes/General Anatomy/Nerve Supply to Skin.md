---
status: pending
tags: []
subject: Anatomy
topic: General Anatomy
up: 6
---

# Nerve Supply to Skin

### General Features of Cutaneous Innervation

The skin is innervated by a rich network of cutaneous nerves that contain both sensory (afferent) and autonomic (efferent) components. These nerves are responsible for transmitting environmental stimuli to the [[central nervous system]] and regulating local physiological responses in the skin.

### Autonomic Efferent Supply (Sympathetic)

The efferent nerve supply to the skin is entirely governed by the sympathetic nervous system. The sympathetic fibers travel within cutaneous nerves to produce three primary involuntary effects:
*   **Vasomotor:** Innervation of arterioles in the [[dermis]]. Sympathetic stimulation causes vasoconstriction, which reduces blood flow to the skin and helps conserve body heat. 
*   **Sudomotor:** Innervation of [[sweat glands]]. Sympathetic stimulation causes contraction of myoepithelial cells, increasing sweat secretion for thermoregulation.
*   **Pilomotor:** Innervation of arrector pilorum muscles. Contraction of these smooth muscles causes the hairs to stand erect (producing "goosebumps").

**Mnemonic for Sympathetic Functions in Skin:**
*Remember the acronym **SVP** (Senior Vice President) of the skin!*
*   **S**udomotor (Sweat)
*   **V**asomotor (Vessels)
*   **P**ilomotor (Piloerection)

### Sensory Afferent Supply (Receptors)

The skin is heavily enriched with specialized sensory receptors that convey touch, pain, temperature, and pressure. These can be broadly classified based on the presence or absence of a connective tissue capsule.

#### Unencapsulated Receptors
*   **[[Free nerve endings]]:** These are the most abundant receptors. They lack a covering of Schwann cells and terminate in the stratum granulosum of the [[epidermis]] and around hair follicles. They transmit fine touch, heat, cold, and pain sensations.
*   **Merkel discs:** Located in the basal layer of the epidermis, especially abundant in fingertips and [[oral mucosa]]. They are slow-adapting mechanoreceptors highly sensitive to sustained pressure and tactile discrimination.
*   **Hair follicle receptors:** Form a branching network wrapping around the hair follicle. They are stimulated by the slightest movement of the hair shaft.

#### Encapsulated Receptors
*   **Meissner's corpuscles:** Located within the dermal papillae of hairless skin (e.g., palms, soles, fingertips). Consist of a naked axon surrounded by perpendicularly arranged supporting cells. They are responsible for light touch and tactile discrimination.
*   **[[Pacinian corpuscles]]:** Large, oval structures found in the deeper dermis and hypodermis. They consist of a central naked axon surrounded by concentric lamellae of flat supporting cells (resembling a sliced onion). They detect deep pressure and vibration.
*   **Ruffini corpuscles:** Elongated, fusiform structures containing a single myelinated nerve fiber inside a fluid-filled capsule. They carry skin stretch and torque sensations.
*   **End-bulb of Krause (Bulboid corpuscle):** Minute cylindrical bodies acting as thermoreceptors sensing cold temperatures. Found in the conjunctiva, mucous membranes of lips, tongue, and genitalia.

| Receptor Type | Encapsulation | Location in Skin | Primary Sensation |
| :--- | :--- | :--- | :--- |
| **Free nerve endings** | Unencapsulated | Epidermis (stratum granulosum) | Pain, temperature (heat/cold), fine touch |
| **Merkel discs** | Unencapsulated | Basal Epidermis | Sustained pressure, tactile discrimination |
| **Meissner's corpuscles** | Encapsulated | Dermal papillae (hairless skin) | Light touch |
| **Pacinian corpuscles** | Encapsulated | Deep dermis / Hypodermis | Deep pressure, vibration |
| **Ruffini corpuscles** | Encapsulated | Dermis | Skin stretch, torque |
| **End-bulb of Krause** | Encapsulated | Mucous membranes, conjunctiva | Cold temperature |

> [!warning] Diagram Alert
> Cross-section of skin showing the location of unencapsulated and encapsulated sensory receptors within the epidermis, dermis, and hypodermis

### Dermatomes and Segmental Innervation

A [[dermatome]] is defined as the area of skin supplied by a single spinal nerve (and therefore a single segment of the [[spinal cord]]). 

*   **Dermatomal Overlap:** Adjacent dermatomes overlap considerably. Because of this extensive overlap, the sensory loss area following damage to a single nerve is always much less than its anatomical distribution. To produce a region of complete anesthesia on the trunk, at least three contiguous spinal nerves must be sectioned.
*   **Differential Sensory Loss:** The degree of overlap for fibers carrying pain and thermal sensations is much more extensive than the overlap for tactile sensations. Therefore, the area of tactile loss is typically greater than the area of pain and temperature loss following nerve injury.
*   **Distribution Patterns:** In both upper and lower limbs, the cutaneous nerves supplying the anterior (flexor) surfaces have a wider area of distribution than those supplying the posterior (extensor) surfaces.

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

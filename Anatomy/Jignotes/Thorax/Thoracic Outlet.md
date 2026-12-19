---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 444
---
# Thoracic Outlet

### [[Thoracic Inlet]] (Anatomical Superior Aperture)

The narrow upper end of the thorax, which is continuous with the neck, is defined anatomically as the superior aperture of thorax or thoracic inlet. 

**Morphological Features:**
*   **Shape:** Kidney-shaped.
*   **Dimensions:** The transverse diameter is approximately 10 to 12.5 cm, while the anteroposterior diameter is about 5 cm.

**Structures Passing Through the Thoracic Inlet:**
*   **Nerves:** 
    *   Right and left phrenic nerves.
    *   Right and left vagus nerves.
    *   Right and left sympathetic trunks.
    *   Right and left first thoracic nerves (as they ascend across the first rib to join the brachial plexus).
*   **Muscles:**
    *   Sternohyoid muscle.
    *   Sternothyroid muscle.
    *   Longus colli muscle.

> [!warning] Diagram Alert
> Transverse section or superior view of the thoracic inlet showing the kidney-shaped bony boundaries and the arrangement of nerves, vessels, and muscles passing through it

---

### Thoracic Outlet Syndrome (Clinical Perspective)

While anatomically the superior aperture is the inlet, clinicians often refer to this region as the "thoracic outlet" in the context of **Thoracic Outlet Syndrome (TOS)**. This involves the compression of neurovascular structures exiting the neck to enter the upper limb.

**Etiology and Cervical Rib:**
*   TOS can be caused by the presence of a cervical rib, which is an accessory rib attached to the C7 vertebra. 
*   It occurs in about 0.5% of subjects. 
*   Variations of the seventh cervical rib range from a simple elongation of the transverse process to a completely formed additional rib (classified from Type I to Type V).

**Clinical Presentations:**
*   **Neurological TOS (Non-specific/Disputed):** Occurs due to traction or compression on the lower trunk of the brachial plexus (which arches over the cervical rib). 
    *   *Symptoms:* Paraesthesia (abnormal sensations) along the ulnar border of the forearm.
    *   Wasting and weakness of the small muscles of the hand innervated by the T1 spinal segment.
*   **Arterial Thoracic Outlet Syndrome:** Predominantly affects young women. It involves vascular changes and compression of the subclavian artery.

---

### Thoracic Outlet (Anatomical Inferior Aperture)

The broad, inferior end of the thoracic cage is anatomically designated as the inferior aperture of thorax or the thoracic outlet. 

**Boundaries and Partition:**
*   The anatomical thoracic outlet is sealed off by the thoracoabdominal diaphragm, which acts as a partition between the thoracic cavity and the abdominal cavity.
*   The [[diaphragm]] is a dome-shaped muscle whose peripheral fibers arise from the circumference of the thoracic outlet and insert centrally into a central tendon.

**Major Openings of the Thoracic Outlet (Diaphragm):**
To allow the passage of vital structures between the thorax and abdomen, the diaphragm possesses three major openings. 

| Opening | Vertebral Level | Location in Diaphragm | Major Structures Transmitted |
| :--- | :--- | :--- | :--- |
| **Vena Caval Opening** | T8 | Central tendon | [[Inferior vena cava]], Right [[phrenic nerve]] |
| **Esophageal Opening** | T10 | Muscular part | Esophagus, Right and left vagus nerves |
| **Aortic Opening** | T12 | Behind median arcuate ligament | [[Aorta]], [[Thoracic duct]], [[Azygos vein]] |

*Mnemonic for Diaphragmatic Openings and their corresponding vertebral levels:*
**"I (IVC) ate (T8) ten (T10) Eggs (Esophagus) At (Aorta) twelve (T12)"**

> [!warning] Diagram Alert
> Inferior view of the thoracoabdominal diaphragm demonstrating the vena caval, esophageal, and aortic openings with their respective transmitting structures and vertebral levels

---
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

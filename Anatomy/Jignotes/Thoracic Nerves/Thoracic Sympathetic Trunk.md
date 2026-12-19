---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Nerves
up: 478
---

# Thoracic Sympathetic Trunk

### Location and Gross Anatomy
The thoracic sympathetic trunk is a ganglionated chain situated on each side of the thoracic vertebral column. 

*   **Superiorly**: It is continuous with the cervical sympathetic trunk.
*   **Inferiorly**: It passes posterior to the medial arcuate ligament or pierces the ipsilateral diaphragmatic crus to become the lumbar sympathetic trunk.
*   **Position**: It lies posterior to the costal part of the parietal pleura. Most ganglia sit anterior to the heads of the ribs. However, the second ganglion is located in the second intercostal space, and the lowest two or three ganglia are positioned lateral to the bodies of the corresponding [[thoracic vertebrae]].

### The Ganglia
There are typically **11 ganglia** in the thoracic sympathetic trunk, but the number occasionally varies from 10 to 13. 
*   **Cervicothoracic ganglion / Stellate ganglion**: The first thoracic ganglion is almost always fused with the inferior cervical ganglion to form the stellate ganglion. Occasionally, the second thoracic ganglion is also included in this fusion.

> [!warning] Diagram Alert
> course and relations of the thoracic sympathetic trunk along the posterior thoracic wall, demonstrating its ganglia and branches

### Routes of Sympathetic Fibers
The preganglionic sympathetic fibers originate from the lateral horn of the spinal cord (segments T1–L2) and exit via the ventral roots, entering the trunk through 14 pairs of white rami communicantes. Once in the [[sympathetic trunk]], these fibers take one of five possible pathways:
1.  **Relay in the corresponding ganglion**: The postganglionic fibers exit via grey rami communicantes to supply the cutaneous blood vessels, [[sweat glands]], and arrector pili muscles.
2.  **Ascend to a higher ganglion**: Some fibers ascend to synapse in the cervical ganglia before reaching their target.
3.  **Descend to a lower ganglion**: Fibers may travel downward to synapse in lumbar ganglia or sacral ganglia.
4.  **Pass medially post-synapse**: Fibers synapse in the corresponding thoracic ganglia and travel medially to supply thoracic viscera such as the [[heart]], lungs, and esophagus.
5.  **Pass through unrelayed**: Fibers pass through the ganglia without synapsing to form the splanchnic nerves, which supply abdominal viscera and pelvic viscera after synapsing in prevertebral ganglia.

### Branches of the Thoracic Sympathetic Trunk
The branches can be broadly divided into lateral and medial branches.

#### 1. Lateral Branches
*   **Grey rami communicantes**: Provided to all 12 thoracic spinal nerves (T1–T12). They carry postganglionic sympathetic fibers for the somatic distribution (vasomotor, sudomotor, and pilomotor functions).

#### 2. Medial Branches (Visceral Branches)
*   **From the Upper 5 Ganglia**: These provide *postganglionic* fibers that distribute to the thoracic viscera.
    *   **Cardiac branches**: Join the [[deep cardiac plexus]].
    *   **Pulmonary branches**: Join the pulmonary plexuses.
    *   **Esophageal branches**: Join the esophageal plexus.
    *   **Aortic branches**: Join the thoracic aortic plexus.

*   **From the Lower 7 Ganglia (Splanchnic Nerves)**: These medial branches consist of *preganglionic* (unrelayed) fibers that converge to form the thoracic splanchnic nerves, which supply abdominal organs.
    *   **Greater splanchnic nerve**: Arises from the 5th to 9th thoracic ganglia. Some of its fibers pass directly to the [[adrenal medulla]].
    *   **Lesser splanchnic nerve**: Arises from the 9th and 10th (or 10th and 11th) thoracic ganglia.
    *   **Least splanchnic nerve** (Lowest): Arises from the 11th (or 12th) thoracic ganglion. It pierces the corresponding diaphragmatic crus.

*Mnemonic for Splanchnic Nerves Origin:*
*   **G**reater: 5 to **9**
*   **L**esser: 1**0** to 11 (starts with **L**ike the number 10 looks like 'lo')
*   **L**east: 1**2**

### Clinical Anatomy

#### Horner's Syndrome
*   **Pathogenesis**: Interruption of the sympathetic pathway to the head and neck, often due to a Pancoast tumor (apical bronchogenic carcinoma) compressing the stellate ganglion or the T1 ventral ramus.
*   **Clinical Features**: 
    *   *[[Ptosis]]* (drooping of the upper eyelid due to paralysis of the superior tarsal muscle).
    *   *Miosis* (constricted pupil due to paralysis of the dilator pupillae).
    *   *[[Anhidrosis]]* (loss of sweating on the ipsilateral face).
    *   *Enophthalmos* (sunken eyeball).
    *   *Loss of ciliospinal reflex*.

#### Endoscopic Thoracic Sympathectomy (ETS)
*   **Indications**: Performed to treat palmar hyperhidrosis (excessive sweating) and severe facial blushing.
*   **Procedure**: A modified thoracoscope is inserted via small incisions posterior to the anterior axillary fold. 
    *   For facial blushing, fibers from the 2nd thoracic ganglion over the 2nd rib are divided.
    *   For palmar hyperhidrosis, thermocoagulation is applied over the 3rd and 4th ribs.
*   **Complication Avoidance**: It is absolutely critical to avoid spreading thermal energy superiorly to the stellate ganglion, as this would inadvertently cause Horner's syndrome.

#### Cardiac Referred Pain
*   **Pathophysiology**: Ischemic pain caused by incomplete obstruction of a coronary artery (e.g., [[angina pectoris]]) travels via sensory sympathetic cardiac nerves.
*   **Pathway**: These visceral afferents reach the T1–T5 segments of the spinal cord through the dorsal root ganglia, primarily on the left side.
*   **Presentation**: Because somatic nerves from the medial side of the arm and upper chest wall share these exact spinal segments, the brain misinterprets the origin of the visceral pain. Thus, cardiac pain refers to the precordial region and radiates down the medial aspect of the left arm.

> [!warning] Diagram Alert
> Visceral afferent pathways tracing pain from the myocardium through the thoracic sympathetic trunk to the T1-T5 spinal nerve roots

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

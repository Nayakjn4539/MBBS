---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 611
---

# Lumbar Sympathetic Chain

### Definition and Location
The Lumbar Sympathetic Chain (trunk) is a paired, ganglionated chain of the autonomic nervous system situated in the posterior abdominal wall. It acts as the major pathway for sympathetic innervation to the lower abdominal wall, pelvic viscera, and the lower limbs. 

*   **Extent**: It is continuous superiorly with the thoracic sympathetic trunk by passing deep to the medial arcuate ligament of the diaphragm. Inferiorly, it continues as the pelvic sympathetic trunk by passing behind the common iliac vessels.
*   **Position**: It descends vertically on either side of the bodies of the lumbar vertebrae, positioned along the medial margin of the [[Psoas major]] muscle.

### Anatomical Relations
The left and right lumbar sympathetic chains have distinct anterior relations due to the asymmetry of the major abdominal blood vessels.

| Side | Relations |
| :--- | :--- |
| **Right Sympathetic Chain** | Overlapped anteriorly by the [[Inferior vena cava]]. |
| **Left Sympathetic Chain** | Overlapped anteriorly by the lateral aortic lymph nodes and lies adjacent to the left border of the abdominal aorta. |
| **Posterior Relations (Both)** | Crosses anterior to the lumbar vessels and lumbar intervertebral discs. |

### Ganglia of the Lumbar Trunk
Typically, there are **four (sometimes five) lumbar ganglia** on each side. The reduction from five to four usually occurs due to the fusion of the first and second lumbar ganglia. 

### Branches and Connections
The branches of the lumbar sympathetic chain are categorized into communicating branches (to spinal nerves), visceral branches (to abdominal/pelvic plexuses), and vascular branches (to major blood vessels).

#### 1. Rami Communicantes
*   **White rami communicantes**: These carry preganglionic sympathetic fibers *from* the spinal nerves *to* the sympathetic trunk. In the lumbar region, they are only received by the **upper two lumbar ganglia** from the ventral primary rami of L1 and L2 spinal nerves.
*   **Grey rami communicantes**: These carry postganglionic sympathetic fibers *from* the sympathetic trunk *to* the spinal nerves. They are given off to **all lumbar spinal nerves (L1–L5)**. These fibers distribute along the somatic nerves to provide vasomotor (blood vessels), sudomotor (sweat glands), and pilomotor (arrector pili muscles) innervation to the lower abdominal wall and lower limb.

#### 2. Visceral Branches (Lumbar Splanchnic Nerves)
There are usually four lumbar splanchnic nerves containing postganglionic fibers destined for abdominal and pelvic viscera:
*   **Upper two branches**: Pass medially to join the coeliac and aortic plexuses.
*   **Lower two branches**: Pass medially and inferiorly to join the [[Superior hypogastric plexus]] to supply pelvic viscera.

#### 3. Vascular Branches
*   **Aortic and Iliac branches**: Sympathetic nerve fibers accompany the lumbar arteries to innervate the abdominal aorta, as well as the common, external, and internal iliac arteries.
*   **Lower limb vessels**: Postganglionic sympathetic fibers travel via the femoral nerve (to the femoral artery) and the obturator nerve (to the obturator artery) to maintain vascular tone in the lower limbs.

> [!warning] Diagram Alert
> schematic drawing showing the lumbar sympathetic chain, its ganglia, connections to lumbar spinal nerves via rami communicantes, and visceral branches to the aortic and hypogastric plexuses

### Clinical Anatomy
*   **Lumbar Sympathectomy**: This is a surgical procedure involving the excision or ablation of a segment of the lumbar sympathetic chain to treat severe occlusive arterial disease of the lower limb (e.g., Buerger's disease) or intractable plantar hyperhidrosis. 
*   **Preservation of L1 Ganglion**: During bilateral lumbar sympathectomy, the **L1 ganglion is deliberately preserved**. Removing it compromises the sympathetic innervation to the proximal urethral sphincter mechanism, which would result in retrograde ejaculation or "dry coitus" in males. Surgeons typically resect only the L2 and L3 ganglia with the intervening trunk to increase collateral circulation in the lower limbs without affecting sexual function. 
*   **Spinal Anesthesia and Blockade**: A lumbar sympathetic block can be utilized diagnostically or therapeutically to relieve severe pain syndromes (like causalgia or complex regional pain syndrome) affecting the lower extremities.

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

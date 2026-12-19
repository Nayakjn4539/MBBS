---
status: pending
tags: []
subject: Physiology
topic: Descending Pathways Of Cns
up: 1259
---

# Rubrospinal Tract

The rubrospinal tract is a major lateral descending motor pathway and a component of the extrapyramidal system. It works in close association with the corticospinal tract to control voluntary, skilled movements, primarily by regulating the tone of flexor muscles in the distal limbs.

#### Origin and Pathway
The rubrospinal tract follows a specific trajectory from the midbrain to the spinal cord:

1. **Origin:** It originates from the magnocellular portion (lower portion) of the red nucleus, which is located in the mesencephalon (midbrain). 
2. **Inputs to the Red Nucleus:**
   * Receives a large number of direct fibers from the [[primary motor cortex]] via the corticorubral tract.
   * Receives branching collateral fibers from the corticospinal tract as it passes through the mesencephalon.
   * Receives corrective output signals from the [[cerebellum]] (specifically the [[interposed nucleus]] and [[dentate nucleus]]) to aid in coordinating and refining motor patterns.
3. **Decussation:** Immediately after exiting the red nucleus, the fibers cross to the opposite side of the brain stem (ventral tegmental decussation).
4. **Descent:** The tract descends through the pons and medulla oblongata, following a course immediately adjacent and anterior to the [[lateral corticospinal tract]] into the lateral funiculus of the spinal cord.
5. **Termination:** The fibers terminate in the dorsolateral area of the spinal gray matter on the lateral group of motor neurons within the anterior horn.

> [!warning] Diagram Alert
> schematic drawing showing the origin of the rubrospinal tract in the red nucleus, its decussation in the midbrain, and its descent in the lateral column of the spinal cord to terminate on anterior horn motor neurons

#### Somatotopic Organization
Like the motor cortex, the magnocellular portion of the red nucleus possesses a somatotopic representation of all the muscles of the body. 
* Stimulation of a single point in this region causes contraction of a single muscle or a discrete, small group of muscles.
* While highly organized, the fineness of representation is less developed compared to the primary motor cortex. 

#### Physiologic Functions
The rubrospinal tract serves as a critical accessory pathway for motor control:
* **Distal Muscle Control:** Along with the corticospinal tract, it innervates the lateralmost motor neurons in the anterior horn, controlling the distal parts of the limbs, particularly the hands and fingers.
* **Flexor Facilitation:** It primarily sends excitatory signals to [[alpha motor neurons]] and [[gamma motor neurons]] that innervate flexor muscles, and it sends inhibitory signals to extensor muscles (antigravity muscles).
* **Skilled Movements:** By providing a parallel pathway to transmit relatively discrete signals from the motor cortex to the spinal cord, it assists in executing highly skilled and coordinated voluntary movements. 

#### Clinical Significance: Decorticate vs. Decerebrate Posturing
The rubrospinal tract plays a defining role in the abnormal posturing seen in severe brain injury depending on the anatomical level of the lesion:

| Type of Rigidity/Posturing | Level of Lesion | Status of Rubrospinal Tract | Clinical Presentation |
| :--- | :--- | :--- | :--- |
| **[[Decorticate rigidity]]** | Above the red nucleus (e.g., cerebral cortex or internal capsule) | **Intact** | Flexion of the upper limbs and extension of the lower limbs. The intact rubrospinal tract continues to drive upper extremity flexor muscles. |
| **[[Decerebrate rigidity]]** | Below the red nucleus (midcollicular level) | **Severed/Abolished** | Extension of all limbs. Loss of the rubrospinal flexor drive leaves the vestibulospinal tract and reticulospinal tract unopposed, causing massive contraction of extensor muscles. |

> **Mnemonic for Posturing:**
> * **R**ubrospinal tract originates in the **R**ed nucleus and **R**aises the arms (facilitates flexion). 
> * In de**COR**ticate posturing, your hands go to your **CORE** (flexion) because the red nucleus is still working!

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

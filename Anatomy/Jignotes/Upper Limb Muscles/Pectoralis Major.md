---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 362
---

# Pectoralis Major

The pectoralis major is a thick, fan-shaped, and powerful muscle situated in the anterior chest wall (pectoral region). It is the most superficial muscle of the pectoral region and connects the upper limb to the anterolateral chest wall.

#### Origin
The muscle is broad and has an extensive origin, divided primarily into two heads:
*   **Clavicular head:** Arises from the anterior surface of the medial two-thirds of the [[clavicle]].
*   **Sternocostal head:** Arises from:
    *   Half the breadth of the anterior surface of the manubrium and the [[sternum]], extending down to the level of the 6th or 7th costal cartilages.
    *   The second to sixth costal cartilages and the sternal end of the 6th rib.
    *   The aponeurosis of the external oblique muscle of the abdomen.

#### Insertion
The muscle fibers converge towards the axilla to insert into the [[humerus]] via a flat, **bilaminar tendon** (approximately 5 cm wide):
*   **Site:** Inserted into the lateral lip of the bicipital groove (intertubercular sulcus) of the humerus in the form of a 'U'.
*   **Anterior Lamina:** Thicker and shorter; formed by the clavicular fibers and the upper manubrial fibers.
*   **Posterior Lamina:** Formed by the lower sternocostal and aponeurotic fibers. These fibers undergo a 180-degree twist, meaning the fibers that originate the lowest (medially) insert the highest on the humerus.
*   The two laminae are continuous with each other inferiorly, creating the 'U' shape.

> [!warning] Diagram Alert
> diagram showing the origin of the pectoralis major from the clavicle and sternum and its bilaminar u shaped insertion on the lateral lip of the bicipital groove of the humerus

#### Nerve Supply
The muscle receives dual innervation from branches of the brachial plexus:
*   **Lateral pectoral nerve**: Primarily supplies the clavicular head (Root value: C5, C6). It reaches the muscle by piercing the [[clavipectoral fascia]].
*   **Medial pectoral nerve**: Primarily supplies the sternocostal head (Root value: C7, C8, T1). It reaches the muscle after piercing the [[pectoralis minor]].

#### Blood Supply
*   **Dominant pedicle:** Pectoral branch of the thoracoacromial artery.
*   **Secondary supply:** Deltoid and clavicular branches of the thoracoacromial axis, and perforating branches from the [[internal thoracic artery]], superior thoracic artery, and lateral thoracic artery.

#### Actions
The actions of the pectoralis major can be divided based on the entire muscle or its specific heads:
*   **Acting as a whole:** Powerful adductor and medial rotator of the arm at the [[shoulder joint]].
*   **Clavicular part:** Flexes the arm.
*   **Sternocostal part:** Extends the flexed arm against resistance (e.g., when climbing or doing pull-ups).

#### Structures Under Cover (Deep Relations)
The pectoralis major is a massive muscle that conceals several important anatomical structures:
1.  **Bones and Cartilages:** Sternum, costal cartilages, and [[ribs]].
2.  **Fascia:** Clavipectoral fascia.
3.  **Muscles:** [[Subclavius]], pectoralis minor, [[serratus anterior]], intercostal muscles, and the upper parts of the [[biceps brachii]] (short head) and [[coracobrachialis]].
4.  **Vessels:** [[Axillary artery]] and [[axillary vein]].
5.  **Nerves:** Cords of the brachial plexus and their respective branches.
*Note:* The muscle also forms part of the muscular bed for the mammary gland.

#### Clinical Testing of the Muscle
*   **Clavicular head:** Ask the patient to flex the abducted arm to a right angle against resistance; the fibers will become prominent.
*   **Sternocostal head:** Ask the patient to extend the flexed arm against resistance, or abduct the arm to 60° and touch the opposite hip.
*   **Whole muscle:** Pressing both fists firmly against each other makes the entire muscle prominent and palpable.

#### Clinical Anatomy
*   **Poland's syndrome:** A rare congenital anomaly (1 in 50,000 live births) characterized by the absence of the sternocostal head of the pectoralis major and the entirety of the pectoralis minor. This is often associated with ipsilateral hypoplasia of the upper limb and hand (such as syndactyly).
*   **Reconstructive Surgery:** Due to its robust vascular supply (Type V muscle pattern), the pectoralis major is frequently used as a pedicled myocutaneous flap in head and neck reconstructive surgeries, or its distal half can be harvested for free tissue transfer.

---
### Summary Table: Pectoralis Major

| Feature | Description |
| :--- | :--- |
| **Origin** | Anterior surface of medial 2/3 of clavicle; anterior surface of sternum up to 6th costal cartilage; aponeurosis of external oblique muscle |
| **Insertion** | Lateral lip of the bicipital groove of the humerus (via a bilaminar tendon) |
| **Nerve Supply** | Medial pectoral nerve (C7, C8, T1) and lateral pectoral nerve (C5, C6) |
| **Main Actions** | Adduction and medial rotation of the arm; flexion of the arm (clavicular head); extension of the flexed arm (sternocostal head) |

---

**Mnemonic to Remember Insertion at the Bicipital Groove:**
**"Lady between 2 majors"**
*   **L**ady (Lateral lip) = Pectoralis **major**
*   **b**etween (Floor) = Latissimus dorsi 
*   **2 majors** (Medial lip) = Teres **major**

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

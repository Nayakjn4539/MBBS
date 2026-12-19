---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 364
---

# Subclavius

### Subclavius Muscle

#### Anatomical Overview
The subclavius is a small, cylindrical muscle located in the pectoral region that connects the upper limb to the anterior chest wall. It spans horizontally between the first rib and the clavicle, playing a vital role as a dynamic stabilizer and a protective cushion for the underlying neurovascular structures.

> [!warning] Diagram Alert
> origin and insertion of the subclavius muscle on the first rib and clavicle, highlighting its relationship with the clavipectoral fascia and underlying subclavian vessels

#### Origin and Insertion
| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the junction of the [[first rib]] and the first costal cartilage, situated immediately lateral to the costoclavicular ligament. |
| **Insertion** | Inserts into the subclavian groove on the inferior surface of the [[clavicle]]. The insertion is limited laterally by the conoid tubercle and terminates between the coracoclavicular ligaments. |

#### Neurovascular Supply
*   **Nerve Supply:** It is innervated by the nerve to subclavius, which arises from the upper trunk of the brachial plexus and carries fibers from the C5 and C6 spinal segments. 
*   **Arterial Supply:** The muscle receives its blood supply from the clavicular branch of the thoracoacromial artery (a branch of the second part of the [[axillary artery]]), which runs superomedially deep to the [[pectoralis major]]. 

#### Fascial Relations and Structural Boundaries
*   **[[Clavipectoral fascia]]:** The subclavius is enclosed by the upper split of the clavipectoral fascia. The margins of the subclavian groove provide attachment for this fascia. Superiorly, this fascial extension continues with the investing layer of the deep cervical fascia. 
*   **Muscular Relations:** The muscle lies entirely deep to the pectoralis major muscle, forming part of the structures found underneath it. 
*   **Neurovascular Relations:** The subclavian vessels and the divisions of the trunks of the brachial plexus pass towards the [[axilla]] by lying directly between the inferior surface of the clavicle and the upper surface of the first rib, placing them immediately deep to the subclavius. 

#### Actions and Functions
1.  **Protection:** It acts as a fleshy cushion that protects the underlying subclavian vessels and brachial plexus from injury, particularly during fractures of the clavicle.
2.  **Clavicular Control:** It pre-tensions the regional aponeurosis to control the motion of the distal clavicle.
3.  **Joint Stabilization:** It functions as an antagonist to primary scapular motion muscles, thereby limiting excessive movement at the [[sternoclavicular joint]] and the [[acromioclavicular joint]].

> **Mnemonic:** **"S-C-C"** 
> **S**ubclavius **C**ushions the **C**lavicle! (It literally acts as a cushion for the neurovascular bundle under the clavicle).

#### Anatomical Variations
The subclavius exhibits several documented morphological variations:
*   **Coracoid Insertions:** The muscle may separate into parts, with a superomedial part inserting normally onto the clavicle and an infero-lateral part inserting onto the root or base of the coracoid process.
*   **Subclavius posticus:** This is an anomalous duplicated muscle belly that inserts into the superior border of the [[scapula]], adjacent to the origin of the omohyoid muscle. 
*   **Capsular Insertions:** Rarely, an additional muscular insertion extends directly onto the glenohumeral joint capsule. 

#### Clinical Anatomy
*   **Neurogenic thoracic outlet syndrome:** Anomalous variations of the muscle, such as the subclavius posticus, can predispose a patient to proximal neurogenic compression in the [[thoracic outlet]]. 
*   **Venous occlusion syndromes:** Aberrant muscle bellies may also compress the [[subclavian vein]], leading to venous occlusion and contributing to complications during subclavian vein cannulation procedures.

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

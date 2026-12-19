---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 789
---

# Lateral Longitudinal Arch

### Lateral Longitudinal Arch of the Foot

**General Features**
* The Lateral longitudinal arch is characteristically **low**, comprising fewer bones and joints compared to its medial counterpart.
* It exhibits **limited mobility** and is primarily built to **transmit weight and thrust** to the ground during standing and walking.
* Anatomically, it is considered a *small arc of a big circle*, functioning distinctly differently from the medial arch (which acts primarily as a resilient shock absorber).

**Anatomical Constitution (Bones)**
The lateral longitudinal arch is formed by the following bony components from posterior to anterior:
1.  Lateral half of the **[[Calcaneus]]**
2.  **Cuboid bone**
3.  **4th and 5th metatarsals**

> [!warning] Diagram Alert
> lateral view of the foot illustrating the bones, pillars, and summit of the lateral longitudinal arch

**Structural Details**
*   **Ends:**
    *   *Anterior end:* Formed by the heads of the 4th and 5th metatarsal bones resting on the ground.
    *   *Posterior end:* Formed by the lateral tubercle of the calcaneus.
*   **Pillars:**
    *   *Anterior pillar:* This pillar is **long and weak**. It consists of the cuboid bone and the 4th and 5th metatarsals.
    *   *Posterior pillar:* This pillar is **short and strong**. It consists solely of the lateral half of the calcaneus.
*   **Summit:** The highest point (summit) of the arch lies at the level of the articular facets on the superior surface of the calcaneus, corresponding to the level of the subtalar joint. 

**Factors Maintaining the Lateral Longitudinal Arch**
The structural integrity and shape of the arch are maintained by a combination of bony shapes, powerful ligaments, and active muscle tendons.
1.  **Bony Factors:** 
    * The unique wedge shape of the cuboid bone.
    * The interlocking congruency of the calcaneocuboid joint.
2.  **Ligamentous Supports:**
    *   *Long plantar ligament* (The most crucial ligamentous support tying the calcaneus to the cuboid and metatarsals).
    *   *Short plantar ligament* (Plantar calcaneocuboid ligament).
3.  **Muscular Supports:**
    *   **[[Peroneus longus]]** (Tendon runs under the cuboid, providing a strong supportive sling).
    *   **Peroneus brevis**
    *   **Peroneus tertius**

**Mnemonic for the Bones of the Lateral Longitudinal Arch**
> **C**razy **C**ats **M**ake **45**!
> *   **C**alcaneus
> *   **C**uboid
> *   **M**etatarsals **4** and **5**

### Comparison Between the Medial and Lateral Longitudinal Arches

| Feature | Medial Longitudinal Arch | Lateral Longitudinal Arch |
| :--- | :--- | :--- |
| **Overall Height** | High and arched | Low and relatively flat |
| **Number of Bones** | More (Calcaneus, talus, navicular, 3 cuneiforms, 3 metatarsals) | Fewer (Calcaneus, cuboid, 2 metatarsals) |
| **Joint Mobility** | Highly mobile and resilient | Limited mobility, more rigid |
| **Primary Function** | Acts as a shock absorber | Transmits weight and forward thrust |
| **Keystone Bone** | Talus | Cuboid |
| **Summit Location** | Superior articular surface of the talus | Superior articular surface of the calcaneus |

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

---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 826
---

# Deltoid Ligament

The **deltoid ligament**, also known as the medial collateral ligament of the ankle joint, is a massive, strong, and triangular-shaped fibrous band situated on the medial aspect of the ankle. Its primary functional role is to stabilize the medial aspect of the ankle joint and strongly resist excessive eversion of the foot. 

> [!warning] Diagram Alert
> anatomical illustration showing the medial aspect of the ankle joint with the superficial and deep fibers of the deltoid ligament fanning out from the medial malleolus to the navicular calcaneus and talus

#### Proximal Attachment
The apex of this triangular ligament is attached proximally to the apex, as well as the anterior and posterior borders of the medial malleolus of the tibia.

#### Distal Attachments and Subdivisions
The fibers of the deltoid ligament fan out widely to attach to the adjacent tarsal bones. While recent anatomical studies and clinical evaluations suggest the ligament can be composed of up to eight different bands, it is classically and broadly divided into **superficial** and **deep** groups of fibers.

**1. Superficial Fibers**
These fibers travel further distally to cross the ankle and multiple tarsal joints:
*   *Anterior (Tibionavicular) fibers:* Pass anteriorly to insert onto the tuberosity of the navicular bone. Posterior to this insertion, they blend into the medial margin of the plantar calcaneonavicular ligament (commonly known as the spring ligament).
*   *Intermediate (Tibiocalcaneal) fibers:* Descend almost completely vertically from the medial malleolus to attach along the entire length of the sustentaculum tali of the calcaneus.
*   *Posterior (Superficial posterior tibiotalar) fibers:* Pass posterolaterally to insert onto the medial side of the [[talus]] and its medial tubercle.

**2. Deep Fibers**
These fibers are shorter, lie deep to the superficial fibers, and primarily cross only the true ankle (talocrural) joint:
*   *Anterior (Anterior tibiotalar) fibers:* Pass from the medial malleolus to insert onto the non-articular part of the medial surface of the talus.
*   *Intermediate fibers:* Occur deep to the superficial tibiocalcaneal ligament, descending vertically to the sustentaculum tali.
*   *Posterior (Deep posterior tibiotalar) fibers:* Pass posterolaterally to attach to the medial side of the talus and its medial tubercle.

#### Summary of Deltoid Ligament Components

| Fiber Group | Specific Band | Proximal Attachment | Distal Attachment |
| :--- | :--- | :--- | :--- |
| **Superficial** | Tibionavicular | Medial malleolus | Navicular tuberosity & spring ligament |
| | Tibiocalcaneal | Medial malleolus | Sustentaculum tali (calcaneus) |
| | Superficial posterior tibiotalar | Medial malleolus | Medial side and tubercle of talus |
| **Deep** | Anterior tibiotalar | Medial malleolus | Non-articular medial talar surface |
| | Deep intermediate fibers | Medial malleolus | Sustentaculum tali |
| | Deep posterior tibiotalar | Medial malleolus | Medial side and tubercle of talus |

#### Biomechanics and Clinical Anatomy
*   **Eversion Resistance:** The deltoid ligament is exceedingly strong—so strong that severe eversion forces (e.g., forcefully twisting the ankle outward) are more likely to cause an avulsion fracture of the medial malleolus rather than a pure tear of the ligament itself.
*   **Anteroposterior Stability:** The posterior fibers (tibiocalcanean and posterior tibiotalar bands) pass backwards and are crucial in resisting the forward displacement and translation of the tibia and fibula over the talus.
*   **Joint Support:** The anterior fibers lend significant support to the head of the talus by blending with and reinforcing the spring ligament, thereby helping to maintain the medial longitudinal arch of the foot.

**Mnemonic for the Distal Attachments of the Deltoid Ligament (Anterior to Posterior):**
* "**N**ever **C**all **T**om"
*   **N**avicular (Tibionavicular part)
*   **C**alcaneus (Tibiocalcaneal part)
*   **T**alus (Tibiotalar parts)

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

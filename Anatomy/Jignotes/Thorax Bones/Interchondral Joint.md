---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 439
---

# Interchondral Joint

### Interchondral Joints

The interchondral joints are articulations formed between the contiguous borders of adjacent costal cartilages in the thoracic cage. They provide structural continuity to the lower costal margin and participate in the dynamic movements of the thorax during respiration.

#### Joint Classification
The classification of the interchondral joints varies depending on the specific costal cartilages involved. 

| Articulating Structures | Type of Joint | Movement |
| :--- | :--- | :--- |
| Between the 5th and 9th costal cartilages (e.g., 8th and 9th connecting to the next higher cartilage) | Plane synovial joint | Slight gliding movements |
| Between the 9th and 10th costal cartilages | Fibrous joint (Syndesmosis) | Very restricted, rigid union |

*Note: The ends of the 11th and 12th costal cartilages are pointed and free, therefore forming no interchondral joints with adjacent cartilages.*

#### Structural Components & Ligaments
For the synovial variations of the interchondral joints (5th to 9th ribs), the structural integrity is maintained by multiple components:
1. **Fibrous Capsule:** Encloses the joint cavity and is lined internally by a thin synovial membrane.
2. **Fibrocartilaginous Articular Surfaces:** The articulating borders of the costal cartilages are covered by [[fibrocartilage]] rather than typical [[hyaline cartilage]].
3. **Interchondral Ligaments:**
   * *Lateral interchondral ligaments*
   * *Medial interchondral ligaments*
   These ligaments reinforce the joint capsule anteriorly and posteriorly, anchoring the adjacent cartilages firmly to prevent separation during the mechanical stress of breathing.

> [!warning] Diagram Alert
> Anterior view of the lower thoracic cage detailing the costal cartilages, the costal margin, and highlighting the synovial cavities and interchondral ligaments of the interchondral joints

#### Biomechanics and Function
* **Respiration:** The interchondral joints facilitate the flexible expansion of the thoracic cavity. They allow the lower ribs to glide over one another, contributing significantly to the *bucket-handle movement* (increasing the transverse diameter of the thorax) and the *pump-handle movement* (increasing the anteroposterior diameter) during deep inspiration.
* **Support:** They tether the false ribs (8th, 9th, and 10th) to the true ribs above, indirectly anchoring them to the [[sternum]] and forming the continuous sloping costal margin.

> **Mnemonic for Interchondral Joint Types:**
> *“**5** to **9** slide **fine** (synovial gliding), **9** and **10** hold **tight** (fibrous).”*

#### Clinical Anatomy
* **Costochondritis (Tietze Syndrome variant):** Inflammation can occasionally extend from the costochondral junctions to the interchondral joints, causing localized, sharp, non-cardiac chest pain that is exacerbated by coughing, deep breathing, or direct palpation.
* **Trauma:** Blunt force trauma to the lower anterior [[thoracic wall]] can result in the subluxation or dislocation of the interchondral joints, which may be associated with the tearing of the interchondral ligaments.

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

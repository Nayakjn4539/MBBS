---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 448
---

# Expiration

### Expiration (Mechanics of Respiration)

Expiration is the phase of the respiratory cycle where air is expelled from the lungs. It is governed by volume and pressure changes within the thoracic cavity. A decrease in the intrathoracic volume leads to an increase in intra-alveolar pressure, which drives the expiration of air down the pressure gradient. Notably, the combined expiratory movements of the thorax and abdomen do not completely empty the lungs; a large residual volume of gas remains to minimize fluctuations in blood gas composition.

#### Quiet Expiration
*   **Mechanism:** Quiet expiration is primarily a passive process.
*   **Driving Forces:** The air is expelled mainly by the natural elastic recoil of the chest wall and the pulmonary alveoli. 
*   **Muscular Tone:** It is also partly assisted by the resting tone of the abdominal muscles, which gently push the abdominal viscera upward against the respiratory diaphragm.

#### Deep and Forced Expiration
*   **Mechanism:** Unlike quiet expiration, deep and forced expiration is an active process requiring forceful muscle contractions.
*   **Primary Muscles:** It is brought about by the strong contraction of the abdominal muscles and the [[latissimus dorsi]].
*   **Accessory Muscles:** The [[internal intercostal muscles]], whose fibers run downward and medially, also assist in active expiration along with the anterior abdominal wall muscles.

> [!warning] Diagram Alert
> mechanism of quiet versus forced expiration showing the passive recoil of the lungs and the active contraction of the abdominal muscles and latissimus dorsi

#### Topographical Changes During Expiration
*   **Respiratory Diaphragm:** During expiration, the respiratory diaphragm relaxes and ascends into the thoracic cavity. 
*   **Maximum Ascent:** After a forced expiration, the right dome of the [[diaphragm]] is elevated to the level of the fourth costal cartilage anteriorly, whereas the left dome lies approximately one costal cartilage level lower.

#### Summary of Muscle Involvement

| Type of Expiration | Principal Muscles / Forces Involved | Mechanism of Action |
| :--- | :--- | :--- |
| **Quiet Expiration** | None (Passive process), resting tone of abdominal muscles | Driven by the elastic recoil of the pulmonary alveoli and the chest wall. |
| **Forced Expiration** | Abdominal muscles, latissimus dorsi, internal intercostal muscles | Active muscle contraction forcefully depresses the [[ribs]] and pushes the respiratory diaphragm upwards. |

> *Mnemonic for Intercostal Muscle Actions:*
> **E**xternal intercostals = **I**nspiration.
> **I**nternal intercostals = **E**xpiration. 
> *(The first letters are opposites: **E** pairs with **I**, and **I** pairs with **E**).*

#### Applied and Clinical Anatomy
*   **Paradoxical Respiration (Flail Chest):** In cases of severe chest trauma resulting in abnormally mobile (flail) segments of the ribs, the mechanics of respiration are reversed locally. During expiration, the affected ribs are pushed out of the chest wall rather than retracting inward.
*   **[[Bronchial Asthma]]:** This common respiratory disease involves bronchospasm of the smooth muscles in the walls of the bronchioles. The patient experiences significant difficulty specifically during the expiration phase, which is typically accompanied by clinical wheezing.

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

---
status: pending
tags: []
subject: Physiology
topic: Respiratory System
up: 521
---

# Tracheobronchial Tree

### Weibel's Lung Model (The Tracheobronchial Tree)
The tracheobronchial tree represents the branching architecture of the respiratory system. According to E.R. Weibel, the air passage divides 23 times from the [[trachea]] down to the alveolar sacs. This dichotomous (asymmetrical) branching significantly increases the total surface area with each successive generation. 

The tree is divided anatomically and physiologically into two major zones: the [[conducting zone]] and the [[respiratory zone]].

> [!warning] Diagram Alert
> Diagram illustrating Weibel's Lung Model showing the 23 generations of airway branching, divided clearly into the conducting zone (generations 0-16) and the respiratory zone (generations 17-23)

#### 1. The Conducting Zone (Generations 0 to 16)
The conducting zone transports air to the deeper lung structures but does **not** participate in gaseous exchange. Because no gas exchange occurs here, the air volume in this region constitutes the [[anatomical dead space]] (normally about 150 ml in healthy subjects).

*   **Generations & Components:**
    *   **Zone 0:** Trachea.
    *   **Zones 1–3:** Bronchi (Main stem, lobar, and segmental bronchi).
    *   **Zones 4–15:** Bronchioles.
    *   **Zone 16:** Terminal bronchioles (the smallest airways without alveoli).
*   **Functions:**
    *   **Conduit:** Transports air to the respiratory unit.
    *   **Conditioning:** Warms and humidifies inspired air to body temperature.
    *   **Protection:** Entraps, filters, and clears particles larger than 10 µm from the inspired air via the mucociliary clearance system.

#### 2. The Respiratory Zone (Generations 17 to 23)
The respiratory zone is the functional region where gaseous exchange takes place. It holds the largest volume of the lung (approximately 2500 mL) and boasts a massive surface area of roughly 70 m².

*   **Generations & Components:**
    *   **Zones 17–19:** Respiratory bronchioles.
    *   **Zones 20–22:** Alveolar ducts.
    *   **Zone 23:** Alveolar sacs (and individual [[alveoli]]).

---

### Anatomical & Histological Features

**Gross Anatomy Highlights:**
*   The trachea branches into two main stem bronchi.
*   *Clinical Correlation:* The right main bronchus has a larger diameter and is more parallel to the trachea than the left bronchus. As a result, inhaled foreign bodies and respiratory infections are much more likely to lodge in the right lung.
*   The main bronchi divide into lobar bronchi (one for each lobe) and then into segmental bronchi, terminating eventually as terminal bronchioles.

**Histology & Cellular Composition:**
*   **Epithelium:** The upper conducting airways are lined by pseudostratified columnar ciliated epithelium. The epithelium gradually transitions to cuboidal and eventually squamous as it reaches the alveoli.
*   **Key Cells:**
    *   **Ciliated cells and [[Goblet cells]] (surface secretory cells):** Form the mucociliary escalator. Mucus traps particles, and the cilia (powered by the motor protein dynein) propel the gel layer and sol layer upwards to clear the airway. 
    *   *Pathology Alert:* An absence of functional dynein results in Kartagener syndrome (immotile cilia syndrome), leading to recurrent respiratory infections and infertility.
    *   **Submucosal glands:** Present in the larger airways, helping produce mucus.
    *   **Basal cells:** Act as progenitor stem cells for airway repair.
    *   **Club cells (Clara cells):** Found prominently in the terminal bronchioles. These are nonciliated cuboidal cells that secrete defense markers and also act as stem cells for tissue regeneration.
*   **Supporting Structures:** Cartilage rings and plates keep the larger airways (trachea and bronchi) open but are completely absent in the bronchioles. In contrast, airway smooth muscle becomes a prominent feature in the walls of the bronchioles, allowing for regulation of [[airway resistance]].

---

### Blood Supply & Innervation

**Blood Supply:**
*   **[[Bronchial circulation]]:** Derived from the descending aorta, this high-pressure, low-flow system nourishes the conducting airways (down to the terminal bronchioles), pleura, and [[lymph nodes]].
*   **[[Pulmonary circulation]]:** A low-pressure, high-flow system that supplies the respiratory zone (starting at the respiratory bronchioles) to facilitate gas exchange. 

**Autonomic Innervation:**
*   **Parasympathetic Control (Vagus nerve):** Releases [[acetylcholine]], which binds to [[muscarinic receptors]] to induce bronchoconstriction and increase mucus secretion. 
*   **Sympathetic Control:** Sympathetic nerves mainly innervate glands and blood vessels, but circulating [[catecholamines]] bind to β2 receptors on the airway smooth muscle to cause robust bronchodilation.
*   **Non-adrenergic Non-cholinergic (NANC) System:** Mediators such as vasoactive intestinal polypeptide (VIP) induce bronchodilation, while substance P can cause bronchoconstriction.

---

### Summary Table: Conducting Zone vs. Respiratory Zone

| Feature | Conducting Zone | Respiratory Zone |
| :--- | :--- | :--- |
| **Generations** | 0 to 16 | 17 to 23 |
| **Primary Components** | Trachea, bronchi, bronchioles, terminal bronchioles | Respiratory bronchioles, alveolar ducts, alveolar sacs |
| **Function** | Air transport, warming, humidification, filtration | Gas exchange |
| **Contribution to Volume** | Anatomical dead space (~150 mL) | Massive exchange volume (~2500 mL) |
| **Cartilage** | Present (trachea, bronchi) | Absent |
| **Blood Supply** | Bronchial circulation | Pulmonary circulation |

---

**Mnemonic to remember the Tracheobronchial Tree sequence:**
**T**all **B**oys **B**ring **T**en **R**ed **A**pples
*   **T**rachea
*   **B**ronchi
*   **B**ronchioles
*   **T**erminal bronchioles
*   **R**espiratory bronchioles
*   **A**lveolar ducts/sacs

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

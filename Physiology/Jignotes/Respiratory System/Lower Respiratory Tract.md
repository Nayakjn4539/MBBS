---
status: pending
tags: []
subject: Physiology
topic: Respiratory System
up: 520
---

# Lower Respiratory Tract

### Organization of the Lower Respiratory Tract

The lower respiratory tract begins just below the vocal cords and consists of the [[trachea]], the branching airways, and the [[alveoli]]. Functionally, the lower airways are divided into two distinct zones: the [[conducting zone]] and the [[respiratory zone]]. 

> [!warning] Diagram Alert
> structural features of the lower respiratory tract including the bronchial tree and alveolar sacs

#### 1. The Conducting Zone
The conducting zone represents the first 16 generations of the airway tree. These structures do not participate in gas exchange and collectively form the [[anatomical dead space]]. 
*   **Components:** Trachea, bronchi, bronchioles, and terminal bronchioles.
*   **Functions:** Transports air to the deeper respiratory structures, warms and humidifies inspired air, and clears particulates.
*   **Anatomical Clinical Correlate:** The right main bronchus has a larger diameter and runs more parallel with the trachea than the left. Because of this vertical orientation, inhaled [[Trauma to external ear#Foreign Bodies|foreign bodies]] are much more likely to lodge in the right lung, making right-sided lung infections more common.
    *   *Mnemonic:* **"Inhale a bite, goes down the Right"** (The right bronchus is wider, shorter, and more vertical).

**Histology of the Conducting Airways**
*   **Epithelium:** The conducting airways are lined by a pseudostratified columnar ciliated epithelium.
*   **Stem Cells:** Basal cells and Club cells (formerly known as Clara cells) act as progenitor cells for mucosal regeneration and repair after injury.
*   **Mucociliary Clearance System:** This vital defense mechanism traps and removes inhaled debris. It consists of a watery sol layer (periciliary fluid) in which the cilia beat, topped by a sticky, viscoelastic gel layer (mucus). 

**Airway Smooth Muscle Regulation**
The caliber of the conducting airways is strictly controlled by autonomic innervation and local chemical mediators.
*   ***Bronchoconstriction*** is mediated by parasympathetic activation (via [[acetylcholine]]), [[histamine]], and [[leukotrienes]] (which are the most potent bronchoconstrictors).
*   ***Bronchodilation*** is achieved via sympathetic activation (acting on beta-2 adrenergic receptors), [[nitric oxide]], and [[prostaglandins]].

---

#### 2. The Respiratory Zone
The respiratory zone comprises the final 7 generations of the airway tree and is exclusively dedicated to gas exchange.
*   **Components:** Respiratory bronchioles, alveolar ducts, and alveolar sacs.
*   **Capacity:** A healthy adult lung contains approximately 500 million alveoli. Together, they provide a massive surface area of roughly 70 square meters for maximal gas diffusion.

**Cells of the Alveoli (Pneumocytes)**
The alveolar epithelium is composed of two primary types of cells, alongside immune sentinels.

| Cell Type | Morphological Features | Primary Functions |
| :--- | :--- | :--- |
| **Type I epithelial cells** | Large, flat (squamous) shape; comprise 96% to 98% of the alveolar surface area. | Form the primary structural barrier for gas exchange. |
| **Type II epithelial cells** | Small, cuboidal shape; fewer in total surface area but greater in number. | Produce [[Pulmonary Surfactant\|surfactant]] (stored in lamellar bodies) to reduce surface tension and prevent alveolar collapse; also act as [[Haematopoetic Stem cell transplantation\|stem cells]] to replace damaged Type I cells. |

*   **Alveolar macrophages:** Also known as "dust cells," these belong to the [[mononuclear phagocyte system]]. They patrol the alveolar spaces to phagocytize foreign material, bacteria, and cellular debris. 

---

### Applied Physiology of the Lower Respiratory Tract

**1. Obstructive Pulmonary Diseases**
These diseases are characterized by impeded airflow through the conducting airways.
*   **[[Asthma]]:** A chronic inflammatory disease primarily mediated by [[lymphocytes]] and [[Neutrophil Structure and Function|eosinophils]], presenting with reversible bronchospasm and increased mucus production.
*   **[[Chronic bronchitis]]:** Commonly seen in smokers, it features a marked increase in mucus-secreting cells and excessive mucus production.
*   **[[Bronchiolitis]]:** Inflammation of the bronchioles typically occurring in young infants, usually caused by the [[respiratory syncytial virus]] (RSV).
*   **[[Cystic fibrosis]]:** An autosomal recessive disorder caused by mutations in the CFTR gene on chromosome 7. The mutation causes defective chloride channels, leading to reduced water and chloride secretion into the airway mucus. The resulting thick, highly viscous mucus impairs mucociliary transport, leading to recurrent, life-threatening pulmonary infections (often by *Pseudomonas aeruginosa*).

**2. Kartagener Syndrome (Immotile Cilia Syndrome)**
This condition results from the genetic absence of the motor protein dynein, which is required for normal ciliary beating. 
*   *Clinical Triad:* Patients typically present with poor respiratory clearance leading to chronic infections, situs inversus (improper rotation of internal organs due to absent embryonic ciliary movement), and asthenospermia (male infertility due to immotile sperm).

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

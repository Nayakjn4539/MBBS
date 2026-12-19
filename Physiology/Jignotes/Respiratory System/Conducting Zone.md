---
status: pending
tags: []
subject: Physiology
topic: Respiratory System
up: 522
---


# Conducting Zone of the Respiratory System

The conducting zone consists of the first 16 generations of the airway tree, mapped according to the Weibel model. It spans from the [[trachea]] down to the terminal bronchioles and functions as a conduit to transport air to the [[respiratory zone]], without participating in gas exchange. Because no gas exchange occurs here, this region constitutes the [[anatomical dead space]], which has a normal volume of approximately 150 mL in an adult.

> [!warning] Diagram Alert
> Flowchart showing the Weibel model of airway branching from the trachea down to the terminal bronchioles, highlighting the 16 generations of the conducting zone

### Components of the Conducting Zone

The airways branch dichotomously to greatly expand the surface area of the lung tissue. 

| Airway Generation | Component | Key Structural Characteristics |
| :--- | :--- | :--- |
| **Generation 0** | Trachea | Supported by C-shaped cartilage rings; prominent mucosal and submucosal layers. |
| **Generations 1–10** | Bronchi | Contain irregular cartilage plates; rich in goblet cells and submucosal glands. |
| **Generations 11–15** | Bronchioles | Lack cartilage and submucosal glands; rely on airway smooth muscle to maintain patency. |
| **Generation 16** | Terminal bronchioles | Smallest conducting airways; lined by cuboidal epithelium; prominent club cells (Clara cells). |

### Functions

*   **Air Conduction:** Provides a low-resistance pathway for airflow to reach the gas-exchanging [[alveoli]].
*   **Air Conditioning:** Warms and humidifies inspired air to body temperature and full saturation before it reaches the deep lungs.
*   **Host Defense:** Traps inhaled particles and microbes using the mucociliary clearance system (mucus layer and ciliary beating) and local immune secretions.
*   **Anatomical Dead Space:** Harbors the volume of air (~150 mL) that is "wasted" in each breath because it does not undergo gaseous exchange.

### Histology and Cellular Composition

The conducting airways are predominantly lined by pseudostratified columnar ciliated epithelium, which rests on a basement membrane and lamina propria.

*   **Ciliated epithelial cells:** Contain cilia equipped with the motor protein dynein, which beat rhythmically to clear mucus and trapped debris upward toward the pharynx.
*   **Goblet cells & Submucosal Glands:** Secrete the sticky mucus layer (gel layer) that lies on top of a watery periciliary fluid (sol layer) to trap particulates.
*   **Club cells (Clara cells):** Non-ciliated cuboidal epithelial cells predominant in the terminal bronchioles. They secrete defensive markers, modulate inflammation, and act as [[Haematopoetic Stem cell transplantation|stem cells]] for epithelial regeneration.
*   **Basal cells:** Act as primary progenitor cells for the repair and regeneration of the airway epithelium following injury.

### Regulation of Airway Smooth Muscle

The caliber of the conducting airways is tightly regulated by the [[autonomic nervous system]] and local humoral factors, dictating [[airway resistance]].

| State | Mediators / Nervous System | Receptors / Action |
| :--- | :--- | :--- |
| **Bronchoconstriction** | Parasympathetic nervous system <br> [[Histamine]] <br> [[Leukotrienes]] | Release of [[acetylcholine]] causing smooth muscle contraction. <br> Local inflammatory release. <br> Most potent constrictors. |
| **Bronchodilation** | Sympathetic nervous system <br> [[Nitric oxide]] (NO) <br> Vasoactive intestinal polypeptide (VIP) <br> [[Prostaglandins]] | Activation of beta-2 adrenergic receptors. <br> Nonadrenergic noncholinergic (NANC) neural release. <br> Potent smooth muscle relaxation. <br> Local chemical mediators. |

> **Mnemonic:** To remember the major bronchoconstrictors, think of **HALP**: **H**istamine, **A**cetylcholine, **L**eukotrienes, **P**arasympathetic nervous system.

### Applied Physiology & Clinical Significance

*   **Obstructive pulmonary disease:** Pathologies such as [[Asthma]], [[Chronic bronchitis]], and [[Bronchiolitis]] primarily afflict the conducting airways. They lead to airflow obstruction via bronchospasm, excessive mucus production, and airway inflammation.
*   **Kartagener syndrome:** A subset of primary ciliary dyskinesia where a genetic absence of the motor protein dynein leads to immotile cilia. This impairs the mucociliary clearance system, resulting in recurrent respiratory infections.
*   **[[Cystic fibrosis]]:** An autosomal recessive disease caused by mutations in the CFTR gene. It leads to defective chloride secretion, creating thick, viscous mucus that obstructs the conducting airways and predisposes the patient to chronic infections (e.g., by *Pseudomonas aeruginosa*).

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

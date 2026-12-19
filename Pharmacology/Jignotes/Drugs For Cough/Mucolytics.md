---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Cough
up: 205
---

# Mucolytics

**Definition & Overview:**
Mucolytics are pharmacological agents that reduce the viscosity (thickness) of sputum, making it easier to expectorate from the respiratory tract. They are primarily used in the management of a **productive cough** where thick, tenacious mucus plugs are present. 

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of different mucolytic agents (depolymerization of mucopolysaccharides vs. cleavage of disulfide bonds) converting thick mucus to thin mucus

#### Classification of Mucolytics
The major Mucolytics clinically used include:
1. **Bromhexine**
2. **Ambroxol**
3. **Acetylcysteine**
4. **Carbocisteine**

*Mnemonic to remember Mucolytics:* **CABA** clears the airways!
*   **C** = **Carbocisteine**
*   **A** = **Ambroxol**
*   **B** = **Bromhexine**
*   **A** = **Acetylcysteine**

---

#### Individual Drug Profiles

##### 1. Bromhexine
*   **Source:** It is a synthetic derivative of the alkaloid *vasicine*, which is obtained from the plant *Adhatoda vasica* (Vasaka).
*   **Mechanism of Action:** 
    *   Acts as both a mucolytic and mucokinetic agent.
    *   It directly depolymerizes [[mucopolysaccharides]].
    *   It stimulates the release of [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]] which break down the network of fibers in tenacious sputum.
*   **Clinical Use:** Very effective in dissolving hard mucus plugs.
*   **Side Effects:** Rhinorrhea, lacrimation, gastric irritation, and [[hypersensitivity]].

##### 2. Ambroxol
*   **Pharmacology:** It is the active metabolite of **Bromhexine**.
*   **Mechanism of Action:** Similar to bromhexine; it depolymerizes mucopolysaccharides to liquefy the mucus.
*   **Clinical Profile:** Shares identical uses and a similar side-effect profile with bromhexine, but is generally preferred due to better efficacy and tolerance.

##### 3. Acetylcysteine (N-acetylcysteine)
*   **Mechanism of Action:** Works by breaking and opening the disulfide bonds in [[mucoproteins]] present in the sputum, which drastically reduces mucus viscosity.
*   **Administration Routes:** Can be given orally, via inhalation (10-20% nebulized solution), or directly instilled into the respiratory tract (e.g., via a tracheostomy tube).
*   **Adverse Effects & Precautions:** It has the potential to breach the gastric mucus barrier when administered orally, leading to significant gastric irritation.

##### 4. Carbocisteine
*   **Mechanism of Action:** Liquefies viscid sputum using a mechanism similar to **Acetylcysteine**.
*   **Administration:** Administered orally.
*   **Contraindications:** It is known to break the gastric mucus barrier. Therefore, it is strictly **contraindicated** in patients with a history of [[Peptic Ulcer Disease|peptic ulcer]] disease.
*   **Adverse Effects:** Gastric discomfort and skin rashes.

---

#### Summary Table: Comparison of Major Mucolytics

| Drug | Primary Mechanism of Action | Notable Features & Side Effects |
| :--- | :--- | :--- |
| **Bromhexine** | Depolymerizes mucopolysaccharides; liberates lysosomal enzymes | Plant derivative (*Adhatoda vasica*); Causes rhinorrhea & lacrimation |
| **Ambroxol** | Depolymerizes mucopolysaccharides | Active metabolite of Bromhexine |
| **Acetylcysteine** | Opens disulfide bonds in mucoproteins | Can be nebulized; Breaches gastric mucus barrier |
| **Carbocisteine** | Similar to Acetylcysteine | Contraindicated in peptic ulcer; causes gastric discomfort |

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

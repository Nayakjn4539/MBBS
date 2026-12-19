---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 751
---

# Pathophysiology of Peptic Ulcer

### [[Peptic Ulcer Disease]] Pathophysiology

Peptic ulcer represents macroscopic damage to the gastric mucosa or deeper tissue exposed to gastric acid and [[pepsin]]. The core pathophysiological principle is a disruption of the delicate balance between aggressive injurious factors and defensive mucosal factors in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].

> [!warning] Diagram Alert
> scale or balance showing aggressive factors like acid and pepsin outweighing defensive factors like prostaglandins and bicarbonate leading to mucosal ulceration

#### 1. The Core Imbalance
To understand the pathophysiology of a peptic ulcer, it is essential to understand the two opposing forces operating in the stomach:

| **Aggressive Factors** (The Villains) | **Defensive Factors** (The Heroes) |
| :--- | :--- |
| Gastric acid (Hydrochloric acid / HCl) | Gastric mucus layer |
| Pepsin | Bicarbonate ions |
| [[Helicobacter pylori]] | [[Prostaglandins]] (PGE2, PGI2) |
| Nonsteroidal anti-inflammatory drugs (NSAIDs) | Adequate mucosal blood flow |
| Stress, smoking, alcohol | [[Nitric oxide]] and various growth factors |

> **Mnemonic for major ulcer causes:** **HAPy NSAIDs**
> **H** = Helicobacter pylori
> **A** = Acid
> **P** = Pepsin
> **NSAIDs** = Nonsteroidal anti-inflammatory drugs

#### 2. Physiology of Gastric Secretion
The stomach secretes about 2.5 liters of gastric juice daily. Normal gastric function relies on specific cells:
*   **[[Parietal cells]] (Oxyntic cells):** Secrete hydrochloric acid and [[Vitamin B12|intrinsic factor]].
*   **[[Chief cells]] (Peptic cells):** Secrete pepsinogen (which is converted to the active proteolytic enzyme pepsin by gastric acid).
*   **Superficial epithelial cells:** Secrete alkaline mucus and bicarbonate ions to form a protective physical and chemical barrier against gastric acid.
*   **G cells:** Secrete the hormone [[gastrin]].
*   **Enterochromaffin-like cells (ECL cells):** Secrete [[histamine]].
*   **D cells:** Secrete [[somatostatin]].

#### 3. Regulation of Gastric Acid Secretion
The parietal cell is the primary driver of acid production. The secretion of gastric acid by parietal cells is highly regulated by specific receptors and pathways:

*   **Stimulatory Pathways (Increase Acid):**
    1.  **Neural:** The vagus nerve releases [[Acetylcholine]] (ACh) which binds to M3 receptors on the parietal cell.
    2.  **Paracrine:** ECL cells release Histamine which binds to H2 receptors on the parietal cell to elevate intracellular [[Adenylyl Cyclase-cAMP System|cAMP]].
    3.  **Endocrine:** G cells release Gastrin which binds to CCK2 receptors on both the ECL cells (releasing more histamine) and the parietal cell directly.
*   **Inhibitory Pathways (Decrease Acid):**
    1.  **Prostaglandins (PGE2 & PGI2):** Bind to EP3 receptors on the parietal cell to decrease gastric acid secretion. They also stimulate the secretion of mucus and bicarbonate ions, and bring about vasodilation to increase protective mucosal blood flow.
    2.  **Somatostatin:** Released by D cells to inhibit gastrin release from G cells.

*   **The Final Common Pathway:**
    All stimulatory pathways ultimately activate the membrane-bound **H+, K+-ATPase pump** (the proton pump) located on the parietal cell. This pump plays an important role in the final step of gastric acid secretion by actively exchanging intracellular H+ for luminal K+.

> [!warning] Diagram Alert
> parietal cell showing receptors for acetylcholine, histamine, gastrin, and prostaglandins, all converging on the H+/K+ ATPase proton pump

#### 4. Role of Major Etiological Agents
In most cases, peptic ulcers are caused by Helicobacter pylori infection or the use of NSAIDs. These agents tip the balance in favor of the aggressive factors:

*   **Helicobacter pylori Infection:**
    *   Accounts for up to 60% of peptic ulcers.
    *   *Mechanism:* The bacteria colonize the stomach and impair the production of somatostatin by D cells.
    *   *Result:* Decreased somatostatin leads to a loss of inhibition on G cells, resulting in hypersecretion of gastrin and subsequently increased acid production.
    *   *Direct Damage:* Ammonia produced by the bacterial enzyme urease may also directly damage the epithelial cells.

*   **NSAIDs (e.g., Aspirin, Ibuprofen):**
    *   *Mechanism:* NSAIDs induce ulcers via the inhibition of the cyclooxygenase ([[Cyclooxygenase Inhibitors|COX]]) enzyme.
    *   *Result:* This completely blocks the synthesis of protective prostaglandins in the gastric mucosa.
    *   *Consequence:* The loss of this protective influence results in decreased mucus and bicarbonate secretion, increased acid secretion, and compromised mucosal blood flow, leaving the tissue highly vulnerable.

#### 5. Gastric vs. Duodenal Ulcers
While both share the common mechanism of acid/pepsin-induced mucosal injury, the specific pathophysiological bias differs slightly based on location:
*   **[[Duodenal ulcers]]:** Typically associated with an absolute hypersecretion of acid (especially elevated basal nocturnal acid secretion) and reduced duodenal bicarbonate production.
*   **Gastric ulcers:** Often present with normal or even diminished acid production. The primary defect here is a severely weakened mucosal defense mechanism that allows normal levels of acid to cause injury. (Note: Although acid levels may be low, an ulcer rarely forms in the complete absence of acid).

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

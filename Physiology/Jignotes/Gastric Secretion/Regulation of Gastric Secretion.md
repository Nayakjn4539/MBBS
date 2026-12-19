---
status: pending
tags: []
subject: Physiology
topic: Gastric Secretion
up: 631
---

# Regulation of Gastric Secretion

### Overview of Gastric Secretion Regulation
The regulation of gastric secretion is a highly coordinated process involving neural, endocrine, and paracrine pathways. These mechanisms ensure that the production of [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] (HCl), pepsinogen, and mucus is precisely matched to the physiological requirements for digestion and protection of the gastric mucosa.

> [!warning] Diagram Alert
> pathways of gastric acid regulation showing the interactions between the vagus nerve, g cells, ecl cells, and parietal cells

### Key Stimulatory Mediators
The secretion of gastric acid by [[parietal cells]] is driven by three primary secretagogues. Each binds to a specific receptor on the basolateral membrane of the parietal cell.

*   **[[Acetylcholine]] (ACh):** 
    *   **Source:** Released from the Vagus nerve (parasympathetic efferents) and intrinsic enteric neurons.
    *   **Pathway:** Neurocrine.
    *   **Receptor & Mechanism:** Binds to M3 muscarinic receptors, leading to the opening of Ca2+ channels and a rise in intracellular [[calcium]].
*   **[[Gastrin]]:** 
    *   **Source:** Secreted by G cells located in the gastric antrum. Its release is stimulated by the presence of [[amino acids]], oligopeptides, and gastrin-releasing peptide (GRP) from vagal endings.
    *   **Pathway:** Endocrine (travels via the bloodstream).
    *   **Receptor & Mechanism:** Binds to CCK2 receptors (cholecystokinin type 2 receptors), causing a rise in intracellular calcium.
*   **[[Histamine]]:** 
    *   **Source:** Released by Enterochromaffin-like cells (ECL cells) situated within the [[oxyntic glands]] of the gastric corpus. 
    *   **Pathway:** Paracrine.
    *   **Receptor & Mechanism:** Binds to H2 receptors, activating adenylyl cyclase to elevate intracellular levels of [[Adenylyl Cyclase-cAMP System|cAMP]].

**Synergism of Mediators:**
Acetylcholine, gastrin, and histamine strongly potentiate one another's actions on the parietal cell. The combined effect is greater than the sum of their individual effects. 
> *Clinical Pearl:* Because of this synergism, blocking just one receptor type (e.g., using [[H2 receptor antagonists]] like [[cimetidine]]) significantly decreases overall gastric acid secretion.

### The Phases of Gastric Secretion
The integrated response to a meal is traditionally divided into three functional phases:

#### 1. Cephalic Phase
This phase readies the stomach for incoming food and accounts for approximately 30% of total gastric secretion.
*   **Stimuli:** Anticipation, sight, smell, and taste of food.
*   **Mechanism:** Entirely mediated by neural mechanisms. Higher brain centers activate the dorsal vagal complex in the medulla. 
*   **Efferent Action:** The Vagus nerve stimulates parietal cells directly (via ACh) and indirectly stimulates G cells (via GRP) to release gastrin.

#### 2. Gastric Phase
This phase is quantitatively the most significant, accounting for 50-60% of total gastric secretion.
*   **Stimuli:** The physical presence of food (causing gastric distension) and the chemical composition of the food (breakdown products like peptides and amino acids).
*   **Mechanism:** Involves both neural and hormonal pathways:
    *   *Mechanical:* Gastric distension activates local enteric short reflexes and central vagovagal reflexes to further stimulate parietal cells and G cells.
    *   *Chemical:* Amino acids directly stimulate G cells in the gastric antrum to release gastrin.

#### 3. Intestinal Phase
This phase regulates the rate at which chyme empties into the [[Parts of GI System|duodenum]] and contributes a much smaller fraction to total secretion.
*   **Stimuli:** Presence of acidic chyme, distension, and protein digestion products in the small intestine.
*   **Mechanism:** Initially, a small amount of gastrin is released from intestinal G cells (causing brief stimulation). This is rapidly overpowered by strong inhibitory hormonal and neural signals to prevent excessive acidity in the duodenum.

| Phase | Main Stimuli | Primary Mediators | Contribution to Secretion |
| :--- | :--- | :--- | :--- |
| **Cephalic Phase** | Sight, smell, taste, chewing | Neural (Vagus nerve, ACh, GRP) | ~ 30% |
| **Gastric Phase** | Gastric distension, peptides, amino acids | Neural (vagovagal reflexes), Hormonal (gastrin) | 50 - 60% |
| **Intestinal Phase** | Chyme in duodenum | Hormonal ([[secretin]], GIP), Neural (enterogastric reflex) | Small (mostly inhibitory) |

### Inhibitory Mechanisms & Autoregulation
To prevent unchecked acid production and damage to the gastric mucosa, robust feedback inhibition systems exist.

#### 1. Autoregulation via Somatostatin
*   **Trigger:** When the pH of gastric contents falls below 3.0 (especially < 2.0), autoregulation is initiated.
*   **Effector:** D cells in the gastric antrum and corpus are stimulated by the high H+ concentration.
*   **Action:** D cells release the paracrine hormone [[somatostatin]]. 
*   **Mechanism:** Somatostatin exerts direct negative feedback by inhibiting G cells (halting gastrin release), ECL cells (halting histamine release), and directly suppressing parietal cells.

> [!warning] Diagram Alert
> feedback regulation of gastric acid secretion showing the role of luminal H+ triggering somatostatin release from D cells to inhibit G cells

#### 2. The Enterogastric Reflex
*   **Trigger:** Distension of the small bowel, presence of luminal acid, protein breakdown products, or mucosal irritation.
*   **Action:** Triggers an inhibitory neural reflex through the myenteric plexus, sympathetic nerves, and vagus nerves that dramatically reduces gastric secretion and slows [[gastric emptying]].

#### 3. Inhibitory Intestinal Hormones (Enterogastrones)
The presence of fat, acid, and hypertonic solutions in the duodenum stimulates the release of several inhibitory hormones into the blood:
*   **Secretin:** Released by S cells in response to acid. Inhibits gastrin release and parietal cell function.
*   **[[Gastric Inhibitory Peptide]] (GIP):** Released by K cells in response to fats and glucose. Inhibits gastric acid secretion.
*   **[[Peptide YY]]:** Released by L cells in response to lipids; acts as an "ileal brake" to inhibit gastric acid secretion and motility.
*   **Vasoactive Intestinal Polypeptide (VIP) & [[Glucagon]]:** Also exert inhibitory effects on gastric secretion.

> **Mnemonic for Gastric Secretion Stimulants:**
> **HAG** makes Acid!
> **H**istamine
> **A**cetylcholine
> **G**astrin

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

---
status: pending
tags: []
subject: Physiology
topic: Secretion Of Large Intestine
up: 666
---

# Water and Electrolyte Absorption

### General Principles of Colonic Fluid Balance

The major physiological function of the large intestine is the absorption of water and electrolytes from the luminal contents. 
*   **Volume Handled:** The colon receives about 2 liters of isotonic chyme daily from the ileum. 
*   **Absorptive Capacity:** It absorbs approximately 90% of this fluid load, resulting in the excretion of only about 200 mL of fluid in the feces daily.
*   **Net Movement:** The net transport in the large intestine primarily involves the reabsorption of [[sodium]] and water, accompanied by the active secretion of [[potassium]] and bicarbonate. 

> [!warning] Diagram Alert
> cellular mechanisms of sodium, chloride, and short-chain fatty acid absorption along with potassium and bicarbonate secretion in a colonocyte

### Mechanisms of Electrolyte Transport

Fluid absorption in the colon is driven predominantly by three distinct sodium transport processes:

1.  **Electroneutral NaCl Absorption**
    *   Occurs via the coupled activity of a sodium/hydrogen exchanger (NHE) and a chloride/bicarbonate exchanger on the apical membrane of colonocytes.
    *   This electroneutral mechanism is stimulated by various growth factors and inhibited by hormones that increase intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] levels.
2.  **Short-Chain Fatty Acid (SCFA)-Coupled Sodium Absorption**
    *   Bacterial flora in the colon metabolize undigested dietary fibers into short-chain fatty acids (such as acetate, propionate, and butyrate).
    *   These SCFAs are absorbed by sodium-monocarboxylate transporters (SMCTs) situated on the apical membrane.
    *   The uptake of SCFAs is driven by the low intracellular sodium concentration maintained by the basolateral Na+,K+-ATPase. 
    *   Once inside the cell, these fatty acids are utilized for intracellular metabolism and provide a crucial energy source for the colonocytes.
3.  **Electrogenic Sodium Absorption**
    *   In the distal colon, sodium is absorbed through the highly specific epithelial sodium channel (ENaC).
    *   This electrogenic mechanism allows sodium to enter down its electrochemical gradient without coupled ion exchange.
    *   The basolateral Na+,K+-ATPase subsequently pumps the sodium into the interstitial fluid, creating an osmotic gradient that drives water absorption.

#### Potassium and Bicarbonate Secretion
*   **Potassium Secretion:** While sodium is reabsorbed, potassium is secreted in large amounts into the colonic lumen. 
*   **Bicarbonate Secretion:** The colon secretes significant quantities of bicarbonate (HCO3-), raising the luminal pH to approximately 8.0 (alkaline). This secretion primarily serves to neutralize the acids formed by colonic bacteria.

| Ion | Net Direction of Movement | Primary Transport Mechanism/Channel | Regulatory Factors |
| :--- | :--- | :--- | :--- |
| **Sodium (Na+)** | Absorption | NHE (coupled), SMCTs (with SCFAs), ENaC (electrogenic) | Upregulated by [[aldosterone]] |
| **Chloride (Cl-)** | Absorption | Chloride/bicarbonate exchanger | Coupled with Na+ absorption |
| **Potassium (K+)** | Secretion | Apical K+ channels | Driven by lumen-negative potential |
| **Bicarbonate (HCO3-)** | Secretion | Cl-/HCO3- exchanger | Neutralizes bacterial acid |

### Mechanism of Water Absorption

The absorption of water in the large intestine is entirely a passive process driven by osmotic gradients.
*   As sodium, chloride, and short-chain fatty acids are actively transported out of the colonic lumen into the intercellular spaces, the local osmolarity of the interstitial fluid increases.
*   Water follows these absorbed solutes primarily through paracellular pathways (between cells) and transcellular pathways (through [[aquaporins]]) to maintain osmotic equilibrium.

*Mnemonic to remember net colonic transport:*
**"Na-W IN, K-Bic OUT"** 
(**Na**+ and **W**ater move **IN**to the blood; **K**+ and **Bic**arbonate move **OUT** into the feces).

### Applied Physiology and Dysfunctions

#### Hormonal Regulation by Aldosterone
*   In states of volume depletion or following a low-salt diet, the body must conserve sodium and water.
*   Elevated levels of aldosterone significantly increase the expression and insertion of ENaC on the apical membrane of the distal colon.
*   This mineralocorticoid action maximizes the ability of the colon to reclaim sodium from the stool, thereby expanding [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]].

#### Diarrhea and Malabsorption
*   **Secretory Diarrhea:** Occurs when the active secretion of ions (such as chloride and bicarbonate) into the gut lumen is pathologically increased, or when water absorption is inhibited. For example, the cholera toxin dramatically increases intracellular cAMP, forcing massive secretion of Cl- and resulting in severe, watery [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **Osmotic Diarrhea:** Arises when unabsorbed, osmotically active solutes remain in the bowel lumen. These substances hold onto water, preventing its reabsorption by the colonocytes and thus increasing fecal fluid volume.
*   **Role of Oral Rehydration Solutions:** Despite severe colonic secretory losses in conditions like [[cholera]], nutrient-linked sodium absorptive pathways (like those mediated by glucose and amino acids in the small intestine) remain intact. This provides the physiological rationale for treating dehydration with oral mixtures of salt and glucose.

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

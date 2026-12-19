---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 233
---

# Splanchnic Circulation

### Functional Organization of the Splanchnic Circulation

The splanchnic circulation is a highly specialized, parallel and series vascular circuit that provides blood supply to the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], [[spleen]], [[pancreas]], and liver. 
* It receives approximately **25% to 30% of the resting [[cardiac output]]** (roughly 1.3 to 1.5 L/min), making it the largest regional circulation in the resting state.
* **Series Arrangement:** Blood flows through the primary capillary beds of the gut, spleen, and pancreas, collects into the portal vein, and then flows *in series* through a secondary capillary network in the liver (the hepatic sinusoids) before returning to the inferior vena cava via the hepatic veins.

> [!warning] Diagram Alert
> Flowchart demonstrating the series and parallel arrangement of the splanchnic circulation, showing the celiac, superior mesenteric, and inferior mesenteric arteries draining into the portal vein, which then enters the liver alongside the hepatic artery.

### The Hepatic Circulation: A Dual Blood Supply

The liver requires a unique dual blood supply to process absorbed nutrients effectively while maintaining its own high metabolic demands.

1. **Portal Vein (70-75% of Hepatic Blood Flow):** 
   * Delivers deoxygenated, nutrient-rich blood from the GI tract, spleen, and pancreas. 
   * Transports absorbed water-soluble macronutrients (amino acids, carbohydrates) and toxins directly to the liver for metabolic processing, storage, and detoxification.
2. **Hepatic Artery (25-30% of Hepatic Blood Flow):** 
   * Delivers highly oxygenated blood from the systemic arterial tree. 
   * Primarily supports the oxygen demands of the liver's parenchymal cells ([[Bilirubin Metabolism|hepatocytes]]) and the structural tissues of the biliary tree.

### Microcirculation of the Liver and Intestines

#### Hepatic Microcirculation
* **Hepatic Sinusoids:** Highly permeable, fenestrated capillaries lacking a continuous basement membrane. Their large gaps allow substantial plasma proteins (like [[albumin]]) to pass freely between the blood and liver cells.
* **Space of Disse:** The interstitial space situated between the sinusoidal endothelium and hepatocytes, facilitating the direct exchange of nutrients and proteins.
* **[[Kupffer Cells]]:** Resident tissue macrophages lining the sinusoids that aggressively phagocytize bacteria and particulate matter entering from the gut flora.

#### Intestinal Microcirculation and Countercurrent Blood Flow
* In the intestinal villi, the ascending arteriole and descending venule run closely parallel to each other.
* This proximity creates a **countercurrent exchange** system where up to 80% of oxygen diffuses directly from the arteriole into the venule without ever reaching the tip of the villus.
* *Clinical Consequence:* Under normal conditions, this is harmless. However, this shunting makes the tips of the villi highly susceptible to ischemic necrosis during states of severe hypotension or shock.

### Regulation of Splanchnic Blood Flow

#### 1. Local and Metabolic Control (Functional Hyperemia)
During digestion, splanchnic blood flow increases significantly (by up to 150%) to support increased motility, secretion, and absorption.
* **Tissue Hypoxia:** Increased metabolic and secretory activity lowers local $PO_2$, triggering the release of potent vasodilators like [[adenosine]].
* **Hyperosmolarity:** Absorption of nutrients creates a hyperosmolar environment in the local interstitium, which induces local vasodilation.
* **Vasodilator Metabolites:** Local accumulation of $CO_2$ and a decrease in pH also act directly on vascular smooth muscle to cause dilation.

#### 2. Hormonal and Paracrine Control
Various gastrointestinal hormones released during the digestive phase act as vasodilators to increase regional blood flow:
* **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK)**
* **[[Vasoactive Intestinal Peptide]] (VIP)**
* **[[Gastrin]]** and **[[Secretin]]**
* **Kallidin** and **[[Bradykinin]]** (released by glandular secretion).

*Mnemonic for GI Vasodilators:*
**"Very Good Secretions Create Blood flow"**
* **V**IP
* **G**astrin
* **S**ecretin
* **C**CK
* **B**radykinin

#### 3. Neural Control
* **Sympathetic Nervous System (SNS):** Provides intense vasoconstriction via alpha-1 adrenergic receptors located on splanchnic arterioles and venules.
  * *Blood Reservoir Function:* The splanchnic venous system acts as a major blood reservoir. During emergencies (e.g., severe hemorrhage, massive exercise), sympathetic stimulation causes profound venoconstriction, displacing up to 200-300 mL of blood into the central circulation to maintain [[venous return]] and cardiac output.
  * **Autoregulatory Escape:** If sympathetic vasoconstriction is maintained for more than a few minutes, local metabolic vasodilators accumulate and eventually override the sympathetic tone. This causes the vessels to dilate, allowing blood flow to return to near-normal levels and preventing ischemic tissue death.
* **Parasympathetic Nervous System (PNS):** Vagal stimulation has no direct major effect on splanchnic blood vessels. However, it indirectly increases blood flow by stimulating glandular secretion and gut motility, thereby raising metabolic demand and invoking local functional hyperemia.

### Pathophysiology and Clinical Applications

| Clinical Condition | Pathophysiological Mechanism | Consequences |
| :--- | :--- | :--- |
| **[[Hypovolemic Shock]]** | Massive sympathetic outflow causes prolonged splanchnic vasoconstriction to preserve blood flow to the brain and heart. | Hypoxia at the villus tips leads to ischemic necrosis, mucosal barrier breakdown, and release of endotoxins/bacteria into the bloodstream, precipitating [[septic shock]]. |
| **[[Portal Hypertension]]** | Increased resistance to blood flow through the liver (e.g., due to fibrosis in [[Primary Biliary Cirrhosis\|liver cirrhosis]]). | Causes blood to back up into the portal system, leading to [[esophageal varices]], splenomegaly, and transudation of fluid. |
| **[[Ascites]]** | Elevated capillary hydrostatic pressure in splanchnic beds forces fluid out of the highly permeable sinusoids and intestinal capillaries. | Accumulation of vast amounts of protein-rich fluid in the abdominal cavity, compromising diaphragmatic excursion and blood volume. |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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

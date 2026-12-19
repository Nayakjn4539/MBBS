---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 859
Date: 2026-10-13
Time: 17:18
video link:
---
# Antidiuretic Hormone (ADH) / Vasopressin
Antidiuretic Hormone (ADH), also known as arginine vasopressin (AVP), is a vital peptide hormone primarily responsible for regulating the body's water retention and osmolarity.

#### Source and Synthesis
*   **Site of Synthesis:** Synthesized primarily in the [[magnocellular neurons]] of the Adrenal Gland. 
    *   Approximately **5/6th** of ADH is formed in the supraoptic nucleus (SON).
    *   Approximately **1/6th** is formed in the paraventricular nucleus (PVN).
*   **Precursor Molecule:** Synthesized as a larger precursor protein called **preprovasophysin**. 
    *   This precursor is cleaved in the [[endoplasmic reticulum]] and [[Golgi apparatus]] into three components: ADH (the active nonapeptide), neurophysin II (a carrier protein), and copeptin (a glycopeptide of unknown physiological function).
*   **Transport and Storage:** The packaged secretory granules travel via fast axoplasmic transport down the hypothalamohypophyseal tract to the posterior pituitary (pars nervosa). The distended axonal terminals where these granules are stored are known as **[[Herring bodies]]**.
*   **Secretion:** Released into the systemic circulation via calcium-dependent exocytosis when an action potential reaches the nerve terminals in the posterior pituitary.

> [!warning] Diagram Alert
> schematic representation of ADH synthesis in the hypothalamus and transport to the posterior pituitary via the hypothalamohypophyseal tract

#### Regulation of Secretion
The release of ADH is meticulously controlled by osmotic and hemodynamic stimuli.
1.  **Increased Plasma Osmolality (Primary Stimulus):** 
    *   The most potent stimulus for ADH release.
    *   Detected by specialized [[osmoreceptors]] located in the organum vasculosum of the lamina terminalis (OVLT) and other circumventricular organs that lack a blood-brain barrier.
    *   Cell shrinkage due to hyperosmolarity triggers an action potential leading to immediate ADH release.
2.  **Decreased Blood Volume and [[Blood Pressure]] (Secondary Stimuli):**
    *   Detected by baroreceptors in the aortic arch and carotid sinus (high-pressure receptors) and cardiopulmonary receptors in the cardiac atria (low-pressure receptors).
    *   Afferent signals travel via the vagus nerve and [[glossopharyngeal nerve]] to the nucleus tractus solitarius (NTS), projecting to the hypothalamus to trigger ADH secretion.
    *   *Note:* Osmolality is a far more sensitive stimulus than hypotension or hypovolemia for ADH secretion.

#### Receptors and Mechanism of Action
ADH exerts its effects through highly specific G-protein coupled receptors. 

| Receptor Type | Location | Second Messenger System | Primary Physiologic Actions |
| :--- | :--- | :--- | :--- |
| **V1A receptors** | Vascular smooth muscle, liver, brain | IP3/DAG pathway (increases intracellular Ca2+) | Causes intense vasoconstriction to elevate blood pressure. |
| **V2 receptors** | Basolateral membrane of [[principal cells]] in the late distal tubule and [[collecting duct]] | [[Adenylyl Cyclase-cAMP System\|Adenylyl cyclase]]-cAMP pathway | Induces insertion of aquaporin-2 water channels into the apical membrane, increasing water reabsorption. |

*Mnemonic to remember receptors:* 
**V1** for **V**essels (Constriction).
**V2** for the **2** Kidneys (Water retention).

> [!warning] Diagram Alert
> mechanism of action of ADH on V2 receptors showing cAMP activation and insertion of aquaporin-2 channels in the principal cells of the collecting duct

#### Physiological Functions
1.  **Osmoregulation / Antidiuresis:** The primary role of ADH is to conserve body water and concentrate urine. By inserting aquaporin-2 channels into the apical membrane of principal cells, it increases the water permeability of the collecting duct, allowing water to be reabsorbed passively down the hyperosmolar medullary gradient.
2.  **Vasoconstriction:** In high concentrations (such as during severe hemorrhage or hypovolemic shock), ADH acts on V1A receptors to constrict arterioles, raising total peripheral resistance and blood pressure.
3.  **Neurotransmission and Memory:** Acts as a [[Neurotransmitter Exocytosis|neurotransmitter]] in memory areas of the brain, facilitating memory retention.
4.  **Reproductive Function:** Induces contraction of the smooth muscles of the spermatic cord, thereby facilitating the ejaculation of sperm.

#### Applied Physiology & Clinical Disorders
**1. [[Diabetes Insipidus]] (DI)**
Characterized by the passage of large volumes of dilute urine (polyuria) and excessive thirst (polydipsia) due to a defect in ADH signaling.
*   **Central Diabetes Insipidus (Neurohypophyseal DI):** Caused by inadequate synthesis or secretion of ADH. Etiologies include head trauma, tumors (e.g., craniopharyngioma), meningitis, or genetic defects affecting the AVP gene. 
    *   *Treatment:* Administration of exogenous [[desmopressin]] (DDAVP), a synthetic V2 receptor agonist.
*   **[[Nephrogenic Diabetes Insipidus]]:** ADH levels are normal or elevated, but the kidneys fail to respond due to mutations in the V2 receptors or aquaporin-2 channels, or acquired resistance (e.g., lithium toxicity).

**2. Syndrome of Inappropriate Antidiuretic Hormone (SIADH)**
A condition where ADH levels are abnormally high relative to the patient's serum osmolality, leading to excessive water retention.
*   **Pathophysiology:** The excessive water reabsorption leads to ECF volume expansion and dilutional hyponatremia.
*   **Causes:** Ectopic production from tumors (classic [[paraneoplastic syndrome]] in small cell lung carcinoma), cerebral diseases ("cerebral salt wasting"), or pulmonary diseases.
*   **Management:** Fluid restriction, hypertonic saline for severe hyponatremia, and ADH receptor antagonists (vaptans).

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

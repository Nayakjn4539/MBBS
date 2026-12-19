---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 909
---
# Adrenergic Receptors

### Classification and Catecholamine Affinity

Adrenergic receptors are cell membrane [[G-protein coupled receptors]] that mediate the physiological responses of the [[Autonomic Nervous System|sympathetic nervous system]] and the [[Adrenal Medulla]]. They are stimulated by the [[catecholamines]] known as [[epinephrine]] (adrenaline) and [[norepinephrine]] (noradrenaline). 

The receptors are broadly classified into **Alpha ($\alpha$)** and **Beta ($\beta$)** types, which are further divided into multiple subtypes. The relative potency and binding affinity of catecholamines vary across these receptor subtypes:

*   **Alpha-1 ($\alpha_1$) receptor**: Norepinephrine > Epinephrine
*   **Alpha-2 ($\alpha_2$) receptor**: Epinephrine > Norepinephrine
*   **Beta-1 ($\beta_1$) receptor**: Epinephrine = Norepinephrine
*   **Beta-2 ($\beta_2$) receptor**: Epinephrine >> Norepinephrine

---

### Mechanism of Action (Second Messengers)

Adrenergic receptors exert their cellular effects through specific intracellular second messenger systems mediated by [[G Proteins|G-proteins]] ($G_q$, $G_i$, and $G_s$).

*   **$\alpha_1$ Receptors**: Coupled to **$G_q$ proteins**. Activation leads to the stimulation of phospholipase C, resulting in an increase in intracellular inositol triphosphate ($IP_3$) and diacylglycerol (DAG). This pathway significantly increases intracellular $Ca^{2+}$ concentration, leading to smooth muscle contraction.
*   **$\alpha_2$ Receptors**: Coupled to **$G_i$ proteins**. Activation leads to the inhibition of adenylyl cyclase, which decreases the intracellular concentration of cyclic adenosine monophosphate (cAMP).
*   **$\beta_1$, $\beta_2$, and $\beta_3$ Receptors**: All beta receptors are coupled to **$G_s$ proteins**. Activation stimulates adenylyl cyclase, causing a dramatic increase in intracellular cAMP, which subsequently activates protein kinase A (PKA) to produce target tissue effects.

> [!warning] Diagram Alert
> flowchart showing the G-protein coupled intracellular signaling pathways for alpha and beta adrenergic receptors

---

### Tissue Distribution and Physiological Actions

The functional response of a target organ to sympathetic stimulation largely depends on the predominant type of adrenergic receptor expressed on its cell surface.

| Receptor Type | Primary Tissue Distribution | Physiological Action |
| :--- | :--- | :--- |
| **$\alpha_1$** | Vascular smooth muscle | **Vasoconstriction** (increases [[blood pressure]]) |
| | [[Iris]] radial muscle | Contraction leading to pupillary dilation (**Mydriasis**) |
| | Intestinal sphincters and Urinary bladder sphincter | Contraction (promotes retention/prevents voiding) |
| | Pilomotor muscle | Contraction (causes piloerection or "goosebumps") |
| **$\alpha_2$** | Presynaptic nerve terminals | Inhibition of neurotransmitter release (negative feedback) |
| | Pancreatic islets ($\beta$ cells) | Inhibition of insulin secretion |
| | [[Right-Sided Heart Failure#Gastrointestinal Tract\|Gastrointestinal tract]] | Inhibition of gastrointestinal secretion |
| **$\beta_1$** | [[Heart]] (SA node, AV node, myocardium) | **Cardioacceleration** (increased heart rate) and increased myocardial contractility (increased [[cardiac output]]) |
| | [[Juxtaglomerular apparatus]] (JGA) of [[kidney]] | Stimulation of renin secretion |
| | Adipose tissue | Promotion of [[lipolysis]] |
| **$\beta_2$** | Vascular smooth muscle (in skeletal muscle and liver) | **Vasodilation** (increases blood flow during exercise) |
| | Bronchioles | **Bronchodilation** (relaxes airway smooth muscle) |
| | [[Uterus]] | Uterine relaxation |
| | Intestinal smooth muscle | Relaxation of the gut wall |
| | Liver and [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]] | Stimulation of [[glycogenolysis]] and calorigenesis |
| **$\beta_3$** | Adipose tissue | Increased [[thermogenesis]] and lipolysis |

> **Mnemonic for Remembering Beta Receptors:** 
> *You have **1 heart** ($\beta_1$ causes cardioacceleration) and **2 lungs** ($\beta_2$ causes bronchodilation).*

---

### Applied Aspects and Clinical Significance

#### Sympathoadrenal Response (Fight or Flight)
During biological, emotional, or physical stress, the hypothalamic-pituitary-adrenal axis and the sympathetic nervous system are activated. The Adrenal Medulla secretes massive amounts of epinephrine (80%) and norepinephrine (20%) directly into the bloodstream. 
*   **Cardiovascular Response**: Blood is shunted away from the gastrointestinal tract ($\alpha_1$ mediated vasoconstriction) and directed toward actively working skeletal muscle ($\beta_2$ mediated vasodilation). 
*   **Metabolic Response**: Triggers [[Diabetes Mellitus|hyperglycemia]] via hepatic glycogenolysis and [[gluconeogenesis]] ($\beta_2$), inhibits insulin secretion ($\alpha_2$), and mobilizes free fatty acids via lipolysis ($\beta_1$, $\beta_3$).

#### Pheochromocytoma
A rare, catecholamine-secreting tumor of the chromaffin cells of the Adrenal Medulla.
*   **Pathophysiology**: Massive, often episodic release of epinephrine and norepinephrine into the circulation overrides normal autonomic regulation.
*   **Clinical Features**: Characterized by episodic [[Systemic hypertension|hypertension]], [[tachycardia]], palpitations, severe headaches, extreme sweating, and glucose intolerance.
*   **Diagnosis & Treatment**: Diagnosed via elevated 24-hour urinary excretion of vanillylmandelic acid (VMA), metanephrines, and catecholamines. Treated primarily by surgical tumor removal.

#### Pharmacological Blockade
*   **$\beta$-blockers** (e.g., Propranolol): Used to treat hypertension, [[cardiac arrhythmias]], and[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]] by blocking $\beta_1$ mediated cardioacceleration.
*   **$\alpha$-blockers** (e.g., Prazosin): Used to manage hypertension by blocking $\alpha_1$ mediated vasoconstriction, leading to decreased peripheral resistance.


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

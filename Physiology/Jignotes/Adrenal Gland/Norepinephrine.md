---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 906
---

# Norepinephrine 

### Overview
Norepinephrine (also known as noradrenaline) is a vital catecholamine that functions as both a Functional Organization Of The Human Body And Control Of Internal Environment and a [[Neurotransmitter Exocytosis\|neurotransmitter]]. In the context of the adrenal gland, it is secreted by the chromaffin cells of the [[adrenal medulla]] (derived from neuroectoderm). 

While the adrenal medulla secretes mostly [[epinephrine]] (80%), approximately 20% of its catecholamine output is norepinephrine. It is released directly into the bloodstream to act on distant target cells, mediating the body's acute stress responses alongside the [[Autonomic Nervous System|sympathetic nervous system]].

### Biosynthesis
Norepinephrine is synthesized in the cytoplasm and specialized secretory vesicles of the chromaffin cells. The synthesis involves a sequence of enzymatic reactions starting from the amino acid [[tyrosine]]:

1. **Tyrosine** is converted to **Dihydroxyphenylalanine (DOPA)** by *Tyrosine hydroxylase* (This is the rate-limiting step).
2. **DOPA** is decarboxylated to **[[Dopamine Precursor - Levodopa|Dopamine]]** by *Dopa decarboxylase*.
3. Dopamine is transported into the secretory vesicles (dense-core granules) via the vesicular monoamine transporter (VMAT).
4. Inside the vesicle, **Dopamine** is hydroxylated to **Norepinephrine** by *Dopamine-$\beta$-hydroxylase*.

*(Note: In the epinephrine-secreting cells of the medulla, norepinephrine leaks back into the cytoplasm to be converted into epinephrine by *[[Phenylethanolamine-N-methyltransferase]]* (PNMT). Norepinephrine-secreting cells lack sufficient amounts of PNMT).*

> [!warning] Diagram Alert
> Flowchart showing the biosynthetic pathway of catecholamines from Tyrosine to Dopamine, Norepinephrine, and finally Epinephrine within the adrenal medullary cell.

### Storage and Release
*   **Storage:** Norepinephrine is stored in smaller, very dense secretory granules within the adrenal medulla. It is co-packaged with [[Adenosine Triphosphate|ATP]], chromogranin A, and opioid peptides (such as enkephalins).
*   **Stimulus for Release:** Secretion is triggered by the sympathetic nervous system in response to various stress-like states, including trauma, [[Hypoglycemia in neonate|hypoglycemia]], hypovolemia, extreme cold, and severe anxiety. 
*   **Mechanism of Release:** Preganglionic sympathetic fibers release [[acetylcholine]], which binds to [[nicotinic receptors]] on the chromaffin cells. This increases membrane permeability to sodium, causing depolarization. The resulting calcium influx induces [[exocytosis]] of the secretory granules, releasing norepinephrine into the circulation.

### Receptors and Mechanism of Action
Norepinephrine exerts its effects by binding to [[adrenergic receptors]] on the cell membranes of target tissues. It has a high affinity for **$\alpha$-receptors** and **$\beta_1$-receptors**, but unlike epinephrine, it has very little or no affinity for **$\beta_2$-receptors**.

| Receptor Type | Location Examples | Intracellular Mechanism |
| :--- | :--- | :--- |
| **$\alpha_1$** | Vascular smooth muscle, pupillary dilator muscle | $\uparrow$ $IP_3$ and $DAG$ pathway $\rightarrow$ $\uparrow$ intracellular $Ca^{2+}$ |
| **$\alpha_2$** | Presynaptic nerve terminals, pancreatic beta cells | $\downarrow$ [[Adenylyl Cyclase-cAMP System\|cAMP]] |
| **$\beta_1$** | Myocardium, [[Juxtaglomerular apparatus]] | $\uparrow$ cAMP |

### Physiological Actions
The primary role of norepinephrine is to prepare the body for the "fight or flight response". Because it lacks significant $\beta_2$-vasodilatory action, its hallmark cardiovascular effect is profound, widespread vasoconstriction. 

*   **Cardiovascular System:**
    *   **Blood Vessels:** Causes intense vasoconstriction via $\alpha_1$ receptors, dramatically increasing total peripheral resistance.
    *   **Blood Pressure:** Increases both systolic blood pressure and diastolic blood pressure, leading to a prominent rise in mean arterial pressure.
    *   **Heart:** Stimulates $\beta_1$ receptors to increase heart rate and myocardial contractility. *(Note: In an intact organism, the massive spike in blood pressure caused by peripheral vasoconstriction often triggers a strong [[baroreceptor reflex]], which can overcome the direct $\beta_1$ effect and result in a reflex [[bradycardia]]).*
*   **Gastrointestinal Tract:** Causes relaxation of intestinal smooth muscle and contraction of intestinal sphincters ($\alpha_1$), leading to a decrease in motility and potential [[constipation]].
*   **Eye:** Contracts the radial muscle of the iris, causing mydriasis (pupillary dilation).
*   **Skin:** Promotes piloerection (contraction of arrector pili muscles) and stimulates "adrenergic" sweating.
*   **Metabolic Effects:** Although less potent than epinephrine in this regard, it promotes mild [[glycogenolysis]] in the liver and [[lipolysis]] in adipose tissue.

### Metabolism and Excretion
Norepinephrine is removed from circulation and degraded primarily in the liver and kidneys by two key enzymes:
1.  **Monoamine oxidase (MAO)**
2.  **Catechol-O-methyltransferase (COMT)**

*   **Metabolic Pathway:** Norepinephrine is converted by COMT into normetanephrine, which is subsequently converted by MAO into **Vanillylmandelic acid (VMA)**. 
*   **Excretion:** Both normetanephrines and Vanillylmandelic acid are excreted in the urine. Measuring the 24-hour urinary excretion of VMA and normetanephrines is a critical clinical test for assessing hypersecretion of [[catecholamines]].

### Applied Physiology: Pheochromocytoma
A [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]] is a rare, usually benign tumor arising from the chromaffin cells of the adrenal medulla that secretes excessive amounts of catecholamines (frequently norepinephrine). 

*   **Clinical Features:** Patients present with sustained or episodic [[Systemic hypertension|hypertension]] (often with a postural drop), glucose intolerance, and severe weight loss.
*   **Diagnosis:** Confirmed by elevated levels of 24-hour urinary VMA, metanephrines, and free catecholamines.
*   **Treatment:** Surgical removal of the tumor, prepared beforehand with proper alpha-adrenergic blockade to prevent intraoperative hypertensive crises.

**Mnemonic for the Clinical Features of Pheochromocytoma:**
Remember the **5 P's**:
*   **P**ressure (Severe, episodic hypertension)
*   **P**alpitations ([[tachycardia]])
*   **P**erspiration (profuse sweating)
*   **P**allor (due to intense vasoconstriction)
*   **P**ounding headache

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

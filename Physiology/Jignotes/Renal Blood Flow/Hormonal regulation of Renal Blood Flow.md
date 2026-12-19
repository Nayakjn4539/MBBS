---
status: pending
tags: []
subject: Physiology
topic: Renal Blood Flow
up: 329
Date: 2026-11-10
Time: 21:14
video link:
---
# Hormonal Regulation of Renal Blood Flow
The regulation of Renal Blood Flow (RBF) is highly dependent on a balance between circulating and locally produced vasoactive hormones. These chemicals modulate the tone of the afferent arterioles and efferent arterioles, thereby dictating the volume of blood passing through the kidneys and directly influencing the Glomerular Filtration Rate (GFR). 

#### Vasoconstrictors (Decrease Renal Blood Flow)
Vasoconstrictors predominantly contract the smooth muscle of the renal vasculature, increasing renal vascular resistance and decreasing renal perfusion. 

*   **[[Catecholamines]] ([[Epinephrine]] and [[Norepinephrine]]):** Released from the [[adrenal medulla]] or sympathetic nerve terminals, these hormones bind to alpha-1 adrenergic receptors to cause intense renal vasoconstriction. In conditions like hemorrhagic shock or severe stress, they divert blood from the kidneys to more vital organs, which can eventually lead to renal shutdown and azotemia if prolonged.
*   **[[Angiotensin|Angiotensin II]]:** A potent vasoconstrictor produced systematically and locally in the kidney. It constricts both afferent and efferent arterioles, though its effect is more pronounced on the efferent arterioles. This action helps maintain GFR during states of hypovolemia or [[Postural Hypotension\|hypotension]], despite the overall reduction in RBF. 
*   **Endothelin:** A powerful local peptide released from damaged [[Mechanisms maintining Fluidity of Blood|endothelial cells]] in the kidneys. It decreases both RBF and GFR profoundly.
*   **[[Antidiuretic Hormone|Vasopressin]] (Antidiuretic Hormone):** While its primary role is water reabsorption in the [[collecting duct]], high levels of vasopressin produce splanchnic and renal vasoconstriction.
*   **[[Adenosine]]:** Distinctly, while it acts as a potent vasodilator in coronary and cerebral circulations, adenosine acts as a vasoconstrictor in the renal vascular bed (via A1 receptors) #pgphysio . It is a key mediator in the [[tubuloglomerular feedback]] mechanism. 
*   **Thromboxane A2:** A locally produced prostaglandin derivative that induces renal vasoconstriction.

#### Vasodilators (Increase Renal Blood Flow)
Vasodilators protect the kidney from ischemic damage by counteracting the intense effects of vasoconstrictors, reducing resistance, and improving blood flow.

*   **[[Dopamine Precursor - Levodopa|Dopamine]]:** Synthesized in the kidney and at high therapeutic doses, it causes renal vasodilation and natriuresis. Because of its unique capacity to increase systemic [[blood pressure]] while simultaneously maintaining renal perfusion, (Dopamine was the drug of choice in managing [[cardiogenic shock]] and traumatic shock before being replaced by norepinephrine).
*   **[[Prostaglandins]] (Prostaglandin E2, [[Prostacyclin]]/PGI2):** Produced locally by the renal endothelial cells and macula densa. They do not heavily influence basal RBF, but their production is stimulated by high levels of Angiotensin II and sympathetic activity to buffer and prevent severe renal ischemia. 
*   **[[Nitric Oxide]] (EDRF):** An endothelium-derived relaxing factor continuously released to maintain basal vasodilation in the kidneys. Its release is stimulated by shear stress, [[acetylcholine]], [[histamine]], and [[bradykinin]].
*   **Natriuretic Peptides ([[Atrial Natriuretic Peptide]] - ANP, Brain Natriuretic Peptide - BNP):** Secreted by the cardiac atria and cardiac ventricles in response to volume expansion. They cause vasodilation of the afferent arterioles and vasoconstriction of the efferent arterioles, resulting in an increase in both RBF and GFR.
*   **[[Kinins]] (Bradykinin):** Potent local vasodilators that increase RBF. The enzyme angiotensin-converting enzyme (ACE) normally degrades bradykinin; therefore, ACE inhibitors lead to increased bradykinin levels, promoting renal vasodilation. 

> [!warning] Diagram Alert
> Flowchart illustrating the opposing actions of vasoconstrictor and vasodilator hormones on the afferent and efferent arterioles of the kidney

### Summary Table of Hormonal Effects on RBF

| Hormone Category | Specific Hormones | Primary Vascular Target/Receptor | Net Effect on RBF |
| :--- | :--- | :--- | :--- |
| **Vasoconstrictors** | Norepinephrine, Epinephrine | Alpha-1 receptors | Decrease |
| | Angiotensin II | AT1 receptors (Efferent > Afferent) | Decrease |
| | Endothelin | Renal arterioles | Decrease |
| | Adenosine | A1 receptors | Decrease |
| | Vasopressin, Thromboxane A2 | Renal vasculature | Decrease |
| **Vasodilators** | Nitric Oxide (EDRF) | Smooth muscle (cGMP pathway) | Increase |
| | Prostaglandins (PGE2, PGI2) | Afferent arterioles | Increase |
| | Dopamine | Dopaminergic receptors | Increase |
| | Atrial Natriuretic Peptide (ANP) | Afferent arterioles | Increase |
| | Bradykinin, Histamine | Endothelial cells (NO release) | Increase |

> **Mnemonic to remember Renal Vasoactive Hormones:**
> *Vasoconstrictors:* **CAVE-T**
> **C**atecholamines, **A**ngiotensin II, **V**asopressin, **E**ndothelin, **T**hromboxane A2.
> *Vasodilators:* **PANDA**
> **P**rostaglandins, **A**NP/BNP, **N**itric Oxide, **D**opamine, **A**cetylcholine.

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

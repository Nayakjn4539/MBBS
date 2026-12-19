---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Raas Drugs
up: 566
---

# Normal Renin-Angiotensin System

### Overview of the Normal Renin-Angiotensin System

The Renin-Angiotensin System (RAS), also known as the [[Renin-Angiotensin-Aldosterone System]] (RAAS), is a complex neurohormonal pathway that plays a central role in the long-term regulation of arterial [[blood pressure]], total [[Blood Volume Measurement|blood volume]], and vascular tone. It operates synergistically with the [[Autonomic Nervous System\|sympathetic nervous system]].

> [!warning] Diagram Alert
> Flowchart illustrating the classical RAAS cascade: Liver produces Angiotensinogen -> Kidney releases Renin -> conversion to Angiotensin I -> Lungs release ACE -> conversion to Angiotensin II -> Adrenal gland releases Aldosterone

### Components and the Enzymatic Cascade

The classical RAAS pathway functions through a sequential enzymatic cascade:

1.  **Angiotensinogen**: A circulating plasma globulin primarily synthesized and released by the liver. It serves as the inactive precursor protein.
2.  **Renin**: A highly specific proteolytic enzyme secreted by the [[juxtaglomerular apparatus]] of the [[kidney]]. Renin cleaves a decapeptide, [[Angiotensin|Angiotensin I]], from angiotensinogen. Renin secretion is the rate-limiting step of the cascade.
3.  **Angiotensin I (Ang I)**: An inactive decapeptide.
4.  **Angiotensin-Converting Enzyme (ACE)**: A membrane-bound enzyme primarily located on the luminal surface of vascular endothelial cells, particularly abundant in the [[pulmonary circulation]]. ACE removes two amino acids from the C-terminus of Angiotensin I to form the highly active octapeptide, Angiotensin II. 
    *   *Note*: ACE also degrades [[bradykinin]], a potent vasodilator. Therefore, ACE inhibition not only blocks Angiotensin II formation but also increases bradykinin levels.
5.  **Angiotensin II (Ang II)**: The principal active effector of the RAS, responsible for widespread cardiovascular and renal effects.
6.  **[[Aldosterone]]**: A mineralocorticoid hormone secreted by the [[adrenal cortex]] in response to stimulation by Angiotensin II.

### Control of Renin Secretion

The release of renin from the juxtaglomerular apparatus is tightly regulated by several physiological stimuli and feedback mechanisms. 

**Stimulatory Factors:**
*   **Renal Baroreceptor Mechanism**: Reduced renal perfusion pressure (e.g., due to hypotension or blood loss) stimulates renin release.
*   **Macula Densa Mechanism**: Reduced delivery of sodium (Na+) or chloride (Cl-) to the macula densa (a specialized group of cells in the distal tubular fluid) triggers renin secretion.
*   **Sympathetic Nervous System**: Increased renal sympathetic nerve activity directly stimulates renin secretion via activation of beta-1 adrenergic receptors on juxtaglomerular cells.
*   **Local Mediators**: Prostaglandin I2 (PGI2) and prostaglandin E2 directly stimulate renin secretion.

**Inhibitory Factors (Negative Feedback):**
*   **Angiotensin II**: Causes direct feedback inhibition of renin release.
*   **[[Atrial Natriuretic Peptide]] (ANP)** and **Brain Natriuretic Peptide (BNP)**: Inhibit renin secretion.

> **Mnemonic: Triggers for Renin Release**
> Remember **"3 Lows and 1 High"**:
> *   **Low** Blood Pressure (Renal Baroreceptor)
> *   **Low** Sodium (Macula Densa)
> *   **Low** Blood Volume
> *   **High** Sympathetic tone (Î²1 receptors)

### Functions and Physiological Effects of Angiotensin II

Angiotensin II exerts profound effects on the cardiovascular system and kidneys to elevate blood pressure and restore blood volume. 

*   **Direct Vasoconstriction**: Angiotensin II is one of the most potent circulating vasoconstrictors. It constricts precapillary arterioles and (to a lesser extent) postcapillary venules by activating AT1 receptors on vascular smooth muscle cells. This significantly increases total peripheral resistance (TPR).
*   **Stimulation of Aldosterone Synthesis**: It acts on the zona glomerulosa of the adrenal cortex to stimulate the synthesis and release of aldosterone, which promotes Na+ and water retention in the [[collecting duct]] of the nephron, increasing blood volume.
*   **Sympathetic Facilitation**: Angiotensin II synergizes with the sympathetic nervous system by increasing the release of [[norepinephrine]] from sympathetic nerve terminals and decreasing its reuptake.
*   **Cardiovascular Remodeling**: Chronically, elevated Angiotensin II stimulates structural remodeling of the cardiovascular system. It promotes cellular hypertrophy (e.g., left ventricular hypertrophy), vascular smooth muscle proliferation, and increased synthesis/deposition of collagen by cardiac fibroblasts (fibrosis).
*   **Endothelial Dysfunction**: Activation of AT1 receptors in endothelial cells is associated with increased [[reactive oxygen species]] (ROS) production and a decrease in endothelial nitric oxide synthase (eNOS) activity, contributing to endothelial dysfunction.

### Angiotensin Receptors

The cellular effects of Angiotensin II are mediated primarily by two distinct [[G Proteins|G protein-coupled receptors]] (GPCRs): the AT1 receptor and the AT2 receptor.

| Feature | AT1 Receptor | AT2 Receptor |
| :--- | :--- | :--- |
| **G-Protein Coupling** | Gq/11-coupled | Gi-coupled (generally) |
| **Secondary Messengers** | â†‘ Phospholipase C (PLC) â†’ â†‘ IP3 and â†‘ Intracellular Ca2+ | Activation of nitric oxide (NO) / cGMP pathways |
| **Vascular Effect** | Potent vasoconstriction | Vasodilation (opposes AT1) |
| **Cellular Effect** | Promotes hypertrophy, proliferation, and fibrosis | Anti-hypertrophic, anti-fibrotic, antiproliferative |
| **Clinical Significance** | Target for Angiotensin Receptor Blockers (ARBs) (e.g., [[Losartan]]) | Considered to mediate protective and counter-regulatory effects |

### Alternative RAAS Pathways

While the classical pathway (ACE-Ang II-AT1) dominates, newer paradigms recognize counter-regulatory axes within the system:
*   **Angiotensin-Converting Enzyme 2 (ACE2)**: A homolog of ACE that cleaves Angiotensin II to form **Angiotensin (1-7)**. 
*   **Angiotensin (1-7)**: Acts through the Mas receptor (a GPCR) to produce vasodilation, anti-fibrotic, and anti-hypertrophic effects, essentially counterbalancing the classical actions of Angiotensin II.
*   **Alamandine**: Formed from Ang(1-7), it acts on the MRGPRD receptor to also mediate vasodilatory and anti-fibrotic effects.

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

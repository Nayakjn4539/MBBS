---
status: pending
tags: []
subject: Physiology
topic: Organization Of Nervous System
up: 1110
---

# Blood Brain Barrier

### Blood-Brain Barrier (BBB)

The Blood-Brain Barrier is a highly selective, semi-permeable boundary that separates the circulating blood from the brain and [[extracellular fluid]] in the [[central nervous system]] (CNS). It maintains a tightly controlled internal microenvironment essential for normal neuronal function and protects the brain from circulating toxins and pathogens. 

Historically, the barrier was first demonstrated by Paul Ehrlich in 1885 when he injected aniline dyes intravenously and observed that all body tissues stained except the brain and spinal cord.

#### Structural Components of the BBB
The Blood-Brain Barrier is not a single structure but rather a complex system formed by the neurovascular unit. The key components include:

*   **Capillary Endothelial Cells**: Unlike peripheral capillaries, brain capillaries are non-fenestrated. The [[Mechanisms maintining Fluidity of Blood|endothelial cells]] are tightly fused together by tight junctions (composed of proteins like occludins, claudins, and junctional adhesion molecule-1). These tight junctions severely restrict the paracellular movement of substances.
*   **Basement Membrane**: A continuous and thick extracellular matrix layer that surrounds the endothelial cells and provides structural support.
*   **Astrocyte Endfeet**: The processes of astrocytes (a type of glial cell) wrap almost entirely around the brain capillaries. These endfeet secrete paracrine factors that induce the endothelial cells to form and maintain the tight junctions.
*   **Pericytes**: Contractile cells embedded within the basement membrane that regulate capillary diameter, cerebral blood flow, and secrete angiopoetin (a growth factor that stimulates the expression of occludins).

> [!warning] Diagram Alert
> structural components of the blood brain barrier showing endothelial cells, tight junctions, thick basement membrane, pericytes, and astrocyte endfeet

#### Permeability of the Blood-Brain Barrier
The BBB restricts passage based on molecular size, charge, and lipid solubility. 

| Category | Transport Characteristics | Examples |
| :--- | :--- | :--- |
| **Freely Permeable** | Diffuse easily across the lipid bilayer due to high lipid solubility or small uncharged nature. | Water, Oxygen (O2), [[Carbon Dioxide Transport in Blood\|Carbon dioxide]] (CO2), Lipid-soluble substances, Anesthetics, Alcohol. |
| **Highly Restricted (Impermeable)** | Blocked due to large size, high electrical charge, or low lipid solubility. | Large proteins, Highly charged ions, Water-soluble substances, [[Streptococcus pyogenes#Toxins\|Toxins]], Substances bound to plasma proteins. |
| **Carrier-Mediated Transport** | Require specific membrane transport proteins to cross the barrier to meet the brain's metabolic demands. | [[Glucose]] (via GLUT1 transporter), [[Amino acids]], Choline, Nucleic acid precursors. |

*Note: The BBB also contains the P-glycoprotein multidrug transporter, an active efflux pump located on the apical membrane of endothelial cells that promptly transports various toxic drugs, peptides, and chemotherapeutic agents back into the blood.*

#### Circumventricular Organs (Areas Lacking a BBB)
Certain specialized regions of the brain lie *outside* the Blood-Brain Barrier. These fenestrated and highly permeable capillary regions allow the brain to monitor the chemical composition of the blood and secrete hormones directly into the systemic circulation. 

*   **Area Postrema**: Located in the medulla, it functions as a chemoreceptor trigger zone that initiates the vomiting reflex in response to circulating toxins.
*   **Organum Vasculosum of the Lamina Terminalis (OVLT)**: Contains [[osmoreceptors]] that monitor blood osmolarity to regulate [[Antidiuretic Hormone|vasopressin]] secretion and thirst; also responds to Interleukin-1 to mediate fever.
*   **Subfornical Organ (SFO)**: Contains receptors for circulating [[Angiotensin|Angiotensin II]] to regulate water intake and blood pressure.
*   **Posterior Pituitary (Neurohypophysis)**: Serves as a neurohemal organ to release [[oxytocin]] and vasopressin into the blood.
*   **[[Pineal Gland]]**: Secretes the hormone [[melatonin]] into the systemic circulation to regulate circadian rhythms.

**Mnemonic to remember the major Circumventricular Organs:**
**"PAST"**
*   **P**osterior pituitary / **P**ineal Gland
*   **A**rea Postrema
*   **S**ubfornical Organ
*   **T**erminalis (Organum Vasculosum of the Lamina Terminalis)

> [!warning] Diagram Alert
> sagittal section of the human brain showing the locations of the circumventricular organs outside the blood brain barrier

#### Clinical and Applied Physiology

*   **Targeted Drug Delivery**: Because neurotransmitters like [[Dopamine Precursor - Levodopa|dopamine]] and [[serotonin]] cannot cross the BBB, treating conditions like [[Parkinson's disease]] requires administering their lipid-soluble precursors. L-dopa, the precursor to dopamine, easily penetrates the BBB and is then converted to active dopamine inside the brain.
*   **Management of [[Cerebral Edema]]**: Intracranial pressure can rise dangerously due to fluid accumulation. [[Mannitol]], an osmotically active sugar (MW 182), cannot cross the BBB. When administered intravenously, it creates an osmotic gradient that draws excess [[Chemical acid-base buffer systems|interstitial fluid]] out of the brain tissue and into the blood, relieving pressure.
*   **Breakdown by Brain Tumors**: Growing tumors stimulate [[angiogenesis]], forming new capillaries that lack astrocyte contact and tight junctions. This breakdown of the BBB at the tumor site allows systemically injected radioactive or contrast dyes to leak selectively into the tumor, isolating it on imaging scans.
*   **Breakdown by Infection/Inflammation**: [[Acute Bacterial Meningitis|Meningitis]], trauma, or ischemia can disrupt the structural integrity of the BBB. As a compensatory defense mechanism, this breakdown allows therapeutic agents, such as antibiotics (which normally would not cross the barrier), to penetrate the brain tissue and treat the infection.
*   **Hypertensive Disruption**: Sudden, severe increases in arterial blood pressure can acutely disrupt the BBB, leading to increased permeability and potential cerebral edema.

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

---
status: pending
tags: []
subject: Pharmacology
topic: Platelet Activating Factors
up: 155
---

# Platelet Activating Factor

### Platelet Activating Factor (PAF)

**Platelet Activating Factor (PAF)** is a highly potent lipid mediator and a major phospholipid derived autacoid. It is synthesized and released by activated inflammatory cells, [[Mechanisms maintining Fluidity of Blood|endothelial cells]], and [[platelets]] upon appropriate stimulation, playing a central role in both acute and chronic inflammatory phenomena and [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]].

#### Chemical Nature and Biosynthesis
*   **Chemical Nature:** PAF is an endogenous phospholipid molecule that functions as an intracellular and intercellular messenger. 
*   **Biosynthesis Pathway:** 
    1.  The synthesis begins with membrane-bound [[phospholipids]].
    2.  The enzyme phospholipase A2 acts on the phospholipid to cleave it, generating lyso-glyceryl-phosphorylcholine.
    3.  This intermediate is then acetylated to form the active platelet activating factor.
*   **Pharmacological Modulation:** The synthesis of PAF can be indirectly suppressed by [[glucocorticoids]], which inhibit the induction of phospholipase A2 activity (via induction of annexin 1), thereby limiting the release of the precursor molecules.

> [!warning] Diagram Alert
> flowchart showing the biosynthesis of platelet activating factor from membrane phospholipids via phospholipase a2

#### Chemical Structure
The structural backbone of **Platelet Activating Factor** is uniquely characterized by the following chemical properties:
*   **C2 Position:** It contains an essential **acetyl group** at the C2 position of the glycerol backbone, which is critical for its biological activity.
*   **Ether Linkage:** The R group, composed of a **6- or 8-carbon saturated fatty acid**, is attached to the carbon backbone via an **ether linkage** rather than a typical ester bond.

#### Major Pharmacological Actions
PAF acts on specific PAF receptors to induce a wide array of physiological and pathological effects across multiple organ systems. 

| System / Target | Key Actions and Effects | Clinical Manifestations |
| :--- | :--- | :--- |
| **[[Blood Vessels]]** | Potent vasodilatation and increased vascular permeability. | Leads to localized [[edema]], wheal formation, and contributes to hypotensive shock. |
| **Smooth Muscle** | Acts as a strong spasmogen. | Causes intense bronchoconstriction (in the lungs) and intestinal smooth muscle contraction. |
| **White Blood Cells** | Serves as a powerful chemotaxin. | Recruits [[Functions of Blood\|leukocytes]] (such as [[Leukocyte Classification#Neutrophils\|neutrophils]] and [[macrophages]]) to sites of [[inflammation]]. |
| **Platelets** | Triggers platelet activation and [[Platelets\|platelet aggregation]]. | Activated platelets adhere to damaged [[Mechanisms maintining Fluidity of Blood\|endothelium]], releasing more PAF to recruit additional platelets into the platelet plug. |
| **Sensory Nerves** | Sensitizes nociceptors. | Results in local [[hyperalgesia]] (increased sensitivity to pain). |

#### Role in Disease
Because of its diverse actions, PAF is a primary mediator of inflammation implicated in:
*   **[[Bronchial Asthma]]:** Due to its potent bronchoconstriction and inflammatory effects.
*   **[[Allergic Rhinitis]] and [[Anaphylaxis]]:** Contributes to the severe vasodilatation and edema seen in allergic responses.
*   **Thrombotic Disorders:** Due to its role in initiating and amplifying platelet aggregation.

> **Mnemonic for PAF Actions:**
> Remember **VBC P**roblems to recall the major effects of PAF:
> *   **V** - **V**asodilatation (and increased permeability)
> *   **B** - **B**ronchoconstriction
> *   **C** - **C**hemotaxis (for leukocytes)
> *   **P** - **P**latelet aggregation and **P**ain (hyperalgesia)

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

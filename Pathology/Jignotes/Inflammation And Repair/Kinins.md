---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 48
---

# Kinins

### **Kinins in Inflammation**

The kinin system is a crucial plasma-derived cascade that generates vasoactive peptides known as kinins. These biochemical mediators play a highly significant role in the early vascular and neurologic events of [[acute inflammation]].

#### **Synthesis and the Kinin System Pathway**
The production of kinins is heavily intertwined with the coagulation cascade and is generated through the following sequence:
*   **Initiation**: The cascade is triggered by the activation of Hageman factor ([[Coagulation Cascade)|Factor XII]]) upon exposure to negatively charged surfaces (e.g., exposed [[Alveolar-Capillary Membrane\|collagen]] or basement membrane following vascular injury).
*   **Enzymatic Activation**: Activated Factor XII converts the inactive precursor prekallikrein into the active protease known as kallikrein.
*   **Peptide Cleavage**: Kallikrein subsequently acts on a specific plasma protein substrate called kininogen (specifically, high-molecular-weight kininogen) to cleave and release the primary active peptide, [[bradykinin]].

> [!warning] Diagram Alert
> Flowchart illustrating the activation of the Kinin system starting from Hageman factor activation leading to the production of Bradykinin

#### **Actions of Bradykinin**
Bradykinin is the principal effector molecule of this system. Its physiological effects are very similar to those of [[histamine]], but it possesses a distinct and powerful role in sensory nerve stimulation. 

*Mnemonic to remember the major actions of Bradykinin: **PVPS***
*   **P** - **P**ain
*   **V** - **V**asodilation
*   **P** - **P**ermeability (Increased)
*   **S** - **S**mooth muscle contraction

| Physiologic Action | Pathologic Effect in Inflammation |
| :--- | :--- |
| **Vascular Dilation** | Promotes local vasodilation of [[blood vessels]], contributing directly to the erythema (rubor) and heat (calor) of [[inflammation]]. |
| **Increased Permeability** | Induces endothelial cell contraction, leading to increased vascular permeability and the accumulation of [[edema]] (tumor). |
| **Smooth Muscle Contraction** | Triggers the contraction of non-vascular smooth muscle (e.g., causing bronchoconstriction in the respiratory tract). |
| **Sensory Nerve Stimulation** | Strongly stimulates local nerve endings, acting as a primary mediator of pain (dolor). |

#### **Regulation and Degradation**
*   The biological action of bradykinin is inherently short-lived. 
*   To prevent excessive inflammatory damage, it is rapidly degraded and inactivated by a specific [[Enzyme|enzyme]] called kininase, which is widely distributed in plasma and tissues.

#### **Clinical Significance**
*   **Pain Modulation**: Along with [[prostaglandins]], bradykinin is the chief biochemical mediator responsible for the pain experienced by patients at a site of tissue injury.
*   **Allergic Reactions**: Bradykinin has been heavily implicated as a powerful mediator in some severe forms of allergic reactions, including systemic [[anaphylaxis]].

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

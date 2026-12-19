---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 39
---

# Termination of Acute Inflammatory Response

### Mechanisms of Termination of Acute Inflammatory Response

The termination (or resolution) of [[acute inflammation]] is a highly orchestrated and active process. It is not merely the passive exhaustion of pro-inflammatory signals, but rather an active switch towards anti-inflammatory and reparative pathways. This ensures that the [[Termination of Acute Inflammatory Response|inflammatory response]] does not cause excessive damage to the normal host tissues and allows the restoration of normal Functional Organization Of The Human Body And Control Of Internal Environment. 

> [!warning] Diagram Alert
> Flowchart illustrating the sequence of events in the termination of acute inflammation, transitioning from the elimination of the offending agent to the active switch in lipid mediators, neutrophil apoptosis, and eventual tissue resolution

#### 1. Elimination of the Offending Agent
The primary prerequisite for the termination of [[inflammation]] is the successful eradication of the inciting stimulus (e.g., microbes, necrotic debris, or [[Trauma to external ear#Foreign Bodies|foreign bodies]]). 
*   Once the trigger is cleared by [[Phagocytosis|phagocytosis]], the continuous activation of [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]] ceases.
*   This halts the downstream production of new pro-inflammatory mediators.

#### 2. Short Half-Lives of Inflammatory Mediators
Most chemical mediators of acute inflammation are produced in rapid bursts, only while the stimulus persists. 
*   Once released, mediators such as [[histamine]], [[prostaglandins]], and [[leukotrienes]] have very short half-lives.
*   They are rapidly degraded by tissue [[Enzyme|enzymes]] (e.g., kininase rapidly inactivates [[bradykinin]]) or scavenged by [[antioxidants]], limiting the duration of their action.

#### 3. The Arachidonic Acid "Switch" (Lipid Class Switching)
During the progression of the inflammatory response, there is a critical shift in the metabolism of [[arachidonic acid]] within the [[cell membrane]].
*   Early on, the pathway favors the production of pro-inflammatory leukotrienes and prostaglandins.
*   As inflammation progresses, the enzymatic pathways switch to produce anti-inflammatory [[lipoxins]]. 
*   Lipoxins actively inhibit neutrophil chemotaxis and adhesion, essentially putting the brakes on further [[leukocyte recruitment]].

#### 4. Secretion of Anti-Inflammatory Cytokines
Activated macrophages and other [[Functions of Blood\|leukocytes]] transition their secretory profiles to release potent anti-inflammatory [[Cytokines|cytokines]].
*   **[[Interleukins|Interleukin-10]] (IL-10):** Downregulates the expression of Th1 cytokines, MHC class II molecules, and costimulatory molecules on macrophages, dampening the immune response.
*   **Transforming Growth Factor-beta (TGF-beta):** A powerful anti-inflammatory cytokine that promotes fibroblast proliferation and collagen synthesis, shifting the tissue environment from active inflammation toward healing and [[fibrosis]].

#### 5. Apoptosis of Neutrophils and Efferocytosis
Neutrophils are the first responders but possess a very short lifespan in extravascular tissues (typically dying within hours to a day).
*   **[[Apoptosis]]:** Once their job is done, neutrophils undergo programmed cell death (apoptosis). 
*   **Efferocytosis:** The apoptotic neutrophils express "eat me" signals (like flipped [[phosphatidylserine]]) on their outer cell membrane. Macrophages recognize these signals and rapidly engulf the dying neutrophils without triggering further inflammation.
*   The process of efferocytosis also triggers the macrophages to secrete more IL-10 and TGF-beta, further promoting resolution.

#### 6. Production of Acute Phase Reactants and Inhibitors
The body deploys systemic and local inhibitors to neutralize the destructive potential of inflammatory enzymes and toxins.
*   **Cellular protection factors:** Plasma proteins like **[[Alpha 1 antitrypsin|alpha-1 antitrypsin]]** and **alpha-2 antiplasmin** act as powerful antiproteases. They inhibit enzymes like neutrophil elastase, preventing excessive tissue breakdown.
*   **Antioxidants:** Proteins such as [[ceruloplasmin]] help clear excess oxygen free radicals generated during the oxidative burst, protecting normal tissues from collateral damage.

#### 7. Neural Reflexes
The [[Examination of the Newborn#Nervous System|nervous system]] also plays a regulatory role in terminating inflammation.
*   Activation of the efferent **vagus nerve** leads to cholinergic discharge that directly inhibits the production of Tumor Necrosis Factor (TNF) by macrophages.
*   This neuro-immune crosstalk provides a rapid, systemic mechanism for suppressing pro-inflammatory signals.

---

### Mnemonic for Termination of Acute Inflammation
To easily remember the key mechanisms driving the resolution of inflammation, remember the word **C-L-E-A-R**:
*   **C** – **Cytokines**: Switch to anti-inflammatory IL-10 & TGF-beta.
*   **L** – **Lipoxins**: Switch from leukotrienes to inhibitory lipoxins.
*   **E** – **Efferocytosis** & **Elimination**: Clearance of stimulus and phagocytosis of dead cells.
*   **A** – **Apoptosis**: Short lifespan and programmed death of neutrophils.
*   **R** – **Reactants & Reflexes**: Acute phase reactants (e.g., alpha-1 antitrypsin) and vagus nerve reflexes limit damage.

---

### Summary Table: Pro-Inflammatory vs. Anti-Inflammatory Shift

| Feature | Pro-Inflammatory Phase (Initiation) | Anti-Inflammatory Phase (Termination) |
| :--- | :--- | :--- |
| **Dominant Cells** | Neutrophils, M1 Macrophages | M2 Macrophages, Fibroblasts |
| **Lipid Mediators** | Prostaglandins, Leukotrienes | Lipoxins, Resolvins |
| **Key Cytokines** | TNF, [[Cytokines\|IL-1]], IL-6, [[Chemokines]] | IL-10, TGF-beta |
| **Vascular Response** | Vasodilation, Increased vascular permeability | Restoration of endothelial integrity |
| **Cellular Fate** | Leukocyte recruitment, Chemotaxis | Neutrophil apoptosis, Efferocytosis |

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

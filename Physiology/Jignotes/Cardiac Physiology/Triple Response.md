---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 218
---

# Triple Response

### Vascular Responses to Cutaneous Injury

When the skin is subjected to mechanical trauma (such as firm stroking with a blunt object), the localized cutaneous circulation undergoes a highly specific sequence of physiological changes. This sequence, first described by Sir Thomas Lewis, is classically referred to as the Triple Response of Lewis. 

#### The Triple Response of Lewis

The Triple response is a localized triphasic vascular response mediated by local chemical factors and specialized neural reflexes. 

> [!warning] Diagram Alert
> flowchart showing the sequential development of the red reaction, flare, and wheal following mechanical injury to the skin, including the role of the axon reflex and histamine release

| Phase | Onset Time | Primary Mechanism | Clinical Appearance |
| :--- | :--- | :--- | :--- |
| **Red Reaction** | ~10 seconds | Direct capillary vasodilation | A sharply demarcated red line along the track of the stroke |
| **Flare** | 1 - 2 minutes | [[Axon reflex]] causing arteriolar vasodilation | A diffuse, irregular erythematous halo spreading outward from the red line |
| **Wheal** | 2 - 3 minutes | Increased capillary permeability | A pale, raised swelling (local [[edema]]) directly over the original red line |

#### 1. Red Reaction (Red Line)
*   **Trigger:** Firm mechanical pressure applied to the skin.
*   **Mechanism:** The direct mechanical trauma stimulates local capillaries and venules to undergo immediate vasodilation.
*   **Physiological Basis:** This is an intrinsic, localized response of the local vascular smooth muscle and is *not* dependent on neural innervation. 

#### 2. Flare
*   **Trigger:** Continuation of the initial mechanical trauma and the subsequent release of chemical mediators.
*   **Mechanism:** Dilation of the adjacent, slightly deeper arterioles causes widespread redness surrounding the initial injury.
*   **Physiological Basis:** The flare is strictly dependent on an intact local nervous system and is driven by the **Axon Reflex**.

#### 3. Wheal
*   **Trigger:** Local release of inflammatory mediators from degranulating mast cells (primarily [[histamine]], [[bradykinin]], and [[prostaglandins]]).
*   **Mechanism:** These chemical mediators cause a massive increase in vascular permeability. Intravascular fluid and proteins leak out of the capillaries and into the interstitial space, creating localized edema.
*   **Physiological Basis:** The swelling physically compresses the underlying engorged capillaries, which is why the center of the wheal often appears pale despite the surrounding flare. 

---

### The Axon Reflex

The axon reflex is a unique neural mechanism responsible for the flare component of the triple response. It represents a local nerve reflex that does not require integration by the [[central nervous system]] or the spinal cord.

*   **Normal Pathway (Orthodromic conduction):** When local sensory nerve fibers (specifically [[nociceptors]] or C-fibers) are stimulated by trauma, an action potential travels centrally toward the spinal cord to register pain.
*   **Reflex Pathway (Antidromic conduction):** In an axon reflex, the action potential also travels *backward* down adjacent collateral branches of the same sensory nerve fiber. 
*   **Effector Action:** When this antidromic impulse reaches the collateral nerve terminals supplying nearby arterioles, it triggers the local release of potent vasodilatory neuropeptides, mainly **Substance P** and **Calcitonin gene-related peptide (CGRP)**. These peptides induce profound arteriolar vasodilation, producing the wide red flare.

---

### Associated Vascular Phenomena

In addition to the triple response, other clinically relevant vascular responses are observed in the cutaneous circulation:

*   **[[White Reaction]]**: If the skin is stroked *lightly* (instead of firmly), a pale line appears within 15 seconds. This is due to direct mechanical stimulation causing localized capillary vasoconstriction and displacing blood out of the superficial vessels.
*   **Reactive Hyperemia**: A profound increase in blood flow to a tissue that occurs immediately following a period of temporary ischemia (e.g., restoring blood flow after removing a tight tourniquet). This is mediated by the buildup of vasodilator metabolites (such as $CO_2$, $H^+$, [[adenosine]], and [[Lactic Acid Formation|lactic acid]]) during the ischemic period.

---

**Mnemonic for the Triple Response of Lewis:**
**"Real Fire Works"**
*   **R**eal = **R**ed Reaction (Capillary dilation)
*   **F**ire = **F**lare (Arteriolar dilation via Axon Reflex)
*   **W**orks = **W**heal (Edema via Histamine release)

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

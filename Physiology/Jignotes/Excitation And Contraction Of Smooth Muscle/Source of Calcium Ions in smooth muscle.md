---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 134
---

# Source of Calcium Ions in smooth muscle

### Sources of Calcium Ions in Smooth Muscle Contraction

In smooth muscle, the contractile process is activated by a rise in cytosolic calcium ions. Unlike skeletal muscle, which relies almost exclusively on intracellular calcium stores, smooth muscle derives its calcium from two distinct sources: the [[extracellular fluid]] (ECF) and the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SR).

#### 1. The Extracellular Fluid (ECF)
The ECF is the primary and most important source of calcium for most types of smooth muscle cells. 

*   **Concentration Gradient:** The concentration of calcium ions in the ECF is greater than $10^{-3}$ molar, compared to less than $10^{-7}$ molar inside the resting smooth muscle cell. 
*   **Mechanism of Entry:** When the smooth muscle cell membrane depolarizes or responds to chemical stimuli, calcium diffuses rapidly into the cell along this steep gradient. 
*   **Entry Channels:** 
    *   **Voltage-gated calcium channels:** Open in response to changes in the [[membrane potential]] (depolarization). Calcium influx through these channels is largely responsible for generating the [[action potential]] in smooth muscle.
    *   **Receptor-activated calcium channels (Ligand-gated):** Open in response to the binding of specific hormones, neurotransmitters, or drugs, often without requiring an action potential (a process known as pharmacomechanical coupling).
*   **Latent Period:** Because calcium must diffuse from the ECF to reach the contractile machinery, the latent period before contraction begins is approximately 200 to 300 milliseconds. This is roughly 50 times longer than the latent period in skeletal muscle.

#### 2. The Sarcoplasmic Reticulum (SR)
The SR is an intracellular membrane network that serves as a reservoir for calcium. It is present in smooth muscle but is much less developed than in skeletal muscle.

*   **Anatomical Integration ([[Caveolae]]):** The smooth muscle cell membrane contains small, rudimentary invaginations called caveolae (analogous to the T-tubule system of skeletal muscle). The SR tubules lie just beneath the cell membrane, closely abutting these caveolae.
*   **Mechanism of Release:** When an action potential is transmitted into the caveolae, it excites the abutting SR to release its stored calcium into the myoplasm. 
*   **Release Channels in the SR:**
    *   **Inositol 1,4,5-trisphosphate receptor (IP3R):** A calcium channel gated by the second messenger IP3. Hormones and neurotransmitters bind to [[G Proteins|G protein-coupled receptors]] on the sarcolemma, activating phospholipase C (PLC) to hydrolyze PIP2 into IP3. IP3 diffuses to the SR and opens the IP3-gated channels, releasing calcium.
    *   **Ryanodine receptor (RyR):** Activated by a localized rise in intracellular calcium entering through the sarcolemma. This triggers **calcium-induced calcium release**. Rapid, localized bursts of calcium released via RyRs are termed **calcium sparks**.
*   **Contraction Speed:** The more extensive the sarcoplasmic reticulum in a specific smooth muscle fiber, the more rapidly that muscle can contract.

> [!warning] Diagram Alert
> flowchart showing the dual entry of calcium from the extracellular fluid via voltage gated channels and from the sarcoplasmic reticulum via IP3 receptors and ryanodine receptors to initiate smooth muscle contraction

#### 3. Mechanisms of Calcium Removal and [[Excitation-Contraction Coupling#Muscle Relaxation|Muscle Relaxation]]
To initiate relaxation, intracellular calcium must be cleared from the cytosol. This is an active process requiring [[Adenosine Triphosphate|ATP]] and is handled by multiple transport proteins:

1.  **Sarcoplasmic endoplasmic reticulum calcium ATPase (SERCA):** Pumps calcium back into the sarcoplasmic reticulum for storage and future use.
2.  **Sarcolemmal calcium ATPase:** Actively pumps calcium out of the cell across the [[sarcolemma]] into the ECF.
3.  **Sodium-calcium exchanger (3Na+/1Ca++ antiporter):** Located on the sarcolemma, it utilizes the inward sodium gradient to extrude calcium into the ECF.

---
**Mnemonic for the IP3-mediated SR Calcium Release:**
**G-P-I-C** (Think of an "epic" contraction)
*   **G** - G-protein coupled receptor activation
*   **P** - Phospholipase C (PLC) generation
*   **I** - IP3 creation
*   **C** - Calcium ions released from the SR

#### Comparison of Calcium Sources in Muscle Types

| Feature | Skeletal Muscle | Smooth Muscle |
| :--- | :--- | :--- |
| **Primary Calcium Source** | Sarcoplasmic Reticulum | Extracellular Fluid & Sarcoplasmic Reticulum |
| **SR Development** | Highly developed | Poorly to moderately developed |
| **Membrane Invaginations** | T-tubules | Caveolae |
| **Calcium Binding Protein** | [[Cardiac troponins\|Troponin C]] | [[Calmodulin]] |
| **Latent Period** | Very short (< 5 ms) | Long (200 - 300 ms) |
| **Excitation Coupling** | Electromechanical (Direct DHPR-RyR interaction) | Electrochemical and Pharmacomechanical (Ca++-induced and IP3-induced) |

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

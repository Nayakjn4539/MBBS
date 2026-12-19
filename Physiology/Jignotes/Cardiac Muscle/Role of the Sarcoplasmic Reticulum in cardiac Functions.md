---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 145
---
# Role of the Sarcoplasmic Reticulum in cardiac Functions

### Structural Organization of the Cardiac Sarcoplasmic Reticulum

The Sarcoplasmic Reticulum (SR) is an extensive intracellular network of membranous tubules that plays a pivotal role in the regulation of intracellular calcium concentrations during the cardiac cycle. 

*   **Anatomic Arrangement:** Unlike skeletal muscle, the SR in Cardiac Muscle is less dense and not as elaborately developed. 
*   **Proximity to T-Tubules:** Terminal regions of the SR abut the T tubules (transverse tubules) or lie just beneath the [[sarcolemma]]. In Cardiac Muscle, the T tubules are located at the Z lines (unlike skeletal muscle where they are at the A-I junction). 
*   **Diad Formation:** A single T tubule pairs with one terminal cisterna of the SR to form a "diad" (rather than the triads seen in skeletal muscle).

> [!warning] Diagram Alert
> Structure of a cardiac muscle diad showing the juxtaposition of the T tubule and the terminal cisternae of the Sarcoplasmic Reticulum at the Z line

### Role in Excitation-Contraction Coupling (ECC)

The fundamental mechanism that links the electrical action potential to the mechanical contraction of the heart is known as [[Excitation-Contraction Coupling]]. In the heart, this is an **electrochemical process** heavily dependent on the SR.

#### 1. Calcium-Induced Calcium Release (CICR)
*   **Trigger Calcium:** When an action potential depolarizes the sarcolemma and travels down the T tubules, it causes voltage-gated L-type calcium channels (also known as Dihydropyridine receptors or DHPRs) to open. This allows a small amount of extracellular Ca2+ to enter the cytosol.
*   **Massive Calcium Release:** This "trigger" Ca2+ binds to and opens Ca2+-gated calcium channels on the SR membrane, known as Ryanodine receptors (RyR).
*   **Result:** The opening of the Ryanodine receptors releases a massive amount of stored Ca2+ from the Sarcoplasmic Reticulum into the myoplasm. 
*   **Contraction:** The released Ca2+ binds to [[Cardiac troponins|Troponin C]], causing a conformational change that moves [[Tropomyosin]] out of the way, exposing the myosin-binding sites on the actin filament and initiating cross-bridge cycling and muscle contraction.

> **Mnemonic:** **C**ardiac muscle **I**s **C**ompletely **R**eliant on **CICR** (**C**alcium-**I**nduced **C**alcium **R**elease).

> [!warning] Diagram Alert
> Mechanism of Calcium-Induced Calcium Release (CICR) showing extracellular calcium entering via L-type channels and triggering massive calcium release from the Ryanodine receptors on the Sarcoplasmic Reticulum

### Role in Cardiac Muscle Relaxation

For the heart to fill with blood during diastole, it must rapidly and actively relax. The Sarcoplasmic Reticulum is the primary structure responsible for lowering cytosolic calcium to enable this relaxation.

*   **SERCA Pump:** Calcium is actively pumped back into the SR against its concentration gradient by the sarcoplasmic endoplasmic reticulum Ca++ ATPase (SERCA). 
*   **Regulation by Phospholamban:** Phospholamban (PLN) is a regulatory regulatory micropeptide closely associated with SERCA. 
    *   *In its unphosphorylated state*, Phospholamban acts as an inhibitor of SERCA, slowing down the reuptake of Ca2+.
    *   *When phosphorylated* (e.g., during sympathetic stimulation), this inhibition is removed, allowing SERCA to rapidly sequester Ca2+ back into the SR.

> **Mnemonic:** **P**hospholamban **P**uts the **P**ump on **P**ause. (When Phospholamban is active, SERCA is inhibited).

### Autonomic Regulation of the Sarcoplasmic Reticulum

The Sympathetic nervous system strongly modulates the function of the SR to increase both the force of contraction (Inotropy) and the rate of relaxation (Lusitropy).

1.  **Sympathetic Activation:** Epinephrine and norepinephrine bind to Beta-1 adrenergic receptors on the sarcolemma.
2.  **Second Messenger Cascade:** This activates [[Adenylyl Cyclase-cAMP System|Adenylyl cyclase]], increasing intracellular [[Adenylyl Cyclase-cAMP System\|cAMP]], which subsequently activates Protein kinase A (PKA).
3.  **Phosphorylation Targets:**
    *   **L-type calcium channels:** PKA phosphorylates these channels, allowing more "trigger" Ca2+ to enter during the action potential.
    *   **Ryanodine receptors:** PKA phosphorylation enhances their sensitivity, leading to a greater fractional release of stored Ca2+.
    *   **Phospholamban:** PKA phosphorylates PLN, effectively disabling its inhibitory effect on SERCA. This drastically accelerates Ca2+ reuptake into the SR.
4.  **Overall Effect:** The heart contracts much more forcefully (due to increased cytosolic Ca2+ release) and relaxes much faster (due to accelerated Ca2+ sequestration), allowing adequate time for ventricular filling even at high heart rates.

### Differences Between Cardiac and Skeletal Muscle Sarcoplasmic Reticulum

| Feature | Cardiac Muscle | Skeletal Muscle |
| :--- | :--- | :--- |
| **Coupling Mechanism** | Electrochemical (Calcium-induced calcium release) | Electromechanical (Direct physical link between DHPR and RyR) |
| **Dependence on Extracellular Ca2+** | Absolute necessity (needs trigger Ca2+ to open RyR) | Not required (RyR opens via physical tether to DHPR) |
| **SR Density** | Less dense, moderately developed | Highly dense, extensively developed |
| **T-tubule Location** | Found at the Z lines | Found at the A-I junction |
| **Junctional Complex** | Diads (one T-tubule + one terminal cisterna) | Triads (one T-tubule + two terminal cisternae) |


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

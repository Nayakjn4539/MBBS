---
status: pending
tags: []
subject: Anesthesia
topic: Local Anesthetics
up: 128
---

# Local Anesthetics

# Classification of Local Anesthetics

Local anesthetics (LAs) are structurally composed of a lipophilic group (typically a benzene or thiophene ring) separated from a hydrophilic group (a tertiary amine) by an intermediate hydrocarbon chain. The nature of the linkage in this intermediate chain forms the basis for their primary classification into **Esters** and **Amides**. 

### 1. Classification Based on Chemical Structure

**Mnemonic to identify Amides vs. Esters:** 
Am**i**des have an **"i"** before the *-caine* suffix (e.g., L**i**docaine, Bup**i**vacaine). Esters do not have an **"i"** before the *-caine* (e.g., Procaine, Tetracaine).

| Feature | Amino Esters | Amino Amides |
| :--- | :--- | :--- |
| **Examples** | <ul><li>Procaine</li><li>Chloroprocaine</li><li>Tetracaine</li><li>Cocaine</li><li>Benzocaine</li></ul> | <ul><li>Lidocaine</li><li>Bupivacaine</li><li>Ropivacaine</li><li>Mepivacaine</li><li>Prilocaine</li></ul> |
| **Metabolism** | <ul><li>Hydrolyzed by plasma pseudocholinesterase.<br></li><li>*Exception:* Cocaine is primarily metabolized in the liver.</li></ul> | <ul><li>Metabolized by hepatic microsomal P-450 enzymes in the liver.<br></li><li>*Exception:* Articaine is metabolized in the plasma.</li></ul> |
| **Allergic Potential** | <ul><li>Higher incidence of true allergic reactions.<br></li><li>Metabolism yields para-aminobenzoic acid (PABA), a known allergen.</li></ul> | <ul><li>Extremely low incidence of true allergic reactions.<br></li><li>Allergies are usually due to the preservative *methylparaben* found in multi-dose vials.</li></ul> |
| **Chemical Stability** | <ul><li>Unstable in solution; degrade easily upon exposure to light/heat.</li></ul> | <ul><li>Highly stable in solution; can withstand autoclaving.</li></ul> |

*Sources:*

### 2. Classification Based on Duration of Action

The duration of action of local anesthetics correlates directly with their **lipid solubility** and **protein binding**; highly lipid-soluble agents diffuse more slowly away from the lipid-rich nerve environment and bind strongly to plasma proteins, prolonging their effect.

*   **Short Duration (15–30 minutes):** Chloroprocaine (the shortest-acting agent) and Procaine.
*   **Intermediate Duration (30–90 minutes):** Lidocaine, Mepivacaine, Prilocaine, and Cocaine.
*   **Long Duration (2–3+ hours):** Bupivacaine, Levobupivacaine, Ropivacaine, Tetracaine, and Etidocaine. *Note: Dibucaine is the longest-acting, most potent, and most toxic local anesthetic, though rarely used clinically today.*

---

# Mechanism of Action

The primary target of local anesthetics is the **voltage-gated sodium channel** (specifically, the alpha subunit) located on the neuronal cell membrane. LAs prevent the generation and propagation of action potentials by blocking the influx of sodium ions ($Na^+$).

### Step-by-Step Mechanism

1.  **Diffusion across the nerve sheath:** Local anesthetics are weak bases. At normal physiological pH (7.4), they exist in an equilibrium between the un-ionized (lipid-soluble/free-base) form and the ionized (water-soluble/cationic) form. The un-ionized, lipophilic form easily diffuses across the lipid-rich neural sheath (epineurium) and axonal membrane.
2.  **Intracellular Ionization:** Once inside the axoplasm, which has a slightly lower pH than the extracellular fluid, the local anesthetic takes up a proton ($H^+$) and becomes ionized (hydrophilic/charged).
3.  **Sodium Channel Blockade:** This ionized, protonated form binds to specific receptors on the inner (cytoplasmic) vestibule of the voltage-gated sodium channel. 
4.  **Prevention of Action Potential:** By blocking the channel from the inside, the local anesthetic decreases the rate of depolarization. The nerve fails to reach the threshold potential, preventing the massive sodium influx required to generate an action potential. 

### State-Dependent (Use-Dependent) Blockade
Sodium channels exist in three states: resting, activated (open), and inactivated. Local anesthetics have a significantly higher affinity for channels in the **activated** and **inactivated** states compared to the resting state. Consequently, nerves that are stimulated frequently (firing rapidly) are blocked more quickly and profoundly—a phenomenon known as **use-dependent** or **frequency-dependent blockade**.

### Secondary Mechanisms
Recent evidence shows that local anesthetics also block potassium and calcium channels. Due to this, electrolyte imbalances such as hypercalcemia and hypokalemia can antagonize the effect of local anesthetics. They also demonstrate inhibitory effects on N-methyl-D-aspartate (NMDA) receptors.

---

# Sequence of Nerve Blockade

The sensitivity of nerve fibers to local anesthetics depends primarily on two anatomical factors: **fiber diameter** and the **presence of myelin**. 
*   **Diameter:** Thinner fibers are generally blocked before thicker fibers.
*   **Myelination:** Myelinated fibers are blocked before unmyelinated fibers of the same diameter, because the local anesthetic only needs to block 3 successive Nodes of Ranvier to halt conduction in a myelinated nerve.

### Fiber Sensitivity Profile
Taking both diameter and myelination into account, the intrinsic sensitivity of nerve fibers to local anesthetics follows this order:
**Small myelinated fibers** ($A\gamma$ and $A\delta$) are the most sensitive > **Large myelinated fibers** ($A\alpha$ and $A\beta$) > **Mixed fibers** ($B$ fibers) > **Unmyelinated fibers** ($C$ fibers) are the most resistant to local anesthetic action. 

### Clinical Sequence of Blockade
Despite the intrinsic sensitivity of isolated fibers, the actual clinical progression of a block (especially in neuraxial anesthesia) is heavily influenced by the anatomical arrangement of fibers within a mixed nerve bundle (mantle vs. core fibers). In clinical practice, the sequence of functional loss typically follows:

1.  **Autonomic function** (B fibers and sympathetic C fibers)
2.  **Sensory function** (Pain and Temperature, mediated by $A\delta$ and C fibers)
3.  **Motor function / Proprioception** ($A\alpha$, $A\beta$, and $A\gamma$ fibers)

*Source:*

### Detailed Order of Sensory Modality Loss
When assessing the progression of a sensory block, the modalities are lost in a very specific, predictable sequence:

1.  **Temperature** (Cold sensation is lost before hot)
2.  **Pain** (Pinprick)
3.  **Touch** (Light touch)
4.  **Deep Pressure**
5.  **Proprioception**

*Source:*

**Important Note for Recovery:** The regression and recovery from the nerve block occur in the **exact reverse order** of the blockade (Motor $\rightarrow$ Sensory $\rightarrow$ Autonomic).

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

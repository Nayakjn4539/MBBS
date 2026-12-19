---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 870
---

# Tibial Nerve

### Origin and Root Value
The Tibial nerve is the larger terminal branch of the [[sciatic nerve]]. 
*   **Root Value:** It arises from the ventral divisions of the ventral rami of spinal nerves **L4, L5, S1, S2, and S3**.
*   **Beginning:** It begins at the superior angle of the popliteal fossa where the sciatic nerve bifurcates into the tibial and common peroneal nerves.

### Course and Relations
The course of the tibial nerve can be distinctively divided into its passage through the popliteal fossa and its descent in the back of the leg.

**In the Popliteal Fossa**
*   The nerve descends vertically through the center of the [[popliteal fossa]] from its upper angle to its lower angle.
*   It is the most superficial of the major neurovascular structures in this region. The popliteal vein lies deep to the tibial nerve, and the popliteal artery is the deepest structure.
*   It exits the fossa by passing beyond the distal border of the popliteus muscle.

**In the Back of the Leg**
*   The nerve enters the back of the leg by passing deep to the tendinous arch of the soleus muscle.
*   It descends as a neurovascular bundle accompanied by the posterior tibial vessels.
*   **Relations:** It lies superficial to the tibialis posterior muscle and deep to the flexor digitorum longus muscle. 

**Termination**
*   The nerve passes behind the medial malleolus, lying deep to the [[flexor retinaculum]] of the ankle.
*   It terminates deep to the retinaculum by dividing into its two terminal branches: the **medial plantar nerve** and the **lateral plantar nerve**.

> [!warning] Diagram Alert
> course and distribution of the tibial nerve from the popliteal fossa to the terminal branches in the foot

### Branches and Distribution
The tibial nerve provides extensive muscular, cutaneous, articular, and vascular innervation throughout the lower limb. 

| Location | Type of Branch | Distribution/Structures Supplied |
| :--- | :--- | :--- |
| **Popliteal Fossa** | **Muscular** | Medial and lateral heads of gastrocnemius, soleus, plantaris, popliteus (given off in the lower part of the fossa). |
| | **Cutaneous** | **Sural nerve:** Arises in the middle of the fossa, descends to pierce the deep fascia, accompanies the small saphenous vein, and supplies the skin of the lower half of the back of the leg and the lateral border of the foot to the tip of the little toe. |
| | **Articular** | Superior medial genicular, middle genicular, and inferior medial genicular nerves (given off in the upper part of the fossa). |
| **Back of Leg** | **Muscular** | Soleus, tibialis posterior, flexor digitorum longus, and flexor hallucis longus. |
| | **Cutaneous** | Medial calcaneal branches (pierce the flexor retinaculum to supply the skin of the heel). |
| | **Articular & Vascular**| Articular branches to the ankle joint; vascular branches to the posterior tibial artery. |
| **Terminal Branches** | **Medial Plantar Nerve** | *Muscular:* Abductor hallucis, flexor digitorum brevis, flexor hallucis brevis, 1st lumbrical. <br> *Cutaneous:* Medial 3.5 toes (including nail beds). |
| | **Lateral Plantar Nerve** | *Muscular:* Abductor digiti minimi, flexor digiti minimi brevis, adductor hallucis, flexor accessorius (quadratus plantae), 2nd–4th lumbricals, and all dorsal and plantar interossei. <br> *Cutaneous:* Lateral 1.5 toes. |

### Clinical Anatomy

**1. Tarsal Tunnel Syndrome**
*   **Pathology:** The tibial nerve can be compressed as it passes deep to the flexor retinaculum at the ankle.
*   **Symptoms:** This entrapment neuropathy leads to severe pain in the sole of the foot and toes. It may also cause motor weakness or paralysis of the intrinsic muscles of the sole supplied by the medial and lateral plantar nerves.

**2. Motor and Sensory Loss (Tibial Nerve Injury)**
*   **Motor Deficits:** If injured in the upper calf, there is a loss of function in the superficial and deep calf muscles (leading to an inability to plantarflex the ankle and invert the foot) and paralysis of the intrinsic muscles of the sole.
*   **Sensory Deficits:** Loss of sensation over the entire sole of the foot, the plantar aspect of the toes, and the nail beds on the dorsum of the foot.

**3. "Safe Side" of the Tibial Nerve**
*   In the popliteal fossa, almost all muscular branches of the tibial nerve arise from its **lateral side**, with the exception of the branch to the medial head of the gastrocnemius. Therefore, during surgical procedures, the **medial side** of the tibial nerve is considered the "safe side" for dissection.

> **Mnemonic for structures passing deep to the Flexor Retinaculum (Anterior to Posterior):**
> *Talented Doctors Are Never Hungry*
> *   **T**alented: **T**ibialis posterior tendon
> *   **D**octors: Flexor **D**igitorum longus tendon
> *   **A**re: Posterior tibial **A**rtery
> *   **N**ever: Tibial **N**erve
> *   **H**ungry: Flexor **H**allucis longus tendon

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

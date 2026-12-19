---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 855
---

# Lateral Cutaneous Nerve of Thigh

### Lateral Cutaneous Nerve of Thigh (Lateral Femoral Cutaneous Nerve)

**Root Value and Origin**
*   **Root Value:** Derived from the dorsal divisions of the ventral (anterior) primary rami of the **L2 and L3** spinal nerves.
*   **Origin:** It is a prominent branch of the [[lumbar plexus]].

> **Mnemonic:** To remember the root value, think "**L**ateral **C**utaneous = **L2, L3**" (The **L**etters match the **L**umbar roots).

**Course and Relations**
*   **In the Abdomen:** The nerve emerges from the lateral border of the psoas major muscle. It runs obliquely downwards and laterally across the iliac fossa, lying directly over the iliacus muscle. 
*   **Visceral Relations:** 
    *   *Right side:* Passes posterolateral to the caecum, separated from it by the iliac fascia and peritoneum.
    *   *Left side:* Passes posterior to the inferior part of the descending colon.
*   **Entry into the Thigh:** It leaves the abdomen and enters the thigh by passing behind, or sometimes through, the lateral end of the [[inguinal ligament]]. It commonly passes about 1 to 2 cm medial to the anterior superior iliac spine (ASIS) and runs anterior to or through the sartorius muscle.

> [!warning] Diagram Alert
> Course of the lateral cutaneous nerve of the thigh from the lumbar plexus, crossing the iliac fossa, exiting deep to the inguinal ligament near the ASIS, and distributing into the thigh

**Branches and Distribution**
As it enters the thigh, the nerve divides into two major branches to supply the skin and fascia:
1.  **Anterior Branch:** 
    *   Becomes superficial approximately 10 cm distal to the anterior superior iliac spine.
    *   Supplies the skin of the anterior and anterolateral aspects of the thigh as far distally as the knee.
    *   Terminally connects with the cutaneous branches of the anterior division of the femoral nerve and the infrapatellar branch of the saphenous nerve to participate in the formation of the **peripatellar plexus**.
2.  **Posterior Branch:** 
    *   Pierces the [[fascia lata]] at a higher level than the anterior branch.
    *   Supplies the skin on the lateral surface of the thigh, extending from the greater trochanter down to the mid-thigh.
    *   It also sweeps backwards to supply the skin over the anterior part of the gluteal region.
    *   *Sensory distribution also includes the parietal peritoneum in the iliac fossa prior to exiting the abdomen*.

**Summary Table of the Lateral Cutaneous Nerve of Thigh**

| Feature | Description |
| :--- | :--- |
| **Plexus of Origin** | Lumbar plexus |
| **Root Value** | L2, L3 (Dorsal divisions) |
| **Key Landmark for Exit** | Deep to the inguinal ligament, ~1 cm medial to the ASIS |
| **Motor Supply** | None (purely sensory) |
| **Sensory Supply** | Anterolateral thigh, lower lateral gluteal region, parietal peritoneum of iliac fossa |

**Clinical Anatomy**
*   **[[Meralgia paraesthetica]]:** The lateral cutaneous nerve of the thigh can get compressed, entrapped, or entangled as it pierces or passes behind the inguinal ligament. This results in a localized neuropathy characterized by burning pain, tingling, numbness, and anaesthesia over the anterolateral aspect of the thigh. This condition is often aggravated by tight clothing, belts, or obesity.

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

---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Nerves
up: 476
---

# Typical Intercostal Nerves

### General Overview and Classification

Intercostal nerves are the ventral primary rami of the first to eleventh thoracic spinal nerves (T1-T11). The ventral ramus of the twelfth thoracic nerve lies below the 12th rib and is termed the [[subcostal nerve]]. Based on their distribution, intercostal nerves are classified into typical and atypical types.

| Classification | Spinal Segments | Distribution |
| :--- | :--- | :--- |
| **Typical Intercostal Nerves** | T3, T4, T5, T6 | Supply only the [[thoracic wall]] and are confined strictly to their respective intercostal spaces. |
| **Atypical Intercostal Nerves** | T1, T2, T7, T8, T9, T10, T11 | Extend beyond the thoracic wall. T1 joins the brachial plexus; T2 gives rise to the intercostobrachial nerve (supplying the arm); T7-T11 supply the anterior abdominal wall and are known as thoraco-abdominal nerves. |

---

### Course and Relations of a Typical Intercostal Nerve

A typical intercostal nerve runs a highly structured course within its specific intercostal space.

*   **Origin to Costal Groove:** It begins after the thoracic spinal nerve gives off its dorsal primary ramus. It enters the posterior part of the intercostal space by passing behind the posterior intercostal vessels.
*   **Neurovascular Arrangement:** It travels in the costal groove situated at the lower border of the upper rib. 
    *   *Mnemonic:* **VAN** (From above downwards: **V**ein, **A**rtery, **N**erve). 
    *   The order is posterior intercostal vein, posterior intercostal artery, and the intercostal nerve lying lowest in the bundle.
*   **Muscular Planes:** As it courses anteriorly, the nerve navigates between specific muscular layers:
    1.  Initially, it lies between the posterior intercostal membrane and the subcostalis muscle.
    2.  It then runs between the internal intercostal muscle and the innermost intercostal muscle.
    3.  Near its anterior termination, it lies between the internal intercostal muscle and the sternocostalis muscle (also called transversus thoracis).
*   **Anterior Termination:** At the anterior end of the space, it passes in front of the internal thoracic vessels, pierces the internal intercostal muscle, the anterior intercostal membrane, and the pectoralis major muscle. It finally emerges as the anterior cutaneous branch.

> [!warning] Diagram Alert
> Transverse section of the intercostal space showing the muscle planes and the VAN neurovascular bundle in the costal groove

---

### Branches of a Typical Intercostal Nerve

The typical intercostal nerve gives off several functional branches during its course:

1.  **Rami Communicantes**: Connect the intercostal nerve to the adjacent thoracic sympathetic ganglion. Each nerve contains a white ramus communicans (preganglionic) and a grey ramus communicans (postganglionic).
2.  **Collateral Branch**: Arises near the angle of the rib and courses along the upper border of the lower rib. It supplies the intercostal muscles, costal pleura, and [[periosteum]].
3.  **Lateral Cutaneous Branch**: Arises near the midaxillary line. It pierces the intercostal muscles to reach the skin, dividing into anterior and posterior branches to supply the lateral thoracic wall.
4.  **Anterior Cutaneous Branch**: The terminal extension of the nerve. It divides into medial and lateral branches to supply the skin of the anterior chest wall.
5.  **Muscular Branches**: Innervate the external, internal, and innermost intercostal muscles, as well as the subcostalis and transversus thoracis.
6.  **Pleural Branches**: Provide sensory innervation to the underlying costal pleura.

---

### Clinical Anatomy

*   **Intercostal Nerve Block**: Administered to provide local anesthesia for rib fractures or chest wall surgeries. The anesthetic is injected at the lower border of the upper rib near the costal groove to directly target the nerve.
*   **Paracentesis Thoracis (Pleural Tap)**: To drain fluid from the pleural cavity, the needle is inserted directly along the *upper border of the lower rib*. This prevents injury to the main neurovascular bundle (VAN), which runs securely in the costal groove at the lower border of the upper rib. 
*   **Herpes Zoster (Shingles)**: A viral infection affecting the posterior root or [[sensory ganglia]]. It manifests as a painful vesicular rash that strictly follows the [[dermatome]] supplied by the affected intercostal nerve.
*   **Root Pain / Girdle Pain**: Irritation of an intercostal nerve (such as from a compressed intervertebral disc or spinal tumor) causes severe pain referred to its peripheral termination on the front of the chest or abdomen.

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

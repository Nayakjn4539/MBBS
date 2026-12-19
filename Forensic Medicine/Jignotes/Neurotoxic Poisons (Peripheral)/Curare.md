---
status: pending
tags: []
subject: Forensic Medicine
topic: Neurotoxic Poisons (Peripheral)
up: 228
---

# Curare

### **NEUROTOXIC POISONS: PERIPHERAL**

These poisons act primarily on the neuromuscular junction or the peripheral nerves, causing paralysis without affecting the central nervous system (consciousness is usually retained).

---

### **1. CURARE**

**Source:**
It is a resinous extract obtained from the bark/stems of various plants, primarily **Strychnos toxifera** and *Chondrodendron tomentosum*.

**Active Principle:**
The active alkaloid is **Curarine**.

**Mode of Action:**
*   It acts on the motor end plate of the muscles.
*   It competitively blocks **[[Acetylcholine]]** (ACh) at the postsynaptic membrane of the neuromuscular junction.
*   It causes flaccid muscle paralysis but has **no effect** on the central nervous system or sensory nerves.

**Signs and Symptoms:**
The symptoms appear rapidly if injected (it is harmless if swallowed because it is not absorbed from the GIT unless there is a raw surface).
1.  **Muscle Weakness:** Starts in the face and neck, followed by limbs.
2.  **Paralysis:** Complete flaccid paralysis occurs.
3.  **Ptosis:** Drooping of eyelids, difficulty in speech and swallowing.
4.  **Respiration:** Paralysis of respiratory muscles (intercostals and diaphragm) leads to death from asphyxia.
5.  **Consciousness:** The victim remains **fully conscious** and aware until death occurs from hypoxia.

**Fatal Dose:** 60 mg.
**Fatal Period:** 1 to 2 hours.

**Treatment:**
*   **Artificial Respiration:** This is the most critical step to maintain oxygenation until the drug is metabolized.
*   **Antidote:** **Neostigmine** (cholinesterase inhibitor) is the physiological antidote.
    *   Dose: 5 to 10 mg I.V., usually preceded by **[[Atropine]]** (0.6 to 1.2 mg) to block muscarinic side effects.
*   **Ligature:** If introduced via a wound (arrow), apply a ligature proximal to the site and wash with Potassium Permanganate ($KMnO_4$).

**Medicolegal Aspects:**
*   **Arrow Poison:** Historically used by South American Indians for hunting.
*   **Anesthesia:** Used as a muscle relaxant during surgery; death may occur due to overdose or inadequate ventilation.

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

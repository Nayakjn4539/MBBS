---
status: pending
tags: []
subject: Anesthesia
topic: Regional Anesthesia
up: 149
---

# Scalp Blocks

# Anatomy of Scalp Blocks

A comprehensive scalp block requires anesthetizing several distinct terminal nerves that form a "ring" around the head. The scalp is innervated by a combination of branches from the trigeminal nerve (Cranial Nerve V) anteriorly and the cervical spinal nerves posteriorly. 

### Mnemonic for Scalp Nerves
To easily remember the six key nerves targeted in a complete scalp block, use the mnemonic **Giant Lizards Always Scare Some Zebras**:
*   **G**reater occipital nerve
*   **L**esser occipital nerve
*   **A**uriculotemporal nerve
*   **S**upraorbital nerve
*   **S**upratrochlear nerve
*   **Z**ygomaticotemporal nerve

# Specific Target Nerves and Block Techniques

### 1. Anterior Scalp Nerves (Trigeminal Nerve Branches)
The anterior portion of the scalp and forehead receives sensory innervation from the ophthalmic (V1) and maxillary (V2) divisions of the trigeminal nerve.

*   **Supraorbital Nerve:** This is a terminal branch of the ophthalmic division of the trigeminal nerve. The nerve is easily located and blocked with local anesthetic at the supraorbital notch, which sits on the supraorbital ridge directly above the pupil.
*   **Supratrochlear Nerve:** Also a branch of the ophthalmic division, it is blocked by depositing local anesthetic at the superior medial corner of the orbital ridge.
*   **Zygomaticotemporal Nerve:** This nerve is a branch of the zygomatic nerve, which originates from the maxillary division of the trigeminal nerve and supplies the anterior temporal region. 
*   **Auriculotemporal Nerve:** This nerve originates from the mandibular division of the trigeminal nerve and provides sensory innervation to the lateral aspects of the scalp.

### 2. Posterior Scalp Nerves (Cervical Plexus Branches)
The posterior scalp and occipital regions are innervated by branches of the cervical spinal roots rather than cranial nerves.

*   **Greater Occipital Nerve:** This nerve is derived from the dorsal primary rami of the C2 and C3 spinal nerves. It emerges near the external occipital protuberance. The nerve is blocked approximately 3 cm lateral to the occipital prominence at the level of the superior nuchal line, positioned just medial to the occipital artery. The occipital artery is often palpable and serves as an excellent landmark to avoid vascular injection.
*   **Lesser Occipital Nerve:** Arising from the ventral rami of the C2 and C3 spinal roots, this nerve supplies the lateral aspect of the posterior scalp. It is blocked by injecting local anesthetic 2 to 3 cm lateral to the greater occipital nerve, along the nuchal ridge.

# Clinical Indications

Scalp blocks and specific terminal nerve blocks are highly versatile in both surgical and pain management settings:
*   **Diagnostic and Therapeutic Pain Management:** Blockade of the occipital nerves is particularly useful in the diagnosis and therapeutic management of occipital headaches and neuralgias. For patients experiencing temporary but positive relief, implantation of an occipital nerve stimulator may be considered for prolonged relief.
*   **Surgical Anesthesia and Analgesia:** A complete block provides excellent regional anesthesia for superficial scalp procedures and is frequently used to blunt the intense sympathetic response to cranial pinning (Mayfield pins) or surgical incisions.

# Complications and Safety

*   **Intravascular Injection:** The scalp is highly vascular, increasing the risk of local anesthetic systemic toxicity. Specifically, the greater occipital nerve lies immediately adjacent to the occipital artery, making accidental intravascular injection a potential risk. Always aspirate carefully prior to injection. 

# Summary of Scalp Innervation

| Nerve | Origin | Anatomical Landmark / Block Technique |
| :--- | :--- | :--- |
| **Supraorbital Nerve** | Ophthalmic division (V1) | • Located at the supraorbital notch <br> • Found on the supraorbital ridge, directly above the pupil |
| **Supratrochlear Nerve** | Ophthalmic division (V1) | • Blocked at the superior medial corner of the orbital ridge |
| **Zygomaticotemporal Nerve** | Maxillary division (V2) | • Branch of the zygomatic nerve <br> • Localized near the anterior temporal region |
| **Auriculotemporal Nerve** | Mandibular division (V3) | • Targets the lateral aspect of the scalp |
| **Greater Occipital Nerve** | Dorsal primary rami of C2 and C3 | • Blocked ~3 cm lateral to the occipital prominence <br> • Level of the superior nuchal line, just medial to the occipital artery |
| **Lesser Occipital Nerve** | Ventral rami of C2 and C3 | • Blocked 2 to 3 cm lateral to the greater occipital nerve along the nuchal ridge |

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

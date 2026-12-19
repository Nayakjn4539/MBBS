---
status: pending
tags: []
subject: Surgery
topic: Surgical Instruments
up: 484
---
# Instruments of Parotidectomy

[[Parotidectomy]] is a delicate procedure requiring precision instruments, primarily due to the intimate relationship between the Parotid Gland and the [[Facial Nerve]]. The surgical set focuses on fine dissection, hemostasis without thermal injury, and nerve preservation.

> [!warning] Diagram Alert
> Illustration of a surgical tray setup for parotidectomy showing mosquito forceps, skin hooks, and bipolar forceps

### 1. Incision and Flap Raising Instruments

| Instrument | Description & Function |
| :--- | :--- |
| **Bard-Parker Handle (BP Handle)** | Usually No. 3 handle is used. It holds the blade for the initial incision. |
| **Surgical Blade** | **No. 15 blade** is typically used for precise, curvilinear skin incisions (e.g., Lazy S or Modified Blair's Incision) in the neck and face region. |
| **Skin Hooks** | Essential for lifting the skin edges while raising the sub-platysmal flap. They allow traction without crushing the delicate skin of the face and neck. |
| **Toothed Forceps (Adson’s)** | Used to hold the skin edges during incision and closure. **Adson's forceps** are preferred for their fine tip. |

### 2. Dissection and Nerve Identification Instruments

The core of the surgery involves dissecting the gland off the facial nerve.

*   **Mosquito Forceps (Halsted’s):**
    *   These are small, curved, fine artery forceps.
    *   **Function:** Used for **blunt dissection**. The tips are inserted into the parotid tissue along the line of the nerve and gently opened (spread) to separate the glandular tissue from the Facial Nerve branches. This technique is crucial for "tunneling" or "centripetal dissection".
*   **McIndoe Scissors:**
    *   These are finer than Metzenbaum Scissors.
    *   **Function:** Specifically designed for cutting fine tissue in ENT and plastic surgeries. They are used to divide the parotid fascia and tissues once the nerve has been visualized and protected.
*   **Nerve Stimulator / Monitor:**
    *   **Function:** An intraoperative device used to electrically stimulate tissues to identify the main trunk and branches of the facial nerve. It helps confirm the integrity of the nerve during dissection.
*   **Bipolar Electrocautery Forceps:**
    *   **Function:** Used for coagulation of small blood vessels near the facial nerve. Unlike monopolar cautery, the current flows only between the two tips of the forceps, minimizing lateral thermal spread and reducing the risk of nerve injury.

### 3. Retractors

Proper exposure is vital to visualize the deep landmarks like the Stylomastoid Foramen.

*   **Langenbeck Retractor:** Used to retract the strap muscles and deeper soft tissues.
*   **Cat’s Paw Retractor:** Used for retracting skin flaps and superficial fascia.
*   **Joll's Retractor:** While often used in thyroid surgery, self-retaining retractors like Joll's or Mastoid retractors are used to keep the operative field open by retracting the sternocleidomastoid muscle and skin flaps.
*   **Doyen's Towel Clip:** Often used to secure drapes or hold the ear lobule out of the way.

### 4. Haemostasis and Suction

*   **Adrenaline Neuro-patties:**
    *   Small cottonoids soaked in adrenaline.
    *   **Function:** Applied to the surgical bed, particularly near the stylomastoid foramen where bleeding from the stylomastoid artery can be brisk. They provide hemostasis through pressure and vasoconstriction.
*   **Yankauer Suction Cannula:**
    *   **Function:** To clear blood and saliva from the field. A fine tip suction is preferred during nerve dissection.

### 5. Closure and Drainage

*   **Suction Drain (Romo Vac / Minivac):**
    *   **Function:** A negative pressure drain placed under the flap to prevent the collection of blood (Hematoma) or saliva/serum (Seroma) post-operatively.
    *   Ideally placed away from the facial nerve anastomosis site if nerve repair was performed.
*   **Needle Holder:** Used for suturing the platysma and skin.

### Summary Table of Key Instruments

| Instrument | Specific Use in Parotidectomy |
| :--- | :--- |
| **Mosquito Forceps** | Spreading tissues to find nerve branches (Tunneling) |
| **Bipolar Forceps** | Haemostasis near the facial nerve |
| **Adrenaline Patties** | Controlling ooze near stylomastoid foramen |
| **Skin Hooks** | Raising the skin flap |
| **Nerve Monitor** | Verifying nerve integrity |

---
**Mnemonic for Facial Nerve Branches (The structures being preserved):**
**T**o **Z**anzibar **B**y **M**otor **C**ar
*   **T**emporal
*   **Z**ygomatic
*   **B**uccal
*   **M**arginal Mandibular
*   **C**ervical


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

---
status: pending
tags: []
subject: Gynaecology
topic: Diseases Of Uterine Ligaments
up: 189
---

### Broad Ligament Cysts

**Broad ligament cysts** (also known as [[paraovarian cysts]] or paratubal cysts) are fluid-filled sacs located between the two layers of the broad ligament. They are extra-ovarian adnexal masses that constitute approximately 10–20% of all adnexal masses. These cysts are usually benign, with malignant transformation being a rare occurrence.

---

### Etiology and Embryological Origin

These cysts arise from the remnants of embryological ducts found within the mesosalpinx (the part of the broad ligament between the fallopian tube and the ovary).

| Origin | Structure | Description |
| :--- | :--- | :--- |
| **Mesonephric (Wolffian) Duct Remnants** | Gartner's duct cyst | Located along the lateral vaginal wall, cervix, or broad ligament. |
| | Epoophoron (Organ of Rosenmüller) | Located in the lateral part of the mesosalpinx. |
| | Paroophoron | Located closer to the uterus in the mesosalpinx. |
| | Kobelt's cysts | Outer series of tubules of the epoophoron. |
| **Paramesonephric (Mullerian) Duct Remnants** | Hydatid of Morgagni | A small, pedunculated cyst attached to the fimbriated end of the fallopian tube. Extremely common and usually insignificant. |
| **Mesothelial Origin** | Serous inclusion cysts | Arise from the mesothelium covering the peritoneum. |

---

### Pathology

*   **Gross Appearance**:
    *   Usually unilocular (single cavity) and thin-walled.
    *   Filled with clear, watery fluid.
    *   **Anatomical Relation**: They are situated *between* the leaves of the broad ligament. As they enlarge, they may stretch the fallopian tube over the surface of the cyst. The ovary is typically separate and intact but may be flattened or displaced by a very large cyst.
*   **Microscopy**:
    *   Lined by flattened or low columnar epithelium (depending on origin).
    *   Smooth muscle fibers may be present in the cyst wall.

---

### Clinical Features

Most broad ligament cysts are small and asymptomatic, often found incidentally during ultrasound or surgery.

*   **Symptoms**:
    *   **Asymptomatic**: Small cysts.
    *   **Pain**: Dull aching sensation or acute pain if complications (torsion) occur.
    *   **Abdominal Mass**: Large cysts may present as a palpable lower abdominal swelling.
    *   **Pressure Symptoms**: Urinary frequency or constipation if the cyst is large enough to compress adjacent organs.
*   **Signs**:
    *   **Per Vaginal Examination**: A cystic, non-tender adnexal mass may be palpable.
    *   **Differentiation**: It is clinically difficult to distinguish a broad ligament cyst from an ovarian cyst. A key distinguishing feature (though hard to elicit) is that the cyst is separate from the uterus and the ovary.

---

### Complications

1.  **Adnexal Torsion**: The cyst can twist on its pedicle (if pedunculated) or cause the entire adnexa (tube and ovary) to twist, leading to ischemia and acute pelvic pain.
2.  **Rupture**: Spontaneous or traumatic rupture can occur, though less common than in ovarian cysts.
3.  **Hemorrhage**: Bleeding into the cyst.
4.  **Infection**: Rare.
5.  **Neoplasia**: Malignant transformation is rare but can occur (e.g., papillary serous tumors).

---

### Diagnosis

The primary goal is to differentiate these cysts from ovarian neoplasms.

*   **Ultrasound (TVS)**:
    *   **Key Finding**: An anechoic (black), thin-walled cyst that is **separate from the ipsilateral ovary**.
    *   **Split Sign**: Gentle pressure with the vaginal probe can separate the cyst from the ovary, confirming its extra-ovarian nature.
    *   No solid components or septations (usually).
*   **MRI**: Useful for definitive characterization if ultrasound is inconclusive or to map the extent of a large cyst.

> [!warning] Diagram Alert
> ultrasound showing a simple cyst adjacent to but separate from a normal-appearing ovary, demonstrating the 'split sign'

---

### Management

Management depends on the size of the cyst, symptoms, and the patient's age.

#### 1. Expectant Management (Observation)
*   **Indications**: Small, asymptomatic cysts (< 5 cm) with benign features on ultrasound.
*   **Protocol**: Serial ultrasound monitoring to ensure stability.

#### 2. Surgical Management
*   **Indications**:
    *   Large cysts (usually > 5 cm) due to risk of torsion.
    *   Symptomatic cysts (pain, pressure).
    *   Diagnostic uncertainty (suspicion of malignancy).
    *   Complications (torsion, rupture).
*   **Procedure**: **Cystectomy (Enucleation)** via **Laparoscopy** or **Laparotomy**.
    *   **Technique**:
        1.  Incision is made through the peritoneum of the broad ligament (not the tube).
        2.  The cyst is carefully enucleated (shelled out) from between the leaves of the broad ligament.
        3.  **Preservation of Fertility**: Care must be taken to avoid damage to the blood supply of the fallopian tube and ovary. The fallopian tube, which is often stretched over the cyst, usually retracts to its normal size after the cyst is removed.
    *   **Aspiration**: Simple aspiration is generally **contraindicated** due to high recurrence rates and the inability to rule out malignancy histologically.

---

### Differential Diagnosis

*   **Ovarian Cysts**: Functional cysts, dermoid cysts, cystadenomas.
*   **Hydrosalpinx**: Fluid-filled, dilated fallopian tube; often appears retort-shaped on ultrasound.
*   **Pedunculated Fibroid**: Specifically a broad ligament fibroid; appears solid on ultrasound.
*   **Peritoneal Inclusion Cysts**: Fluid collections trapped by adhesions.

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

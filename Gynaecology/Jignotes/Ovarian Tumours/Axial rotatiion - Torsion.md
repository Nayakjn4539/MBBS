---
status: pending
tags: []
subject: Gynaecology
topic: Ovarian Tumours
up: 294
---

# Axial rotatiion - Torsion

### Axial Rotation (Torsion) of Ovarian Tumors

**Axial rotation** or **torsion** is one of the most common and serious complications of ovarian tumors, referring to the rotation of the tumor and its pedicle around its own axis. This results in the compromise of the vascular supply, leading to hemorrhagic infarction and necrosis.

### Incidence and Predisposing Factors
Torsion is the most common complication of benign ovarian tumors, occurring in approximately **10–15%** of cases.

*   **Tumor Type:**
    *   It is most frequently seen in **benign tumors**. Malignant tumors are less likely to undergo torsion because they are often fixed to surrounding structures by adhesions or infiltration.
    *   **[[Dermoid cyst]]** (Mature cystic teratoma) is the most common tumor to undergo torsion due to its high fat content (buoyancy), heavy weight, and long pedicle.
    *   **[[Paraovarian cysts]]** and **fimbrial cysts** are also prone to torsion.
*   **Tumor Size:**
    *   Moderate-sized tumors (6–10 cm) are most prone to torsion because they are heavy enough to twist but small enough to move within the pelvic cavity.
    *   Very large tumors are restricted by the pelvic walls, and very small tumors lack the leverage to twist.
*   **Pregnancy and Puerperium:**
    *   Torsion is a common complication during pregnancy and the puerperium.
    *   **Timing:** Most common in the first trimester (as the uterus rises) or the early **puerperium** (due to the sudden decrease in uterine size creating space for movement).

**Risk Factors Table**

| Factor | Description |
| :--- | :--- |
| **Mobility** | Free mobility of the tumor facilitates rotation. |
| **Pedicle Length** | A long, thin pedicle (containing the infundibulopelvic ligament and utero-ovarian ligament) increases risk. |
| **Pregnancy** | Changes in uterine size displace the tumor. |
| **Tumor Weight** | Asymmetrical weight distribution (e.g., uneven density in teratomas). |

### Pathophysiology
The pedicle of the ovarian tumor twists, usually in a clockwise direction.

1.  **Venous Occlusion:** The veins in the pedicle are thin-walled and are compressed first. This leads to massive congestion, engorgement, and hemorrhage within the tumor.
2.  **Arterial Occlusion:** As swelling increases, the arterial supply (which has thicker walls) is eventually compromised.
3.  **Hemorrhagic Infarction:** The simultaneous inflow of arterial blood (initially) with blocked venous outflow causes the tumor to become tense, dark red, or purple (hemorrhagic infarction).
4.  **Necrosis/Gangrene:** Complete vascular compromise leads to ischemia, necrosis, and gangrene.
5.  **Rupture/Infection:** The necrotic tumor may rupture, leading to chemical **[[peritonitis]]** or secondary infection.

> [!warning] Diagram Alert
> Drawing of a twisted ovarian pedicle showing the ovary turning purple/black due to venous congestion, with the fallopian tube often involved in the torsion

### Clinical Features
Patients typically present as an **acute abdominal emergency**.

**Symptoms:**
*   **Acute Abdominal Pain:** Sudden onset of severe, sharp, unilateral lower abdominal pain. The pain may be intermittent initially (as the ovary twists and untwists) before becoming constant.
*   **Nausea and Vomiting:** Very common due to peritoneal irritation and reflex autonomic stimulation.
*   **History:** Patient may have a known history of an ovarian cyst.

**Signs:**
*   **Tachycardia:** Pulse rate rises, especially if infarction or shock develops.
*   **Tenderness:** Marked tenderness over the lower abdomen (unilateral).
*   **Rigidity and Guarding:** Present if peritonitis has set in.
*   **Palpable Mass:** A tense, extremely tender, cystic mass may be felt distinct from the uterus on bimanual examination. However, extreme tenderness may make examination difficult.

### Differential Diagnosis
The condition mimics other acute abdominal emergencies:
1.  **Acute Appendicitis:** Pain usually starts periumbilical and shifts to the right iliac fossa; fever is more prominent.
2.  **Ruptured [[Ectopic Pregnancy]]:** Associated with amenorrhea and positive $\beta$-hCG.
3.  **Red Degeneration of Fibroid:** Usually occurs in pregnancy; mass is continuous with the uterus.
4.  **Twisted Hydrosalpinx**.
5.  **Renal Colic**.

### Diagnosis
*   **Ultrasound (USG):** The primary imaging modality.
    *   Shows an enlarged, edematous ovary with peripherally displaced follicles.
    *   **Color Doppler:** Demonstrates the **"Whirlpool sign"** of the twisted pedicle. Absent or decreased blood flow confirms ischemia, though arterial flow may persist in early stages.
*   **Tumor Markers:** Not useful for acute diagnosis but may be elevated (e.g., CA-125) due to peritoneal irritation.

### Management
**Immediate surgical intervention** is mandatory to prevent gangrene, rupture, and peritonitis.

**Surgical Approach:**
1.  **Laparoscopy:** The preferred method for diagnosis and treatment (Gold Standard).
2.  **Laparotomy:** Required if the mass is very large, malignancy is suspected, or technical skills for laparoscopy are unavailable.

**Procedure:**
*   **Conservative Surgery (Ovarian Sparing):**
    *   Indicated for young patients and premenopausal women if the tissue appears viable.
    *   **Detorsion:** The adnexa is untwisted to restore blood flow.
    *   **Cystectomy:** Removal of the cyst while preserving ovarian tissue.
    *   **Oophoropexy:** Fixation of the ovary may be performed to prevent recurrence.
*   **Radical Surgery:**
    *   **Salpingo-oophorectomy:** If the ovary is gangrenous, black, and necrotic, removal of the tube and ovary is necessary.
    *   *Note:* Historically, untwisting a gangrenous ovary was discouraged due to fear of emboli, but recent evidence suggests detorsion to assess viability is generally safe before removal.

**Management in Pregnancy:**
*   Surgery is indicated regardless of the gestational age if acute torsion occurs.
*   If corpus luteum is removed before 8–10 weeks, progesterone support is required to maintain pregnancy.

### Mnemonic
**TRIP** (Complications of Ovarian Tumors):
*   **T** - **T**orsion (Most common)
*   **R** - **R**upture
*   **I** - **I**nfection
*   **P** - **P**seudomyxoma peritonei (specifically for mucinous tumors)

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

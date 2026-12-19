---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 184
---

# Breast - Breast Cysts


Breast Cysts are fluid-filled sacs within the breast tissue. They are a very common cause of breast lumps and are considered a part of the **Aberrations of Normal Development and Involution (ANDI)** classification rather than a true disease process.

### Epidemiology and Aetiology
*   **Age Group:** Most common in women aged **35–55 years** (perimenopausal). They are rare in postmenopausal women unless they are on [[hormone replacement therapy]] (HRT).
*   **Pathogenesis:**
    *   They result from **involution of the lobules** combined with blockage of ducts.
    *   **Hormonal Influence:** The condition is **oestrogen-dependent**. Hyperoestrogenaemia leads to loss of stroma and ductal obstruction.
    *   **Process:** Increased secretion + Ductile obstruction $\rightarrow$ Dilation of acini $\rightarrow$ Cyst formation.

> [!warning] Diagram Alert
> schematic drawing showing the terminal duct lobular unit (TDLU) distending to form a microcyst and then a macrocyst

### Clinical Features
*   **Presentation:**
    *   Often presents as a **painless lump**.
    *   Can present **suddenly** causing alarm to the patient.
    *   May be associated with **cyclical mastalgia** (pain worse before menstruation).
    *   Often **multiple** and may be **bilateral**.
*   **Palpation:**
    *   **Consistency:** Smooth, soft, and **fluctuant**.
    *   **Tension:** If the fluid is under high tension, the cyst may feel **hard** and can mimic a solid tumour or malignancy.
    *   **Mobility:** Well-localized and mobile; **not fixed** to the chest wall or muscle.
    *   **Blue Dome Cyst of Bloodgood:** A large cyst appearing bluish through the tissue, associated with fibrocystadenosis.

---

### Classification (Radiological)
Assessment is primarily done via **[[Ultrasonography]]** (USG), especially in dense breasts.

| Type of Cyst | USG Features | BI-RADS Score | Risk of Malignancy | Management |
| :--- | :--- | :--- | :--- | :--- |
| **Simple Cyst** | Smooth-walled, **anechoic** (black), posterior acoustic enhancement, no solid component. | **BI-RADS 2** | ~ 0% | **Observation** (if asymptomatic).<br>Aspiration (if painful/large). |
| **Complicated Cyst** | Thick-walled, contains **intracystic floating debris** (internal echoes) that moves with posture/gravity. | **BI-RADS 3** | < 2% | **Aspiration**.<br>Antibiotics if infected.<br>Short-interval follow-up. |
| **Complex Cyst** | Thick walls, **septations**, or a **solid component** (mural nodule) in the wall. | **BI-RADS 4** | Higher risk (suspect cystadenocarcinoma or intracystic papilloma) | **Biopsy** is mandatory (Core needle biopsy or excision). |

> **Note:** A complicated cyst mimics an abscess or hematoma, while a complex cyst mimics malignancy.

---

### Diagnostic Work-up
The standard **[[Breast Carcinoma#Triple Assessment|Triple Assessment]]** is applied:
1.  **Clinical Examination**
2.  **Imaging:**
    *   **Ultrasound (USG):** The gold standard for distinguishing cystic from solid lumps.
    *   **Mammography**: Shows a well-localized, smooth, regular shadow (Halo sign). Used to rule out associated malignancy in the surrounding breast tissue.
3.  **Needle Aspiration/Biopsy:**
    *   Diagnostic and therapeutic.

#### Aspiration Findings
*   **Fluid Colour:** usually straw-colored (serous).
*   **Greenish Fluid:** Due to a mixture of serous exudate and degenerated ductal epithelial cell debris.
*   **Blood-stained:** Suspicious for intracystic carcinoma or duct papilloma.

---

### Management Strategy

**1. Asymptomatic Simple Cyst**
*   **Action:** Reassurance.
*   **Treatment:** No active treatment required. Observation is sufficient.

**2. Symptomatic/Painful Simple Cyst**
*   **Action:** Therapeutic **Fine Needle Aspiration (FNA)**.
*   **Result:** If the cyst resolves completely and the fluid is **not** blood-stained $\rightarrow$ Discard fluid (cytology not required), reassure patient.

**3. Complicated Cyst**
*   **Action:** Rule out infection.
*   **Treatment:** May treat with a course of antibiotics if infective etiology is suspected. Aspiration or biopsy if it does not resolve.

**4. Complex Cyst**
*   **Action:** Must rule out malignancy.
*   **Investigation:** Image-guided **Core Biopsy** or **Excision Biopsy**.

**5. Indications for Surgical Excision**
Surgery is generally avoided for simple cysts but is indicated if:
*   **Bloody tap:** Aspiration yields haemorrhagic fluid.
*   **Residual Mass:** A lump remains palpable after aspiration.
*   **Recurrence:** The cyst refills rapidly or recurs after **two** therapeutic aspirations.
*   **Complex morphology:** Solid components seen on USG.

---

### Special Cystic Entities

#### Galactocele
*   **Definition:** A retention cyst containing milk.
*   **Context:** Occurs during or after [[Physiology of Lactation|lactation]].
*   **Pathology:** Blockage of a lactiferous duct.
*   **Clinical:** Subareolar, painless swelling.
*   **Diagnosis:** Aspiration yields **milk**.
*   **Treatment:** Aspiration (repeated if necessary); excision if it becomes an abscess or fails to resolve.

#### Fibrocystic Disease (Fibrocystadenosis)
*   **Definition:** A spectrum of ANDI features including fibrosis, cysts, adenosis, and epitheliosis.
*   **Features:** Bilateral, diffuse nodularity ("lumpy bumpy" breasts), cyclical mastalgia.
*   **Schimmelbusch's disease:** Diffuse, small, multiple cysts.

---
### Mnemonic for Indications for Surgery in Breast Cyst
**"BAR"**
*   **B** - **B**loody aspirate
*   **A** - **A**fter aspiration, lump remains (Residual mass)
*   **R** - **R**ecurrent (after 2 attempts)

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
